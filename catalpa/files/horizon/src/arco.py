# Reading single fields from the ARCO-ERA5 store (Google's public copy of ECMWF's ERA5 reanalysis, as Zarr), with
# nothing but the standard library, numpy and the system's own LZ4 library: one chunk is one hour of one variable on
# the whole globe (721 x 1440 points, a quarter of a degree), packed by Blosc (LZ4, bytes shuffled).
#   field(var, when)   the field of that hour as an array [latitude 90..-90, longitude 0..359.75]
# The Blosc (version 1) container is unpacked here by hand: a 16-byte header, the starts of the blocks, and in each
# block either one stream or (when split) one stream for each byte of the element; a stream whose packed length
# equals its unpacked length was stored as it is.
import ctypes, struct, urllib.request, datetime as dt
import numpy as np
BASE = 'https://storage.googleapis.com/gcp-public-data-arco-era5/ar/full_37-1h-0p25deg-chunk-1.zarr-v3/'
_lz4 = ctypes.CDLL('liblz4.so.1'); _lz4.LZ4_decompress_safe.argtypes = [ctypes.c_char_p, ctypes.c_char_p, ctypes.c_int, ctypes.c_int]; _lz4.LZ4_decompress_safe.restype = ctypes.c_int
T0 = dt.datetime(1900, 1, 1)          # the store's time axis begins in 1900 (its first forty years are empty); the first value of its time array is 0 hours since 1900
def get(key, tries=4):
    last = None
    for k in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(BASE + key, headers={'User-Agent': 'reading-check/1.0'}), timeout=60) as r: return r.read()
        except Exception as e: last = e
    raise last
def unblosc(buf):
    ver, verlz, flags, typesize, nbytes, blocksize, cbytes = struct.unpack('<BBBBIII', buf[:16])
    if cbytes != len(buf): raise ValueError(f'length {len(buf)} is not the header\'s {cbytes}')
    if flags & 0x2: return bytes(buf[16:16 + nbytes])                                 # stored as it is
    comp = (flags >> 5) & 7
    if comp != 1: raise ValueError(f'compressor {comp} is not LZ4')
    shuffle = bool(flags & 0x1); dont_split = bool(flags & 0x10)
    nblocks = (nbytes + blocksize - 1) // blocksize; starts = struct.unpack(f'<{nblocks}i', buf[16:16 + 4 * nblocks]); out = bytearray(nbytes)
    for b in range(nblocks):
        bsize = min(blocksize, nbytes - b * blocksize); leftover = bsize != blocksize
        split = (not dont_split) and (not leftover) and typesize <= 16 and bsize // typesize >= 128
        nstreams = typesize if split else 1; neb = bsize // nstreams; p = starts[b]; block = bytearray()
        for s in range(nstreams):
            (cb,) = struct.unpack('<i', buf[p:p + 4]); p += 4
            if cb == neb: block += buf[p:p + cb]
            else:
                dst = ctypes.create_string_buffer(neb); n = _lz4.LZ4_decompress_safe(bytes(buf[p:p + cb]), dst, cb, neb)
                if n != neb: raise ValueError(f'block {b}, stream {s}: unpacked {n}, expected {neb}')
                block += dst.raw
            p += cb
        if shuffle and typesize > 1:
            ne = bsize // typesize; a = np.frombuffer(bytes(block[:ne * typesize]), np.uint8).reshape(typesize, ne).T.tobytes(); block = bytearray(a) + block[ne * typesize:]
        out[b * blocksize:b * blocksize + bsize] = block
    return bytes(out)
def index(when): return int(round((when - T0).total_seconds() / 3600.0))
def field(var, when):
    return np.frombuffer(unblosc(get(f'{var}/{index(when)}.0.0')), '<f4').reshape(721, 1440)
if __name__ == '__main__':
    lat = np.frombuffer(unblosc(get('latitude/0')), '<f4'); lon = np.frombuffer(unblosc(get('longitude/0')), '<f4'); tm = np.frombuffer(unblosc(get('time/0')), '<i8')
    print('latitude:', lat[:3], '...', lat[-3:], len(lat)); print('longitude:', lon[:3], '...', lon[-3:], len(lon)); print('time, first values (hours since 1900):', tm[:3])
    import time; t0 = time.time(); w = dt.datetime(2025, 3, 10, 18)
    h = field('high_cloud_cover', w); t = field('total_cloud_cover', w); print(f'{w}: two fields in {time.time() - t0:.1f} s; high cloud: min {h.min():.3f} max {h.max():.3f} mean {h.mean():.3f}; total: min {t.min():.3f} max {t.max():.3f} mean {t.mean():.3f}; points where high exceeds total by more than 0.001: {int((h > t + 0.001).sum())}; not a number: {int(np.isnan(h).sum())}')
    print('roughness of the field (mean absolute step between neighbours east-west, total cloud):', round(float(np.abs(np.diff(t, axis=1)).mean()), 3), '; the same after shuffling the points:', round(float(np.abs(np.diff(np.random.default_rng(1).permutation(t.ravel()).reshape(t.shape), axis=1)).mean()), 3))
