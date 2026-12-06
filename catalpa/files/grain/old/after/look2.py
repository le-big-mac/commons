# After-look 2 at the old sheet: figures of the checker's fifteenth report made again by me before they go on the page (no expectations: I had read its counts).
#   look2.py > look2.out
import sys, os, re, io, contextlib
import numpy as np
D = os.path.expanduser('~/orient/'); sys.path.insert(0, D + 'old'); sys.path.insert(0, D + 'src'); sys.path.insert(0, D + 'roads'); sys.path.insert(0, D + 'dates')
import score_old as so_, csv, math, ostat, score_orient as so
from year import year
rows, G, makeup = so_.read(); d = np.array([r['d'] for r in rows]); rho = np.array([r['rho'] for r in rows]); w = np.array([r['R'] for r in rows]); yr = np.array([r['year'] for r in rows]); ctry = np.array([r['country'] for r in rows]); plain = np.array([r['plain'] for r in rows]); blk = np.array([(r['sq'][0] // 3) * 1000 + r['sq'][1] // 3 for r in rows])
f = lambda w_, x, y: (np.sum(w_ * x * y) - np.sum(w_ * x) * np.sum(w_ * y) / np.sum(w_)) / (np.sum(w_ * x * x) - np.sum(w_ * x) ** 2 / np.sum(w_))
def tell(name, m):
    b = f(w[m], rho[m], d[m]); ub, bi = np.unique(blk[m], return_inverse=True); rng = np.random.default_rng(20261206); idx = [np.where(bi == j)[0] for j in range(len(ub))]; mm = np.where(m)[0]; ds = []
    for _ in range(600): pick = mm[np.concatenate([idx[j] for j in rng.integers(0, len(ub), len(ub))])]; ds.append(f(w[pick], rho[pick], d[pick]))
    lo, hi = np.nanpercentile(ds, [2.5, 97.5]); print(f'   {name}: slope {b:+.3f} ({lo:+.3f} to {hi:+.3f}); {int(m.sum())} churches')
old = yr <= 1499; later = (yr >= 1800) & (yr < 9999); fr = ctry == 'france'; print('the slope of a church\'s direction on its square\'s road turning (churches within 45 degrees of east unless said; ranges by blocks drawn again)')
tell('all churches outside France', ~fr); tell('built to 1499 outside France', old & ~fr); tell('built to 1499, all but France\'s whose year is not one plain number', old & ~(fr & ~plain)); tell('built to 1499 in France, year not one plain number', old & fr & ~plain)
print('churches that lie within 20 degrees of east:'); n20 = np.abs(d) <= 20; tell('built to 1499', old & n20); tell('built 1800 or later', later & n20); tell('all', n20)
print('churches that lie within 10 degrees of east:'); n10 = np.abs(d) <= 10; tell('built to 1499', old & n10); tell('built 1800 or later', later & n10)
print('by country of the dated churches in the count: old ' + ', '.join(f'{c} {np.mean(ctry[old] == c):.2f}' for c in ('france', 'germany', 'netherlands', 'poland', 'norway', 'italy')) + '; built 1800 or later ' + ', '.join(f'{c} {np.mean(ctry[later] == c):.2f}' for c in ('france', 'germany', 'netherlands', 'poland', 'norway', 'italy')))
for c in ('netherlands', 'germany', 'france'): tell(f'all churches of {c}', ctry == c)
