#!/usr/bin/env python3
# AFTERWARDS. The measure of refit.py tried where the truth is planted (I ran it on the real rows first and held its figures back until this
# was done: the wrong order). On made-up planets like the path, with declination errors made three ways, the same procedure as on the real
# rows: the nineteen errors against the truth are cut where they part best into two heaps; the high heap's nights are lowered by the
# difference of the heaps' means; the orbit is fitted again. What comes out: how far the first fit and the second lie from the planet in
# December, and by how much the fit's sum of squares falls. The three ways of making the errors (right ascensions always 4.4 sec, independent):
#   noise   independent errors of 2.43 sec (the real declinations' scatter about their middle offset), nothing else
#   bow     a smooth bow, the ends 3.7 sec above the middle, with independent errors of 1.8 about it (the page's account)
#   step    two levels 4.56 sec apart, the high one on 1, 2, 3 January and 2, 5, 8 February, with independent errors of 1.0 (the guess)
import os, sys, math
sys.path.insert(0, os.path.expanduser('~/ceres/src')); sys.argv = sys.argv[:1]
import numpy as np, astro as A, fit as Fm, dry as D
from multiprocessing import Pool
O, CT, T0, T7 = D.O, D.CT, D.T0, D.T7; TT = np.array([c.t for c in CT]); XX = (TT - TT[0]) / (TT[-1] - TT[0]) - 0.5
UA = np.array([o['mark'] != '::' for o in O]); UD = np.array([not o['est'] for o in O]); HIGH = np.array([o['date'][5:] in ('01-01', '01-02', '01-03', '02-02', '02-05', '02-08') for o in O])
def bestcut(e):
    """the nights of the high heap, for the cut that leaves the least spread within the two heaps (at least two nights in each); and the step"""
    idx = np.where(UD)[0]; v = e[idx]; order = np.argsort(v); s = v[order]; n = len(s); tot = ((s - s.mean()) ** 2).sum(); best = (-1, None)
    for k in range(2, n - 1):
        a, b = s[:k], s[k:]; r = (k * (a.mean() - s.mean()) ** 2 + (n - k) * (b.mean() - s.mean()) ** 2) / tot
        if r > best[0]: best = (r, k)
    k = best[1]; hi = np.zeros(len(e), bool); hi[idx[order[k:]]] = True; return hi, s[k:].mean() - s[:k].mean(), best[0]
def one(args):
    k, kind = args; rng = np.random.default_rng([31, k])
    while True:
        x1 = D.draw(rng)
        if x1 is not None and D.like(x1): break
    r, v = A.kepler(tuple(x1[:3]), tuple(x1[3:]), T0 - CT[0].t); xt = np.array(r + v); ea = rng.standard_normal(len(O)) * Fm.SRA; z = rng.standard_normal(len(O))
    if kind == 'noise': ed = z * 2.43
    elif kind == 'bow': ed = z * 1.8 + 3.7 * (4 * XX * XX - 0.5)
    else: ed = z * 1.0 + np.where(HIGH, 4.56, 0.0)
    tr = [Fm.apparent(xt, T0, c) for c in CT]; at, dt = Fm.astrometric(xt, T0, T7); hi, step, share = bestcut(ed); out = [step, share, int(hi[UD].sum())]
    for e2 in (ed, ed - np.where(hi, step, 0.0)):
        M = [dict(t=o['t'], ra=a + x / 3600 / math.cos(math.radians(d)), dec=d + y / 3600, use_ra=bool(p), use_dec=bool(q)) for o, (a, d), x, y, p, q in zip(O, tr, ea, e2, UA, UD)]
        F = Fm.fit(M); af, df = Fm.astrometric(F['x'], F['t0'], T7); out += [A.sep(at, dt, af, df), F['chi2']]
    return out
if __name__ == '__main__':
    q = lambda v, p: float(np.percentile(v, p)); REAL = (0.534, 0.008, 43.9 - 22.5)
    for kind in ('noise', 'bow', 'step'):
        with Pool(12) as pool: R = np.array(pool.map(one, [(k, kind) for k in range(300)], chunksize=2))
        d1, d2, drop = R[:, 3], R[:, 5], R[:, 4] - R[:, 6]
        print(f'{kind}: 300 made-up planets. The first fit lies {q(d1, 50):.3f} deg from the planet in the middle (90th in 100: {q(d1, 90):.3f}); with the high heap lowered, {q(d2, 50):.3f} ({q(d2, 90):.3f}); as near as {REAL[1]:.3f} in {int((d2 <= REAL[1]).sum())} of 300.')
        print(f'      The sum of squares falls by {q(drop, 50):.1f} in the middle (5th in 100: {q(drop, 5):.1f}; 95th: {q(drop, 95):.1f}); by {REAL[2]:.1f} or more in {int((drop >= REAL[2]).sum())} of 300. The high heap has {q(R[:, 2], 50):.0f} nights in the middle; the step found {q(R[:, 0], 50):.2f} sec.')
