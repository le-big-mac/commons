# Reading one day of hourly cloud amount from NASA POWER's open store (CERES SYN1deg: cloud seen by satellites, one
# degree by one degree, hourly, UTC), with the standard library, numpy and the system's Zstandard library. One chunk is
# one UTC day: 24 hours x 180 x 360 cells, packed by Blosc (Zstandard, bits shuffled) after a scale-and-offset filter.
#   day(date)   -> array [24, 180, 360] of cloud amount in per cent (NaN where none); latitude index = lat + 89.5
#                  (cell centres -89.5 ... 89.5), longitude index = lon + 179.5 (-179.5 ... 179.5)
import ctypes, struct, urllib.request, datetime as dt
import numpy as np
BASE = 'https://nasa-power.s3.amazonaws.com/syn1deg/spatial/power_syn1deg_hourly_spatial_utc.zarr/'
_z = ctypes.CDLL('libzstd.so.1'); _z.ZSTD_decompress.argtypes = [ctypes.c_char_p, ctypes.c_size_t, ctypes.c_char_p, ctypes.c_size_t]; _z.ZSTD_decompress.restype = ctypes.c_size_t; _z.ZSTD_isError.argtypes = [ctypes.c_size_t]; _z.ZSTD_isError.restype = ctypes.c_uint
D0 = dt.date(2000, 12, 31); SCALE, OFFSET = 100.0, 1000.0
def get(key, tries=4):
    last = None
    for k in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(BASE + key, headers={'User-Agent': 'reading-check/1.0'}), timeout=90) as r: return r.read()
        except Exception as e: last = e
    raise last
def unbits(raw, typesize):
    """undo Blosc's bit shuffle of one block: the block is typesize x 8 rows of bits, one row for each bit of each byte of the elements"""
    ne = len(raw) // typesize; n8 = ne - ne % 8
    if n8 == 0: return raw
    rows = np.frombuffer(raw[:n8 * typesize], np.uint8).reshape(typesize * 8, n8 // 8); bits = np.unpackbits(rows, axis=1, bitorder='little').reshape(typesize, 8, n8)
    byts = np.zeros((typesize, n8), np.uint8)
    for k in range(8): byts |= (bits[:, k, :] << k).astype(np.uint8)
    return byts.T.tobytes() + raw[n8 * typesize:]
def unblosc(buf):
    ver, verlz, flags, typesize, nbytes, blocksize, cbytes = struct.unpack('<BBBBIII', buf[:16])
    if cbytes != len(buf): raise ValueError(f'length {len(buf)} is not the header\'s {cbytes}')
    if flags & 0x2: return bytes(buf[16:16 + nbytes])
    if (flags >> 5) & 7 != 4: raise ValueError('the compressor is not Zstandard')
    nblocks = (nbytes + blocksize - 1) // blocksize; starts = struct.unpack(f'<{nblocks}i', buf[16:16 + 4 * nblocks]); out = bytearray()
    for b in range(nblocks):
        bsize = min(blocksize, nbytes - b * blocksize); p = starts[b]; (cb,) = struct.unpack('<i', buf[p:p + 4]); p += 4
        if cb == bsize: raw = bytes(buf[p:p + cb])
        else:
            dst = ctypes.create_string_buffer(bsize); n = _z.ZSTD_decompress(dst, bsize, bytes(buf[p:p + cb]), cb)
            if _z.ZSTD_isError(n) or n != bsize: raise ValueError(f'block {b}: unpacked {n}, expected {bsize}')
            raw = dst.raw
        if flags & 0x4: raw = unbits(raw, typesize)
        elif flags & 0x1: ne = bsize // typesize; raw = np.frombuffer(raw[:ne * typesize], np.uint8).reshape(typesize, ne).T.tobytes() + raw[ne * typesize:]
        out += raw
    return bytes(out)
def day(date):
    a = np.frombuffer(unblosc(get(f'CLOUD_AMT/{(date - D0).days}.0.0')), '<f4').reshape(24, 180, 360).astype(float)
    return a / SCALE + OFFSET                                # the store's filter: stored = (value - 1000) x 100
if __name__ == '__main__':
    import time; t0 = time.time(); a = day(dt.date(2024, 6, 1)); iy = int(round(40.5 + 89.5)); ix = int(round(-3.5 + 179.5))
    print(f'1 June 2024, one day in {time.time() - t0:.1f} s: shape {a.shape}; with a value {np.isfinite(a).mean():.3f}; least {np.nanmin(a):.2f}, greatest {np.nanmax(a):.2f}, mean {np.nanmean(a):.1f}')
    print('the 24 hours at 40.5 N, 3.5 W:', ' '.join(f'{v:.2f}' for v in a[:, iy, ix])); print('(the scout read from the service itself, for the same cell and day: 10.53, 7.45, 0.02, 9.40 ... 7.60)')
