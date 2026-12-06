# The grain of the roads: for every tenth-of-a-degree field, how much road length runs in each direction, by kind of road and by whether a place of worship stands near.
#   roads.py test                         self-test on made-up roads with worked answers
#   roads.py IN.geojsonseq OUT.npz        IN: `osmium export -f geojsonseq` of the ways tagged highway; reads ~/orient/out/axes/*.tsv for the places of every outline measured
# For each stretch between two points of a way: its length in metres and its bearing, folded to 0..180 degrees east of north.  Kinds: 0 streets (residential, living_street,
# pedestrian), 1 lanes (unclassified, service, footway, cycleway, bridleway), 2 main roads (motorway, trunk, primary, secondary, tertiary and their links), 3 tracks (track, path).
# Three rings, by the cell of 0.005 degree in which the stretch's middle lies: 0 NEAR, a cell that holds the middle of some outline of a place of worship (any of the 434,637
# measured, usable or not) or touches one that does (within about 350 m at the least, 1 km at the most); 1 BETWEEN, a cell two away from such a cell and no nearer;
# 2 BEYOND, further than that (700 m at the least).
import sys, os, csv, json, math, collections
import numpy as np
KIND = {}; MPD = 111195.0
for k in ('residential', 'living_street', 'pedestrian'): KIND[k] = 0
for k in ('unclassified', 'service', 'footway', 'cycleway', 'bridleway'): KIND[k] = 1
for k in ('track', 'path'): KIND[k] = 3
for k in ('motorway', 'trunk', 'primary', 'secondary', 'tertiary', 'motorway_link', 'trunk_link', 'primary_link', 'secondary_link', 'tertiary_link'): KIND[k] = 2
CELL = 0.005          # degrees: about 556 m north-south, 350 m east-west at 51 north
def near_cells(pos, ring=1):
    """the cells of 0.005 degree within `ring` cells of one that holds a place of worship (a sorted array)"""
    s = set()
    for la, lo in pos:
        i0, j0 = int(math.floor(la / CELL)), int(math.floor(lo / CELL))
        for a in range(-ring, ring + 1):
            for b in range(-ring, ring + 1): s.add((i0 + a) * 1000000 + (j0 + b))
    return np.array(sorted(s), np.int64)
def within(cells, nk):
    ix = np.searchsorted(cells, nk); hit = ix < len(cells); out = np.zeros(len(nk), bool); out[hit] = cells[ix[hit]] == nk[hit]; return out
class Grain:
    def __init__(self, near, near2): self.near = near; self.near2 = near2; self.H = collections.defaultdict(lambda: np.zeros((4, 3, 180), np.float64)); self.ways = 0; self.km = 0.0
    def way(self, kind, lonlat):
        c = np.asarray(lonlat, float)
        if len(c) < 2: return
        lo, la = c[:, 0], c[:, 1]; ml = (la[1:] + la[:-1]) / 2; mo = (lo[1:] + lo[:-1]) / 2; dy = (la[1:] - la[:-1]) * MPD; dx = (lo[1:] - lo[:-1]) * MPD * np.cos(np.radians(ml)); L = np.hypot(dx, dy); ok = L > 0.5
        if not ok.any(): return
        b = (np.degrees(np.arctan2(dx[ok], dy[ok])) % 180.0).astype(int) % 180; fk = (np.floor(ml[ok] * 10).astype(np.int64) * 100000 + np.floor(mo[ok] * 10).astype(np.int64)); nk = (np.floor(ml[ok] / CELL).astype(np.int64) * 1000000 + np.floor(mo[ok] / CELL).astype(np.int64))
        far = np.where(within(self.near, nk), 0, np.where(within(self.near2, nk), 1, 2)).astype(np.int64); Lk = L[ok]
        if fk[0] == fk[-1] and (fk == fk[0]).all(): np.add.at(self.H[int(fk[0])][kind], (far, b), Lk)
        else:
            for f_ in np.unique(fk).tolist(): m = fk == f_; np.add.at(self.H[f_][kind], (far[m], b[m]), Lk[m])
        self.ways += 1; self.km += float(L[ok].sum()) / 1000.0
    def save(self, out):
        keys = np.array(sorted(self.H), np.int64); np.savez_compressed(out, keys=keys, H=np.array([self.H[k] for k in keys.tolist()], np.float32) if len(keys) else np.zeros((0, 4, 3, 180), np.float32), ways=self.ways, km=self.km)
