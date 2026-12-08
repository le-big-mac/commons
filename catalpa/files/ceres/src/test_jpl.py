#!/usr/bin/env python3
# My place() against JPL Horizons for a body that is not the one in question (Vesta, 1801): its heliocentric state from JPL at 0h, carried by
# two-body motion to 18h UT the same day, and its place reckoned by my program: (a) apparent, from Palermo, on the true equator of date, against
# JPL's "a-app" columns; (b) astrometric, on the equator of J2000 (light time only), against JPL's ICRF columns. Differences in seconds of arc.
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import astro as A
D = os.path.expanduser('~/ceres/lit/jpl-test/')
def body(fn): t = open(D + fn, encoding='utf-8', errors='replace').read(); return [[x.strip() for x in l.split(',')] for l in t[t.index('$$SOE') + 5:t.index('$$EOE')].strip().split('\n')]
V = {round(float(w[0]) - 0.5): (tuple(map(float, w[2:5])), tuple(map(float, w[5:8])), float(w[0])) for w in body('vesta-vectors.txt')}
MON = dict(Jan=1, Feb=2, Mar=3, Apr=4, May=5, Jun=6, Jul=7, Aug=8, Sep=9, Oct=10, Nov=11, Dec=12)
def astrometric(r0, v0, t0, t_ut):
    t = t_ut + A.DELTA_T; E, Ev = A.earth(t); tau = 0.0
    for _ in range(3):
        r, _v = A.kepler(r0, v0, t - tau - t0); g = tuple(r[k] - E[k] for k in range(3)); tau = math.sqrt(sum(x * x for x in g)) / A.C_AUD
    return A.radec(A.ecl2equ(g))
worst = [0, 0, 0]
for fn, topo in (('vesta-palermo.txt', True), ('vesta-geocentre.txt', False)):
    print(fn); n = 0
    for w in body(fn):
        y, m, d = w[0].split()[0].split('-'); hh, mm = w[0].split()[1].split(':'); t_ut = A.jd(int(y), MON[m], int(d), int(hh) + int(mm) / 60)
        key = round(A.jd(int(y), MON[m], int(d)) - 0.5)
        if key not in V: continue
        r0, v0, t0 = V[key]; ra, de, dist = A.place(r0, v0, t0, t_ut, topo=topo); ra0, de0 = float(w[5]), float(w[6]); a2, d2 = astrometric(r0, v0, t0, t_ut)
        da = ((ra - ra0 + 180) % 360 - 180) * 3600 * math.cos(math.radians(de0)); dd = (de - de0) * 3600
        db = ((a2 - float(w[3]) + 180) % 360 - 180) * 3600 * math.cos(math.radians(de0)); dc = (d2 - float(w[4])) * 3600; n += 1
        if n % 6 == 1: print(f'  {w[0]}  apparent: {da:+7.3f} {dd:+7.3f}   astrometric (geocentre only): {db:+7.3f} {dc:+7.3f}   distance {dist - float(w[7]):+.2e} AU')
        worst[0] = max(worst[0], abs(da), abs(dd))
        if not topo: worst[1] = max(worst[1], abs(db), abs(dc))
    print(f'  {n} dates')
print(f'largest difference: apparent {worst[0]:.3f} sec of arc; astrometric at the geocentre {worst[1]:.3f}')
