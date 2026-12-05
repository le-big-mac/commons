"""gshhg.py -- read a GSHHG binary file (gshhs_?.b), by the structure printed in the dataset's README.TXT: for each polygon eleven
big-endian 4-byte integers (id, n, flag, west, east, south, north, area, area_full, container, ancestor), then n pairs (longitude,
latitude) in micro-degrees.  level = flag & 255 (1 land, 2 lake, 3 island in lake, 4 pond; 5 and 6 are Antarctica's two outlines);
source = (flag >> 24) & 1 (1: the World Vector Shoreline); area is in tenths of a square kilometre unless the flag's magnitude bits
(flag >> 26) & 255 say otherwise (area in km2 = area / 10 ** magnitude)."""
import numpy as np
def read(path, levels=(1,)):
    b = open(path, 'rb').read(); pos = 0; out = []
    while pos < len(b):
        h = np.frombuffer(b, dtype='>i4', count=11, offset=pos); pos += 44; n = int(h[1]); flag = int(h[2])
        xy = np.frombuffer(b, dtype='>i4', count=2 * n, offset=pos).reshape(n, 2); pos += 8 * n
        level = flag & 255; mag = (flag >> 26) & 255
        if level in levels:
            lon = xy[:, 0] * 1e-6; lon = np.where(lon > 180.0, lon - 360.0, lon)
            out.append(dict(id=int(h[0]), n=n, level=level, source=(flag >> 24) & 1, area=float(h[7]) / (10.0 ** mag), container=int(h[9]), lon=lon, lat=xy[:, 1] * 1e-6))
    assert pos == len(b), 'the file does not end where its last polygon ends'
    return out
def write(path, polys):
    """Write polygons (dicts with id, level, source, area in km2, lon, lat) in the same structure; for made-up files only."""
    with open(path, 'wb') as f:
        for p in polys:
            lon = np.asarray(p['lon'], dtype=np.float64); lat = np.asarray(p['lat'], dtype=np.float64); n = len(lon)
            flag = p['level'] + (15 << 8) + (p.get('source', 1) << 24) + (1 << 26)
            lo = np.where(lon < 0, lon + 360.0, lon)
            h = np.array([p['id'], n, flag, int(lo.min() * 1e6), int(lo.max() * 1e6), int(lat.min() * 1e6), int(lat.max() * 1e6), int(round(p['area'] * 10)), int(round(p['area'] * 10)), -1, -1], dtype='>i4')
            f.write(h.tobytes()); xy = np.stack([np.round(lo * 1e6), np.round(lat * 1e6)], axis=1).astype('>i4'); f.write(xy.tobytes())
