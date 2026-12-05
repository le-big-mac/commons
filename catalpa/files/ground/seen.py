# What I had seen when the ground sheet was written, as figures a program prints (so that the sheet's list can name a file):
#   Luxembourg's ground (the trial country: no axis is read beside it), the figures from the axes alone (each outline once), and six known heights against the trial tiles.
#   seen.py > ground/seen.out
import sys, os, csv, collections
import numpy as np
D = os.path.expanduser('~/orient/'); sys.path.insert(0, D + 'src'); sys.path.insert(0, D + 'ground'); sys.path.insert(0, D + 'dates')
import ostat, score_orient as so, score_ground as sg, dem
from year import year
print('1. LUXEMBOURG\'S GROUND (out/ground/dev-lux.tsv: usable outlines only; no axis is read here)')
L = [sg.ground_row(r) for r in csv.DictReader(open(D + 'out/ground/dev-lux.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE)]
gx = np.array([r['gx'] for r in L]); gy = np.array([r['gy'] for r in L]); g = np.hypot(gx, gy); h = np.array([r['h'] for r in L]); f = np.array([r['f'] for r in L]); cg = np.array([r['ctrl'] for r in L]); cz = np.array([r['cz'] for r in L]); z = np.array([r['z'] for r in L])
st = g >= sg.STEEP; cst = np.hypot(cg[:, :, 0], cg[:, :, 1]) >= sg.STEEP; q = lambda v, ps: ', '.join(f'{np.percentile(v, p):.3f}' for p in ps)
print(f'   usable outlines: {len(L)}; slope at 10, 25, 50, 75, 90 in 100: {q(g, (10, 25, 50, 75, 90))}; flat {np.mean(g < sg.FLAT):.3f}; sloping {st.mean():.3f}')
print(f'   horizon to the east at 10, 25, 50, 75, 90: {q(h, (10, 25, 50, 75, 90))}; from 1 km outward: {q(f, (10, 25, 50, 75, 90))}; the two go together at {np.corrcoef(h, f)[0, 1]:.3f}; horizon with the site\'s rise to the east: {np.corrcoef(h, gx)[0, 1]:+.3f}')
print(f'   sloping sites: {int(st.sum())}; downhill in the eastern half {np.mean(gx[st] < 0):.3f}, in the southern half {np.mean(gy[st] > 0):.3f}')
print(f'   sloping control points: {int(cst.sum())}; downhill in the eastern half {np.mean(cg[:, :, 0][cst] < 0):.3f}, in the southern half {np.mean(cg[:, :, 1][cst] > 0):.3f}')
print('   each control point, share whose ground falls toward the church: ' + ', '.join(f'{k} {v:.3f}' for k, v in zip(sg.CK, [np.mean((cg[:, 0, 1] > 0)[cst[:, 0]]), np.mean((cg[:, 1, 0] > 0)[cst[:, 1]]), np.mean((cg[:, 2, 1] < 0)[cst[:, 2]]), np.mean((cg[:, 3, 0] < 0)[cst[:, 3]])])) + f'; the site lies no higher than its control point at {np.mean(cz >= z[:, None]):.3f}')
c = sg.pull(gx, gy); print(f'   mean pull of the contours over the sites: {c.mean():+.3f} (s.d. {c.std():.3f}); over sloping sites {c[st].mean():+.3f}')
print('\n2. FROM THE AXES ALONE (no ground), each outline once')
R = []; seen = set()
for cn in so.COUNTRIES:
    for r in csv.DictReader(open(D + f'out/axes/{cn}.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE):
        if ostat.use(r) and r['id'] not in seen: seen.add(r['id']); R.append((cn, float(r['lat']), float(r['lon']), float(r['az_w']), year(r['start_date'])))
ct = np.array([r[0] for r in R]); lat = np.array([r[1] for r in R]); lon = np.array([r[2] for r in R]); az = np.array([r[3] for r in R]); yr = np.array([r[4] if r[4] is not None else 9999 for r in R])
print(f'   usable outlines: {len(R)}; offset with no model of all: {ostat.offset_plain(az)[0]:+.2f}')
print('   by country: ' + '; '.join(f'{cn} {ostat.offset_plain(az[ct == cn])[0]:+.1f}' for cn in so.COUNTRIES))
for name, bx in (('the belt\'s box', sg.BOXB), ('the Atlantic box', sg.BOXC)):
    k = (lon >= bx[0]) & (lon < bx[1]) & (lat >= bx[2]) & (lat < bx[3]); print(f'   {name}: {int(k.sum())} outlines, offset {ostat.offset_plain(az[k])[0]:+.2f}, in {len(set(zip(np.floor(lat[k]), np.floor(lon[k]))))} one-degree squares')
win = np.abs(az - 90) <= 45; cell = (np.floor(lat * 2) * 10000 + np.floor(lon * 2)).astype(np.int64); cnt = collections.Counter(cell[win].tolist())
print(f'   within 45 degrees of east: {int(win.sum())}; of those in half-degree squares of 30 or more: {int((win & np.array([cnt[k] >= 30 for k in cell])).sum())} in {sum(1 for v in cnt.values() if v >= 30)} squares')
sq = (np.floor(lat) * 1000 + np.floor(lon)).astype(int); c2 = collections.Counter(sq.tolist()); old = win & (yr <= 1499); co = collections.Counter(sq[old].tolist())
print(f'   one-degree squares: {len(c2)}; with 150 outlines or more: {sum(1 for v in c2.values() if v >= 150)}; built to 1499 and within 45 degrees of east: {int(old.sum())}, of them {int((old & np.array([co[k] >= 10 for k in sq])).sum())} in one-degree squares with 10 or more')
print('\n3. SIX HEIGHTS I KNOW FROM MAPS AGAINST THE TRIAL TILES (is north up and east right in my reading?)')
G = dem.Ground(D + 'dem/dev')
for name, la, lo, want in (('Hohneck (Vosges)', 48.0375, 7.0164, 1363), ('Donon', 48.5131, 7.1650, 1009), ('the Moselle at Wasserbillig', 49.713, 6.505, 135), ('Kneiff (Luxembourg)', 50.1575, 6.0290, 560), ('the Meuse at Verdun', 49.160, 5.385, 200), ('Signal de Botrange', 50.5015, 6.0930, 694)):
    print(f'   {name}: known about {want} m; read {G.height(np.array([la]), np.array([lo]))[0]:.0f}; with north and south turned over {G.height(np.array([2 * np.floor(la) + 1 - la]), np.array([lo]))[0]:.0f}; with east and west turned over {G.height(np.array([la]), np.array([2 * np.floor(lo) + 1 - lo]))[0]:.0f}')
print('\n4. One request for the headers of a tile of open Atlantic (N45 W010) at about 14:04 UTC (between the journal entry of 14:03 and the next command at 14:04:05) answered 404, "not found": that is how the store tells sea.')
