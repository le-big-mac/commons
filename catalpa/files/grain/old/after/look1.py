# After-look at the old sheet (expectation D1 in expect-after.md, written before this was run): by date of building, the slope of a church's turning
# on the turning of the roads of its own field of a tenth of a degree, and on that of its one-degree square, side by side.   look1.py > look1.out
import sys, os, csv, math, collections, glob
import numpy as np
D = os.path.expanduser('~/orient/'); sys.path.insert(0, D + 'src'); sys.path.insert(0, D + 'roads'); sys.path.insert(0, D + 'dates')
import ostat, score_orient as so, score_roads as sr, roads as rd
from year import year
F = collections.defaultdict(lambda: np.zeros((4, 3, 180))); S = collections.defaultdict(lambda: np.zeros((4, 3, 180)))
for fn in sorted(glob.glob(D + 'out/roads/*.npz')):
    if 'dev-lux' in fn: continue
    z = np.load(fn)
    for key, hh in zip(z['keys'].tolist(), z['H']): F[key] += hh; S[rd.square_of(key)] += hh
rows = []; seen = set()
for cn in so.COUNTRIES:
    for r in csv.DictReader(open(D + f'out/axes/{cn}.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE):
        if r['id'] in seen or not ostat.use(r): continue
        seen.add(r['id']); la, lo = float(r['lat']), float(r['lon']); key = int(math.floor(la * 10)) * 100000 + int(math.floor(lo * 10)); k = (int(math.floor(la)), int(math.floor(lo)))
        if key not in F: continue
        Rf, rf, tf = sr.grain(F[key][:, 1:].sum((0, 1))); Rs, rs, ts = sr.grain(S[k][(1, 3), 1:].sum((0, 1))); y = year(r['start_date']); rows.append((float(r['az_w']), float(Rf), float(rf), float(tf), float(Rs), float(rs), float(ts), y if y is not None else 9999, (la // 3) * 1000 + lo // 3))
A = np.array(rows); az, Rf, rf, tf, Rs, rs, ts, yr, blk = (A[:, i] for i in range(9)); tc = -(((az + 45.0) % 90.0) - 45.0)          # the church's turning from the nearer compass arm, counter-clockwise, as rho is
f = lambda w, x, y: (np.sum(w * x * y) - np.sum(w * x) * np.sum(w * y) / np.sum(w)) / (np.sum(w * x * x) - np.sum(w * x) ** 2 / np.sum(w))
def tell(name, m, w, x):
    b = f(w[m], x[m], tc[m]); ub, bi = np.unique(blk[m], return_inverse=True); rng = np.random.default_rng(20261206); idx = [np.where(bi == j)[0] for j in range(len(ub))]; mm = np.where(m)[0]; ds = []
    for _ in range(400): pick = mm[np.concatenate([idx[j] for j in rng.integers(0, len(ub), len(ub))])]; ds.append(f(w[pick], x[pick], tc[pick]))
    lo, hi = np.percentile(ds, [2.5, 97.5]); return f'{b:+.3f} ({lo:+.3f} to {hi:+.3f})'
ok = (tf >= 20000.0) & (ts >= 200000.0); print(f'{int(ok.sum())} usable outlines, of every direction, with 20 km of road in their field and 200 km of lanes and tracks in their square; a church\'s turning is taken from the nearer compass arm')
print('by date: the slope on the turning of the FIELD\'s roads (all kinds beyond the first ring; weight: the field cross\'s strength) | on the SQUARE\'s lanes and tracks (weight: the square cross\'s strength); ranges by blocks of three degrees drawn again')
for name, a_, b_ in (('built to 1499', 0, 1499), ('1500 to 1799', 1500, 1799), ('1800 to 1899', 1800, 1899), ('1900 on', 1900, 9000), ('1800 or later', 1800, 9000), ('no date', 9999, 9999), ('all', 0, 9999)):
    m = ok & (yr >= a_) & (yr <= b_); print(f'   {name} ({int(m.sum())}): field {tell(name, m, Rf, rf)} | square {tell(name, m, Rs, rs)}')
print('the same for churches within 45 degrees of east only:'); east = np.abs(90.0 - az) <= 45.0
for name, a_, b_ in (('built to 1499', 0, 1499), ('1800 or later', 1800, 9000), ('all', 0, 9999)):
    m = ok & east & (yr >= a_) & (yr <= b_); print(f'   {name} ({int(m.sum())}): field {tell(name, m, Rf, rf)} | square {tell(name, m, Rs, rs)}')
print('in fields whose roads\' cross is strong (0.15 or more), all directions:')
for name, a_, b_ in (('built to 1499', 0, 1499), ('1800 or later', 1800, 9000), ('all', 0, 9999)):
    m = ok & (Rf >= 0.15) & (yr >= a_) & (yr <= b_); print(f'   {name} ({int(m.sum())}): field {tell(name, m, Rf, rf)} | square {tell(name, m, Rs, rs)}')
