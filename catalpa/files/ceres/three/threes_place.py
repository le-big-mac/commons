#!/usr/bin/env python3
# For the page "Three evenings": an ellipse through every three of the eighteen evenings whose right ascension and declination both enter the
# fit (816 threes), by the same program as the fit of the whole table, and where each puts the planet on 7 December 1801 at 18 h UT: degrees
# east and north of JPL's place for Ceres (in the plane of the sky about that place), how far off, and in which direction on the sphere (the
# bearing, counted from north through east). Writes threes-place.tsv.
import os, sys, math, itertools
sys.path.insert(0, os.path.expanduser('~/ceres/src')); sys.argv = sys.argv[:1]
import numpy as np, astro as A, obs, fit as Fm
from multiprocessing import Pool
B = os.path.expanduser('~/ceres/'); TD = B + 'lit/jpl-ceres/'
def body(fn): t = open(TD + fn, encoding='utf-8', errors='replace').read(); return [[x.strip() for x in l.split(',')] for l in t[t.index('$$SOE') + 5:t.index('$$EOE')].strip().split('\n')]
O = obs.load(); G = {w[0]: (float(w[3]), float(w[4])) for w in body('geocentre.txt')}; at, dt = G['1801-Dec-07 18:00']; T7 = A.jd(1801, 12, 7, 18.0)
OK = [i for i, o in enumerate(O) if o['mark'] != '::' and not o['est']]; assert len(OK) == 18
def one(tr):
    Q = [dict(O[i]) for i in tr]
    for q in Q: q['use_ra'] = q['use_dec'] = True
    try:
        F = Fm.fit(Q)
        if F is None: return list(tr) + [float('nan')] * 6
        a, d = Fm.astrometric(F['x'], F['t0'], T7); e, n = Fm.plane(a, d, at, dt); el = A.elements(tuple(F['x'][:3]), tuple(F['x'][3:])); ar, dr, a0, d0 = map(math.radians, (a, d, at, dt))
        pa = math.degrees(math.atan2(math.sin(ar - a0) * math.cos(dr), math.cos(d0) * math.sin(dr) - math.sin(d0) * math.cos(dr) * math.cos(ar - a0))) % 360; return list(tr) + [e, n, A.sep(at, dt, a, d), el[0], el[1], pa]
    except Exception: return list(tr) + [float('nan')] * 6
if __name__ == '__main__':
    with Pool(12) as pool: R = pool.map(one, list(itertools.combinations(OK, 3)), chunksize=4)
    with open(B + 'three/threes-place.tsv', 'w') as f:
        f.write('first\tmiddle\tlast\teast_deg\tnorth_deg\tapart_deg\thalf_axis_au\teccentricity\tbearing_deg\n')
        for i, j, k, e, n, s, a, ec, pa in R: f.write(f'{O[int(i)]["date"]}\t{O[int(j)]["date"]}\t{O[int(k)]["date"]}\t{e:+.4f}\t{n:+.4f}\t{s:.4f}\t{a:.4f}\t{ec:.4f}\t{pa:.1f}\n')
    S = np.array([r[5] for r in R]); E = np.array([r[7] for r in R]); AX = np.array([r[6] for r in R]); print(f'{len(R)} threes; an orbit for {int((~np.isnan(S)).sum())}; a closed ellipse for {int(((E < 1) & (AX > 0)).sum())} (for the others the orbit through the three evenings is an open curve); nearest {np.nanmin(S):.4f} deg, farthest {np.nanmax(S):.2f}; within 0.25 deg {int((S <= 0.25).sum())}, within 1 deg {int((S <= 1).sum())}, beyond 5 deg {int((S > 5).sum())}, beyond 20 deg {int((S > 20).sum())}')