def places():
    D = os.path.expanduser('~/orient/'); sys.path.insert(0, D + 'src'); import score_orient as so; pos = []; seen = set()
    for c in list(so.COUNTRIES) + ['../dev-lux']:
        p = D + f'out/axes/{c}.tsv' if not c.startswith('..') else D + 'out/dev-lux.tsv'
        for r in csv.DictReader(open(p, encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE):
            if r['id'] not in seen: seen.add(r['id']); pos.append((float(r['lat']), float(r['lon'])))
    return pos
def run(src, out):
    pl = places(); G = Grain(near_cells(pl, 1), near_cells(pl, 2)); other = collections.Counter(); n = 0
    with open(src, encoding='utf-8') as f:
        for line in f:
            line = line.strip('\x1e\n ')
            if not line: continue
            o = json.loads(line); hw = (o.get('properties') or {}).get('highway'); g = o.get('geometry') or {}; n += 1
            if hw not in KIND: other[hw] += 1; continue
            if g.get('type') == 'LineString': G.way(KIND[hw], g['coordinates'])
            elif g.get('type') == 'MultiLineString':
                for part in g['coordinates']: G.way(KIND[hw], part)
            elif g.get('type') in ('Polygon', 'MultiPolygon'): other['(area) ' + hw] += 1
    G.save(out); print(f'{src}: {n} features read; {G.ways} ways kept, {G.km:.0f} km in {len(G.H)} fields of a tenth of a degree; left out by kind: ' + ', '.join(f'{k} {v}' for k, v in other.most_common(6)))
def square_of(key):
    """the one-degree square (floor of latitude, floor of longitude) of a field key: the longitude part is taken off first (it is negative west of Greenwich)"""
    lo = key % 100000; lo = lo if lo < 50000 else lo - 100000; la = (key - lo) // 100000; return la // 10, int(math.floor(lo / 10.0))
def test():
    ok = True
    def chk(what, got, want, tol):
        nonlocal ok; good = abs(got - want) <= tol; ok &= good; print(f'   {what}: {got:.3f} (worked answer {want:.3f}, within {tol})  {"ok" if good else "WRONG"}')
    G = Grain(near_cells([(50.004, 6.004)], 1), near_cells([(50.004, 6.004)], 2))
    G.way(0, [(6.0, 50.0), (6.0, 50.01)])          # due north for 0.01 degree of latitude: 1111.95 m at bearing 0, close to the place
    G.way(3, [(6.5, 50.5), (6.5 + 0.01 / math.cos(math.radians(50.5)), 50.51)])          # a track to the north-east, far beyond the place: 1572.5 m at bearing 45
    G.way(1, [(6.0105, 50.0125), (6.0115, 50.0125)])          # a lane 71 m long, two cells north and one east of the place's cell: between
    G.way(2, [(6.52, 50.52), (6.50, 50.52)])          # due west for 0.02 degree of longitude at 50.52 north: 1413.8 m, folded to bearing 90
    h0 = G.H[500 * 100000 + 60]; h1 = G.H[505 * 100000 + 65]
    chk('a street due north, 0.01 degree: metres in bin 0, near a place', h0[0, 0, 0], 1111.95, 0.5); chk('   and nothing counted as far', h0[0, 1].sum(), 0.0, 0.01)
    chk('a track to the north-east, beyond any place: metres', h1[3, 2].sum(), 1111.95 * math.sqrt(2), 2.0); chk('   its bin (44 or 45)', float(np.argmax(h1[3, 2])), 44.5, 0.6)
    chk('a lane two cells from the place: metres counted as between', h0[1, 1].sum(), 0.001 * MPD * math.cos(math.radians(50.0125)), 0.5); chk('   and none as near or beyond', h0[1, 0].sum() + h0[1, 2].sum(), 0.0, 0.01)
    chk('a main road due west: metres', h1[2, 2].sum(), 0.02 * MPD * math.cos(math.radians(50.52)), 1.0); chk('   its bin (89 or 90, folded)', float(np.argmax(h1[2, 2])), 89.5, 0.6)
    for la, lo in ((48.25, -1.35), (48.05, -1.35), (48.95, -0.05), (0.05 + 51, 0.05), (36.02, -9.99), (59.99, 24.31), (51.0, -0.01)):
        key = int(math.floor(la * 10)) * 100000 + int(math.floor(lo * 10)); got = square_of(key); want = (int(math.floor(la)), int(math.floor(lo))); good = got == want; ok &= good; print(f'   a field at {la} north, {lo} east is read back into square {got} (worked answer {want})  {"ok" if good else "WRONG"}')
    print('self-test', 'passed' if ok else 'FAILED'); return ok
if __name__ == '__main__':
    if sys.argv[1:] == ['test']: sys.exit(0 if test() else 1)
    run(sys.argv[1], sys.argv[2])
