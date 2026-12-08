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
PRECESSION_DAILY = 50.25 / 365.25          # seconds of arc a day: what a "tropical" daily motion has over the sidereal one
def from_print(d, hour=None, day=0.0):
    """The printed figures (a dict from load()) to what state() takes. Keys, all as printed: 'loga' or 'a' (half-axis, AU) or, failing both, 'daily'
    (mean daily motion, sec of arc; with 'tropical' = 1 if the print calls it tropical); 'e'; 'inc'; 'node'; 'peri' or 'aphelion'; 'L0' (mean longitude
    at the epoch); the epoch as printed: 'epoch_y', 'epoch_m', 'epoch_d', 'epoch_h' (hours of mean time counted from MIDNIGHT: 12 = mean noon) and
    'meridian' (east longitude of the epoch's meridian, degrees); 'equinox_y' (decimal year of the mean equinox; if absent, the epoch's).
    hour, day: another hour for the epoch, or a shift in days, to show what a different reading of the epoch would do."""
    if 'loga' in d: a = 10 ** d['loga']
    elif 'a' in d: a = d['a']
    else: n = (d['daily'] - (PRECESSION_DAILY if d.get('tropical', 0) else 0.0)) / 3600.0; a = (math.degrees(A.K) / n) ** (2.0 / 3.0)
    peri = d['peri'] if 'peri' in d else (d['aphelion'] + 180.0) % 360
    h = d['epoch_h'] if hour is None else hour; epoch = A.jd(int(d['epoch_y']), int(d['epoch_m']), int(d['epoch_d']), h - d['meridian'] / 15.0) + day + A.DELTA_T
    equinox = epoch if 'equinox_y' not in d else A.jd(int(d['equinox_y']), 1, 1) + (d['equinox_y'] - int(d['equinox_y'])) * 365.25
    return dict(a=a, e=d['e'], inc=d['inc'], node=d['node'], peri=peri, L0=d['L0'], epoch=epoch, equinox=equinox)
def state_from_print(d, t, hour=None, day=0.0): g = from_print(d, hour, day); return state(g['a'], g['e'], g['inc'], g['node'], g['peri'], g['L0'], g['epoch'], g['equinox'], t)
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
    # from_print: an epoch "31 December 1800, mean noon at Seeberg" and a daily motion in place of the half-axis
    d = dict(daily=770.0, tropical=1, e=0.08, inc=10.0, node=81.0, aphelion=326.0, L0=77.0, epoch_y=1800, epoch_m=12, epoch_d=31, epoch_h=12.0, meridian=10.73)
    g = from_print(d); n_sid = math.degrees(A.K / g['a'] ** 1.5) * 3600; assert abs(n_sid - (770.0 - PRECESSION_DAILY)) < 1e-9, n_sid
    assert abs(g['epoch'] - (A.jd(1800, 12, 31, 12.0) - 10.73 / 360 + A.DELTA_T)) < 1e-9 and abs(g['equinox'] - g['epoch']) < 1e-12 and abs(g['peri'] - 146.0) < 1e-12
    assert abs(from_print(d, hour=0.0)['epoch'] - g['epoch'] + 0.5) < 1e-9 and abs(from_print(d, day=1.0)['epoch'] - g['epoch'] - 1.0) < 1e-9
    print('from_print: the epoch, the aphelion and a tropical daily motion are turned as the sheet says')
    print('all tests passed')
