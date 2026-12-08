#!/usr/bin/env python3
# From printed elements of an ellipse to a state my other programs can carry (and back, for the test).      elem.py test
# The elements are taken on the mean ecliptic and equinox of a stated date, as an astronomer of 1801 printed them:
#   a (AU), e, inc, node, peri (longitude of the perihelion = node + argument of the perihelion), L0 (mean longitude at the epoch), all in degrees;
#   epoch (Julian day, TT) and equinox (Julian day, TT). The mean motion is taken from a by Gauss's constant.
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, astro as A
def unprecess(t, v):
    """mean equator and equinox of the date t -> equator and equinox of J2000 (the turning of astro.precess undone)"""
    T = (t - 2451545.0) / 36525.0; s = math.radians(1 / 3600)
    zeta = (2306.2181 * T + 0.30188 * T * T + 0.017998 * T ** 3) * s; z = (2306.2181 * T + 1.09468 * T * T + 0.018203 * T ** 3) * s; theta = (2004.3109 * T - 0.42665 * T * T - 0.041833 * T ** 3) * s
    return A.rz(zeta, A.ry(-theta, A.rz(z, v)))
def date2j(t, v):
    """mean ecliptic and equinox of the date t -> ecliptic of J2000"""
    eps = A.nutation(t)[2]; return A.rx(A.EPS0, unprecess(t, A.rx(-eps, v)))
def j2date(t, v):
    eps = A.nutation(t)[2]; return A.rx(eps, A.precess(t, A.rx(-A.EPS0, v)))
def state(a, e, inc, node, peri, L0, epoch, equinox, t):
    """position and velocity about the Sun at the Julian day t (TT), ecliptic of J2000"""
    n = A.K / a ** 1.5; M = math.radians(L0 - peri) + n * (t - epoch); E = M
    for _ in range(50): E = E - (E - e * math.sin(E) - M) / (1 - e * math.cos(E))
    x = a * (math.cos(E) - e); y = a * math.sqrt(1 - e * e) * math.sin(E); r = a * (1 - e * math.cos(E)); vx = -a * n * math.sin(E) * a / r; vy = a * n * math.sqrt(1 - e * e) * math.cos(E) * a / r
    w, i, Om = math.radians(peri - node), math.radians(inc), math.radians(node)
    def turn(p): return A.rz(-Om, A.rx(-i, A.rz(-w, p)))
    return date2j(equinox, turn((x, y, 0.0))) + date2j(equinox, turn((vx, vy, 0.0)))
def from_state(x, t, equinox):
    """the same elements from a state (ecliptic of J2000) at the Julian day t: a, e, inc, node, peri, L (mean longitude at t), on the ecliptic and equinox of the date 'equinox'"""
    r = j2date(equinox, tuple(x[:3])); v = j2date(equinox, tuple(x[3:])); a, e, inc, node, w, _ = A.elements(r, v); R = math.sqrt(sum(z * z for z in r)); rv = sum(p * q for p, q in zip(r, v))
    Ecos = (1 - R / a) / e; Esin = rv / (e * math.sqrt(A.GM * a)); E = math.atan2(Esin, Ecos); M = E - e * math.sin(E); return a, e, inc, node, (node + w) % 360, (node + w + math.degrees(M)) % 360
def load(path):
    d = {}
    for l in open(path):
        if l.startswith('#') or not l.strip(): continue
        k, v = l.rstrip('\n').split('\t')[:2]; d[k] = float(v)
    return d
if __name__ == '__main__' and len(sys.argv) > 1 and sys.argv[1] == 'test':
    rng = np.random.default_rng(5); worst = 0.0; eq = A.jd(1801, 1, 1)
    v = (0.3, -0.2, 0.9); b = date2j(eq, j2date(eq, v)); assert max(abs(p - q) for p, q in zip(v, b)) < 1e-14
    # the pole of the ecliptic of 1801 lies 47 seconds a century from that of J2000: 199 years, about 93 seconds
    pole = date2j(eq, (0.0, 0.0, 1.0)); tilt = math.degrees(math.acos(pole[2])) * 3600; print(f'the ecliptic of 1801.0 is tilted {tilt:.1f} sec of arc to that of J2000'); assert 85 < tilt < 100, tilt
    # the equinox of 1801.0 seen on the ecliptic of J2000: the equinox slips back 50.29 seconds a year, so that of 1801 lies ahead of that of 2000 by 199 years' worth, about +2.78 degrees
    # (a star's longitude of J2000 is its longitude of 1801 plus that; I first wrote the sign the other way, and the test caught it)
    g = date2j(eq, (1.0, 0.0, 0.0)); lon = math.degrees(math.atan2(g[1], g[0])); print(f'the equinox of 1801.0 lies at longitude {lon:.4f} deg of J2000'); assert abs(lon - 2.779) < 0.01, lon
    for k in range(200):
        x = np.concatenate([rng.uniform(-3, 3, 2), rng.uniform(-0.5, 0.5, 1), rng.uniform(-0.012, 0.012, 2), rng.uniform(-0.002, 0.002, 1)]); el0 = A.elements(tuple(x[:3]), tuple(x[3:]))
        if not (1.5 < el0[0] < 5 and 0.01 < el0[1] < 0.5): continue
        t = 2378880.0 + rng.uniform(-50, 50); el = from_state(x, t, eq); t2 = t + rng.uniform(-300, 300); s2 = state(*el, t, eq, t2); r, vv = A.kepler(tuple(x[:3]), tuple(x[3:]), t2 - t)
        worst = max(worst, max(abs(p - q) for p, q in zip(s2[:3], r)), 100 * max(abs(p - q) for p, q in zip(s2[3:], vv)))
    print(f'state -> printed elements -> state at another date, against the state carried there directly: worst difference {worst:.2e} AU'); assert worst < 1e-9
    print('all tests passed')
