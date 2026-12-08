#!/usr/bin/env python3
# How rough are Piazzi's places? Without any orbit: a polynomial in time through the right ascensions and one through the declinations
# (least squares, the rows marked "::" and the estimated declination of 11 January left out of the fitting but printed), and what is left over.
# For the degree: the same on a made-up planet's noise-free places at the same times shows how much a polynomial of that degree itself leaves.
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, astro as A, obs
O = obs.load(); t = np.array([o['t'] for o in O]); tm = t.mean(); x = (t - tm) / 20.0
ra = np.array([o['ra'] for o in O]); de = np.array([o['dec'] for o in O]); cd = np.cos(np.radians(de))
use_ra = np.array([o['mark'] != '::' for o in O]); use_de = np.array([not o['est'] for o in O])
def left(y, use, deg, scale):
    c = np.polyfit(x[use], y[use], deg); r = (y - np.polyval(c, x)) * 3600 * scale; n = use.sum(); return r, math.sqrt((r[use] ** 2).sum() / (n - deg - 1))
# a made-up planet in the main belt, seen noise-free at the same instants
r0, v0 = (-1.2, 2.3, 0.15), (-0.0100, -0.0052, 0.0011); mra = []; mde = []
for o in O:
    a, d, _ = A.place(r0, v0, tm, o['t']); mra.append(a); mde.append(d)
mra = np.array(mra); mde = np.array(mde); print('made-up planet: a %.3f e %.3f i %.2f; it moved %.2f deg in RA, %.2f in Dec' % (A.elements(r0, v0)[:3] + (mra.max() - mra.min(), mde.max() - mde.min())))
print('degree   left by the polynomial on the made-up planet (RA, Dec; sec)    Piazzi: scatter about the polynomial (RA on the sky, Dec; sec)')
for deg in range(2, 9):
    a = left(mra, use_ra, deg, np.cos(np.radians(mde)))[1]; b = left(mde, use_de, deg, 1.0)[1]; c = left(ra, use_ra, deg, cd)[1]; d = left(de, use_de, deg, 1.0)[1]
    print(f'  {deg}        {a:8.3f} {b:8.3f}                                         {c:8.2f} {d:8.2f}')
deg = 5; rr, sr = left(ra, use_ra, deg, cd); rd, sd = left(de, use_de, deg, 1.0)
print(f'row by row at degree {deg} (sec): RA on the sky, Dec; "x" = left out of the fitting')
for o, a, b, ua, ud in zip(O, rr, rd, use_ra, use_de): print(f"  {o['date']}  {a:+7.1f}{' ' if ua else 'x'} {b:+7.1f}{' ' if ud else 'x'}  {o['mark']}")
