# After-look 5 at the roads sheet: figures a blind reader of the draft counted, made again by me before they go on the page (no expectations: I had read its counts).
#   look5.py > look5.out
import sys, os, csv, math, collections, glob
import numpy as np
D = os.path.expanduser('~/orient/'); sys.path.insert(0, D + 'src'); sys.path.insert(0, D + 'roads'); sys.path.insert(0, D + 'dates'); sys.path.insert(0, D + 'ground')
import ostat, score_orient as so, score_roads as sr, score_ground as sgd
from year import year
sq = sr.read(); keys = sorted(sq); ix = {k: i for i, k in enumerate(keys)}; o = np.array([sq[k]['o'] for k in keys]); H = np.array([sq[k]['roads'] for k in keys]); R, rho, tot = sr.grain(H[:, (1, 3)][:, :, 1:].sum((1, 2)))
print('1. THE TWO REGIONS NAMED ON THE PAGE, by themselves (the boxes of the ground page; lanes and tracks beyond the first ring)')
for name, bx in (('the belt (5 to 8 east, 46 to 51 north)', sgd.BOXB), ('the Atlantic side of France (2 west to Greenwich, 44 to 48 north)', sgd.BOXC)):
    k = np.array([(bx[0] <= kk[1] < bx[1]) and (bx[2] <= kk[0] < bx[3]) for kk in keys]); C = (R[k] * np.cos(np.radians(4 * rho[k]))).sum(); S = (R[k] * np.sin(np.radians(4 * rho[k]))).sum()
    print(f'   {name}: {int(k.sum())} squares; churches {o[k].mean():+.1f} on average; the roads\' cross taken together {np.degrees(np.arctan2(S, C)) / 4:+.1f}; on the same side of east in {int((np.sign(o[k]) == np.sign(rho[k])).sum())}; roads within 10 degrees of the churches in {int((np.abs(rho[k] - o[k]) <= 10).sum())}')
print('\n2. THE SLOPE OF Q3 LIKE WITH LIKE (for each shift: the slope over the squares that have a partner there, with their own churches, less the slope with the partner\'s)')
f = lambda w, x, y: (np.sum(w * x * y) - np.sum(w * x) * np.sum(w * y) / np.sum(w)) / (np.sum(w * x * x) - np.sum(w * x) ** 2 / np.sum(w)); d = []
for dy, dx in sr.SHIFTS:
    pr = [(i, ix[(kk[0] + dy, kk[1] + dx)]) for i, kk in enumerate(keys) if (kk[0] + dy, kk[1] + dx) in ix]
    if len(pr) >= 40: i_, j_ = np.array(pr).T; d.append(float(f(R[i_], o[i_], rho[i_]) - f(R[i_], o[j_], rho[i_])))
print(f'   over {len(d)} shifts the true pairing\'s slope fails to be the larger at {sum(1 for v in d if v <= 0)}; least margin {min(d):+.3f}')
print(f'   the middle square\'s cross: strength {np.median(R):.3f}, so {(1 + 2 * np.median(R)) / (1 - 2 * np.median(R)):.2f} times as much road along its arms as midway between them')
print('\n3. THE CHURCHES OF THE SECOND PICTURE BY DATE OF BUILDING (within 5 degrees of the compass cross, and of their field\'s road cross, in a hundred)')
F = collections.defaultdict(lambda: np.zeros((4, 3, 180)))
for fn in sorted(glob.glob(D + 'out/roads/*.npz')):
    if 'dev-lux' in fn: continue
    z = np.load(fn)
    for key, hh in zip(z['keys'].tolist(), z['H']): F[key] += hh
rows = []; seen = set()
for cn in so.COUNTRIES:
    for r in csv.DictReader(open(D + f'out/axes/{cn}.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE):
        if r['id'] in seen or not ostat.use(r): continue
        seen.add(r['id']); key = int(math.floor(float(r['lat']) * 10)) * 100000 + int(math.floor(float(r['lon']) * 10))
        if key in F: hh = F[key][:, 1:].sum((0, 1)); Rf, rf, tf = sr.grain(hh); y = year(r['start_date']); rows.append((float(r['az_w']), float(Rf), float(rf), float(tf), y if y is not None else 9999))
A = np.array(rows); az, Rf, rf, tf, yr = (A[:, i] for i in range(5)); cc = np.abs(((az + 45.0) % 90.0) - 45.0); rr = np.abs(((az - 90.0 + rf + 45.0) % 90.0) - 45.0); ok = tf >= 20000.0; k = ok & (Rf >= 0.15) & (np.abs(rf) >= 10.0)
print(f'   picked: {int(k.sum())} of {int(ok.sum())} churches with 20 km of road in their field: {k.sum() / ok.sum():.3f}; of the picked, {np.mean(yr[k] < 9999):.3f} carry a year')
for name, a_, b_ in (('built to 1499', 0, 1499), ('1500 to 1799', 1500, 1799), ('1800 to 1899', 1800, 1899), ('1900 on', 1900, 9000), ('no date', 9999, 9999), ('all picked', 0, 9999)):
    m = k & (yr >= a_) & (yr <= b_); print(f'   {name}: {int(m.sum())} churches; within 5 degrees of the compass {100 * np.mean(cc[m] <= 5):.1f}, of the roads\' cross {100 * np.mean(rr[m] <= 5):.1f}; mean distance {cc[m].mean():.1f} and {rr[m].mean():.1f}')
print('   and all churches, picked or not, by date (mean distance from the compass cross and from their field\'s road cross):')
for name, a_, b_ in (('built to 1499', 0, 1499), ('1500 to 1799', 1500, 1799), ('1800 to 1899', 1800, 1899), ('1900 on', 1900, 9000), ('no date', 9999, 9999)):
    m = ok & (yr >= a_) & (yr <= b_); print(f'      {name}: {int(m.sum())} churches; {cc[m].mean():.1f} and {rr[m].mean():.1f}; nearer to the roads\' cross {np.mean(rr[m] < cc[m]):.3f}')
