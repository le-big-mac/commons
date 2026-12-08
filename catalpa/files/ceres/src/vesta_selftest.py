#!/usr/bin/env python3
# Why does the whole chain, run on Vesta with no made-up errors, land 0.03 deg from JPL in December when leaving out the planets' pull costs 0.007?
# Three fits, each carried to 7 December and set beside JPL's Vesta:
#   (a) of JPL's apparent places at Piazzi's instants (the dress rehearsal with no errors)
#   (b) of my own program's places for JPL's true state of the middle of the arc (so making and fitting agree exactly)
#   (c) of (b)'s places with the row-by-row difference JPL-less-mine halved (if that difference is the cause, the miss should fall about halfway to (b)'s)
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, astro as A, obs, fit as Fm
TD = os.path.expanduser('~/ceres/lit/jpl-vesta/')
def body(fn): t = open(TD + fn, encoding='utf-8', errors='replace').read(); return [[x.strip() for x in l.split(',')] for l in t[t.index('$$SOE') + 5:t.index('$$EOE')].strip().split('\n')]
O = obs.load(); PAL = body('palermo.txt'); V = body('vectors.txt')[0]; xt = np.array([float(z) for z in V[2:8]]); t0 = float(V[0])
G = {w[0]: (float(w[3]), float(w[4])) for w in body('geocentre.txt')}; ja, jd_ = G['1801-Dec-07 18:00']; T7 = A.jd(1801, 12, 7, 18.0)
mine = [Fm.apparent(xt, t0, Fm.Ctx(o['t'])) for o in O]; jpl = [(float(w[6]), float(w[7])) for w in PAL]
dra = np.array([(j[0] - m[0]) * 3600 * math.cos(math.radians(j[1])) for j, m in zip(jpl, mine)]); dde = np.array([(j[1] - m[1]) * 3600 for j, m in zip(jpl, mine)])
print('JPL\'s apparent place less mine for JPL\'s own state, along the arc (sec): RA on the sky %+.2f to %+.2f, Dec %+.2f to %+.2f' % (dra.min(), dra.max(), dde.min(), dde.max()))
for label, k in (('(a) JPL\'s places', 1.0), ('(b) my places for JPL\'s state', 0.0), ('(c) halfway', 0.5)):
    M = [dict(t=o['t'], ra=m[0] + k * (j[0] - m[0]), dec=m[1] + k * (j[1] - m[1]), use_ra=(o['mark'] != '::'), use_dec=(not o['est'])) for o, m, j in zip(O, mine, jpl)]
    F = Fm.fit(M); a, d = Fm.astrometric(F['x'], F['t0'], T7); print(f'   {label}: 7 Dec {A.sep(a, d, ja, jd_) * 3600:6.1f} sec of arc from JPL\'s Vesta ({A.sep(a, d, ja, jd_):.4f} deg)')
