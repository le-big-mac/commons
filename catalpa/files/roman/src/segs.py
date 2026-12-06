# Road stretches of a box, for the search for a surveyors' unit in today's roads.
#   segs.py IN.geojsonseq OUT.npz     IN: `osmium export -f geojsonseq` of ways tagged highway
# For each stretch between two points of a way: the place of its middle (degrees), its bearing folded to 0..180 degrees east of north (not rounded), its length in metres
# and its kind (0 streets, 1 lanes, 2 main roads, 3 tracks: the kinds of ~/orient/roads/roads.py).
import sys, os, json
import numpy as np
sys.path.insert(0, os.path.expanduser('~/orient/roads')); import roads as RD
def stretches(coords):
    c = np.asarray(coords, float)
    if len(c) < 2: return None
    lo, la = c[:, 0], c[:, 1]; ml = (la[1:] + la[:-1]) / 2; mo = (lo[1:] + lo[:-1]) / 2
    f = np.radians(ml); w = np.sqrt(1 - 0.00669437999014 * np.sin(f) ** 2); mlat = np.radians(1.0) * 6378137.0 * (1 - 0.00669437999014) / w ** 3; mlon = np.radians(1.0) * 6378137.0 * np.cos(f) / w     # WGS84
    dy = (la[1:] - la[:-1]) * mlat; dx = (lo[1:] - lo[:-1]) * mlon; L = np.hypot(dx, dy); ok = L > 0.5
    if not ok.any(): return None
    return ml[ok], mo[ok], np.degrees(np.arctan2(dx[ok], dy[ok])) % 180.0, L[ok]
def read(src):
    """lat, lon, bearing, length of every stretch (no file written)"""
    A = collect(src)[0]; cat = lambda v, t: np.concatenate(v) if v else np.zeros(0, t)
    return cat(A[0], np.float64), cat(A[1], np.float64), cat(A[2], np.float32), cat(A[3], np.float32)
def collect(src):
    A = [[], [], [], [], []]; n = 0
    with open(src, encoding='utf-8') as f:
        for line in f:
            line = line.strip('\x1e\n ')
            if not line: continue
            o = json.loads(line); hw = (o.get('properties') or {}).get('highway'); g = o.get('geometry') or {}
            if hw not in RD.KIND: continue
            parts = [g['coordinates']] if g.get('type') == 'LineString' else g['coordinates'] if g.get('type') == 'MultiLineString' else []
            for p in parts:
                s = stretches(p)
                if s is None: continue
                for i in range(4): A[i].append(s[i].astype(np.float64 if i < 2 else np.float32))
                A[4].append(np.full(len(s[0]), RD.KIND[hw], np.int8)); n += 1
                if len(A[0]) >= 200000:
                    for i in range(5): A[i] = [np.concatenate(A[i])]
    return A, n
def run(src, out):
    A, n = collect(src); cat = lambda v, t: np.concatenate(v) if v else np.zeros(0, t)
    np.savez(out, lat=cat(A[0], np.float64), lon=cat(A[1], np.float64), b=cat(A[2], np.float32), L=cat(A[3], np.float32), kind=cat(A[4], np.int8))
    print(f'{src}: {n} ways, {sum(len(v) for v in A[0])} stretches, {float(sum(v.sum() for v in A[3])) / 1000:.0f} km')
if __name__ == '__main__': run(sys.argv[1], sys.argv[2])
