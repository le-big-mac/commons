#!/usr/bin/env python3
# AFTERWARDS (after the scoring; under no fingerprint of the lock; no line of the sheet). Is the bow in the declinations what put the fit half a
# degree off?        look1.py plant | real
# The measure: take from the declinations the best parabola through their errors (printed less true) over the figures that enter the fit, keeping
# the parabola's middle value (so only the bend and the slope go, not the zero point), fit again, and see how far the fit then lies from the truth.
#   plant : the measure tried where the truth is planted: 200 made-up planets like the path with no bow, and the same 200 with a bow of 3.4 sec
#           in the declinations (the sheet's dry2 row). If the measure is sound, the second set after the taking-out should look like the first
#           after the taking-out; the first shows what the measure gains from pure chance errors alone.
#   real  : the same on Piazzi's rows against JPL; and the same with the slope only, and for the right ascensions.
import os, sys, math
sys.path.insert(0, os.path.expanduser('~/ceres/src')); sys.argv = sys.argv[:2]
import numpy as np, astro as A, obs, fit as Fm, dry as D
from multiprocessing import Pool
O, CT, T0, T7 = D.O, D.CT, D.T0, D.T7; TT = np.array([c.t for c in CT]); XX = (TT - TT[0]) / (TT[-1] - TT[0]) - 0.5
UA = np.array([o['mark'] != '::' for o in O]); UD = np.array([not o['est'] for o in O])
def takeout(y, use, deg):
    """y less the best polynomial of degree deg through y over the figures used, the polynomial's value at the middle of the arc kept"""
    c = np.polyfit(XX[use], y[use], deg); return y - (np.polyval(c, XX) - np.polyval(c, 0.0))
def one(args):
    k, bow = args; rng = np.random.default_rng([21, k])
    while True:
        x1 = D.draw(rng)
        if x1 is not None and D.like(x1): break
    r, v = A.kepler(tuple(x1[:3]), tuple(x1[3:]), T0 - CT[0].t); xt = np.array(r + v); sgn = rng.choice((-1, 1)); ea = rng.standard_normal(len(O)) * Fm.SRA; ed = rng.standard_normal(len(O)) * Fm.SDEC + sgn * bow * (4 * XX * XX - 0.5)
    tr = [Fm.apparent(xt, T0, c) for c in CT]; at, dt = Fm.astrometric(xt, T0, T7); out = []
    for mode in ('as it is', 'bow out of Dec'):
        e2 = takeout(ed, UD, 2) if mode != 'as it is' else ed
        M = [dict(t=o['t'], ra=a + x / 3600 / math.cos(math.radians(d)), dec=d + y / 3600, use_ra=bool(p), use_dec=bool(q)) for o, (a, d), x, y, p, q in zip(O, tr, ea, e2, UA, UD)]
        F = Fm.fit(M); af, df = Fm.astrometric(F['x'], F['t0'], T7); out.append(A.sep(at, dt, af, df))
    return out
if sys.argv[1] == 'plant':
    for bow in (0.0, 3.4):
        with Pool(12) as pool: R = np.array(pool.map(one, [(k, bow) for k in range(200)], chunksize=2))
        q = lambda v, p: float(np.percentile(v, p))
        print(f'200 made-up planets like the path, a bow of {bow} sec planted in the declinations: as it is: middle {q(R[:, 0], 50):.3f}, 90th in 100 {q(R[:, 0], 90):.3f}, most {R[:, 0].max():.3f}; with the parabola taken out of the declinations: middle {q(R[:, 1], 50):.3f}, 90th {q(R[:, 1], 90):.3f}, most {R[:, 1].max():.3f} deg')
else:
    TD = os.path.expanduser('~/ceres/lit/jpl-ceres/')
    def body(fn): t = open(TD + fn, encoding='utf-8', errors='replace').read(); return [[x.strip() for x in l.split(',')] for l in t[t.index('$$SOE') + 5:t.index('$$EOE')].strip().split('\n')]
    PAL = body('palermo.txt'); G = {w[0]: (float(w[3]), float(w[4])) for w in body('geocentre.txt')}; at, dt = G['1801-Dec-07 18:00']
    tra = np.array([float(w[6]) for w in PAL]); tde = np.array([float(w[7]) for w in PAL]); ra = np.array([o['ra'] for o in O]); de = np.array([o['dec'] for o in O]); cd = np.cos(np.radians(de))
    ea = ((ra - tra + 180) % 360 - 180) * 3600 * cd; ed = (de - tde) * 3600
    def run(label, ea2, ed2):
        M = [dict(t=o['t'], ra=a + x / 3600 / c, dec=d + y / 3600, use_ra=bool(p), use_dec=bool(q)) for o, a, d, x, y, c, p, q in zip(O, tra, tde, ea2, ed2, cd, UA, UD)]
        F = Fm.fit(M); af, df = Fm.astrometric(F['x'], F['t0'], T7); el = A.elements(tuple(F['x'][:3]), tuple(F['x'][3:])); print(f"   {label}: {A.sep(at, dt, af, df):.3f} deg from the truth on 7 Dec (half-axis {el[0]:.4f}, eccentricity {el[1]:.4f}; chi-square {F['chi2']:.1f})")
    print('Piazzi\'s rows, their errors against JPL changed as said and fitted again:')
    run('as printed', ea, ed); run('the parabola taken out of the declinations', ea, takeout(ed, UD, 2)); run('the straight slope only taken out of the declinations', ea, takeout(ed, UD, 1))
    run('the parabola taken out of the right ascensions only', takeout(ea, UA, 2), ed); run('the parabola taken out of both', takeout(ea, UA, 2), takeout(ed, UD, 2))
    run('every error taken out (the true places at the rows\' instants, as JPL gives them)', 0 * ea, 0 * ed)
    e4 = ed.copy(); e4[:4] = e4[:4] - (np.median(ed[:4][UD[:4]]) - np.median(ed[4:][UD[4:]])); run('the declinations of 1 to 4 January lowered to the middle of the others (by %.1f sec)' % (np.median(ed[:4][UD[:4]]) - np.median(ed[4:][UD[4:]])), ea, e4)
