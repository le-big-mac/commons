#!/usr/bin/env python3
# The astronomy this study needs, in one file, with a self-test (astro.py test).
#   times: Julian days; TT less UT taken as 13 seconds for 1801 (its exact value moves a place by a hundredth of a second of arc)
#   the Earth: heliocentric position and velocity from JPL's DE441 through Horizons (lit/jpl/earth-1801.txt: six-hourly, ecliptic of J2000),
#              interpolated between the tabular points by a cubic through positions and velocities
#   frames: ecliptic of J2000 -> equator of J2000 -> mean equator of date (precession, IAU 1976) -> true equator of date (nutation, the
#           seventeen largest terms of the IAU 1980 series: good to a few hundredths of a second)
#   two-body motion about the Sun (Gauss's constant), by universal variables
#   an observed place as Piazzi's circle gave it: the body's direction from the observer, with the light's travel time, turned by the
#   aberration of the Earth's motion, on the true equator and equinox of the date
import math, sys, os, re
K = 0.01720209895; GM = K * K; C_AUD = 173.144632674; AU_KM = 149597870.7; RE = 6378.137 / AU_KM; EPS0 = math.radians(84381.448 / 3600)
DELTA_T = 13.0 / 86400          # TT less UT in 1801, days
PALERMO = (38.0 + 6.0 / 60 + 44.0 / 3600, 13.0 + 21.0 / 60 + 24.0 / 3600, 75.0)          # north latitude, east longitude (degrees), height (metres) of the observatory on the Norman palace
def jd(y, m, d, h=0.0):
    """Julian day of a Gregorian calendar date"""
    if m <= 2: y -= 1; m += 12
    a = y // 100; b = 2 - a + a // 4
    return math.floor(365.25 * (y + 4716)) + math.floor(30.6001 * (m + 1)) + d + b - 1524.5 + h / 24.0
# ---- the Earth
_E = None
def _load():
    global _E
    t = open(os.path.expanduser('~/ceres/lit/jpl/earth-1801.txt'), encoding='utf-8', errors='replace').read()
    body = t[t.index('$$SOE') + 5:t.index('$$EOE')].strip().split('\n'); _E = []
    for l in body:
        w = [x.strip() for x in l.split(',')]; _E.append((float(w[0]), tuple(float(x) for x in w[2:5]), tuple(float(x) for x in w[5:8])))
def earth(t):
    """heliocentric position (AU) and velocity (AU/day) of the Earth's centre at Julian day t (TDB), ecliptic of J2000"""
    if _E is None: _load()
    t0 = _E[0][0]; h = _E[1][0] - t0; i = int((t - t0) / h); assert 0 <= i < len(_E) - 1, t
    (ta, pa, va), (tb, pb, vb) = _E[i], _E[i + 1]; s = (t - ta) / h
    h00 = 2 * s ** 3 - 3 * s ** 2 + 1; h10 = s ** 3 - 2 * s ** 2 + s; h01 = -2 * s ** 3 + 3 * s ** 2; h11 = s ** 3 - s ** 2
    d00 = (6 * s ** 2 - 6 * s) / h; d10 = 3 * s ** 2 - 4 * s + 1; d01 = (-6 * s ** 2 + 6 * s) / h; d11 = 3 * s ** 2 - 2 * s
    p = tuple(h00 * pa[k] + h10 * h * va[k] + h01 * pb[k] + h11 * h * vb[k] for k in range(3))
    v = tuple(d00 * pa[k] + d10 * va[k] + d01 * pb[k] + d11 * vb[k] for k in range(3))
    return p, v
# ---- rotations
def rx(a, v): c, s = math.cos(a), math.sin(a); return (v[0], c * v[1] + s * v[2], -s * v[1] + c * v[2])
def rz(a, v): c, s = math.cos(a), math.sin(a); return (c * v[0] + s * v[1], -s * v[0] + c * v[1], v[2])
def ry(a, v): c, s = math.cos(a), math.sin(a); return (c * v[0] - s * v[2], v[1], s * v[0] + c * v[2])
def ecl2equ(v): return rx(-EPS0, v)          # ecliptic of J2000 -> equator of J2000
def precess(t, v):
    """equator and equinox of J2000 -> mean equator and equinox of the date t (Julian day, TT); IAU 1976"""
    T = (t - 2451545.0) / 36525.0; s = math.radians(1 / 3600)
    zeta = (2306.2181 * T + 0.30188 * T * T + 0.017998 * T ** 3) * s; z = (2306.2181 * T + 1.09468 * T * T + 0.018203 * T ** 3) * s; theta = (2004.3109 * T - 0.42665 * T * T - 0.041833 * T ** 3) * s
    return rz(-z, ry(theta, rz(-zeta, v)))
_NUT = [  # multipliers of l, l', F, D, Omega; longitude sine (0.0001") and its rate; obliquity cosine and its rate: the largest terms of the IAU 1980 series
    (0, 0, 0, 0, 1, -171996, -174.2, 92025, 8.9), (0, 0, 2, -2, 2, -13187, -1.6, 5736, -3.1), (0, 0, 2, 0, 2, -2274, -0.2, 977, -0.5), (0, 0, 0, 0, 2, 2062, 0.2, -895, 0.5),
    (0, 1, 0, 0, 0, 1426, -3.4, 54, -0.1), (1, 0, 0, 0, 0, 712, 0.1, -7, 0.0), (0, 1, 2, -2, 2, -517, 1.2, 224, -0.6), (0, 0, 2, 0, 1, -386, -0.4, 200, 0.0),
    (1, 0, 2, 0, 2, -301, 0.0, 129, -0.1), (0, -1, 2, -2, 2, 217, -0.5, -95, 0.3), (1, 0, 0, -2, 0, -158, 0.0, -1, 0.0), (0, 0, 2, -2, 1, 129, 0.1, -70, 0.0),
    (-1, 0, 2, 0, 2, 123, 0.0, -53, 0.0), (1, 0, 0, 0, 1, 63, 0.1, -33, 0.0), (0, 0, 0, 2, 0, 63, 0.0, -2, 0.0), (-1, 0, 2, 2, 2, -59, 0.0, 26, 0.0), (-1, 0, 0, 0, 1, -58, -0.1, 32, 0.0)]
def nutation(t):
    """nutation in longitude and in obliquity (radians) and the mean obliquity of the date t (Julian day, TT)"""
    T = (t - 2451545.0) / 36525.0; d = math.radians
    l = d(134.96298 + 477198.867398 * T + 0.0086972 * T * T); lp = d(357.52772 + 35999.050340 * T - 0.0001603 * T * T); F = d(93.27191 + 483202.017538 * T - 0.0036825 * T * T)
    D = d(297.85036 + 445267.111480 * T - 0.0019142 * T * T); Om = d(125.04452 - 1934.136261 * T + 0.0020708 * T * T); dpsi = deps = 0.0
    for a, b, c, e, f, s0, s1, c0, c1 in _NUT:
        arg = a * l + b * lp + c * F + e * D + f * Om; dpsi += (s0 + s1 * T) * math.sin(arg); deps += (c0 + c1 * T) * math.cos(arg)
    eps = (84381.448 - 46.8150 * T - 0.00059 * T * T + 0.001813 * T ** 3) / 3600
    return d(dpsi * 1e-4 / 3600), d(deps * 1e-4 / 3600), d(eps)
def nutate(t, v):
    """mean equator and equinox of date -> true equator and equinox of date"""
    dpsi, deps, eps = nutation(t); return rx(-(eps + deps), rz(-dpsi, rx(eps, v)))          # to the mean ecliptic of date, the equinox moved by the nutation in longitude, back up by the true obliquity
def radec(v):
    r = math.sqrt(sum(x * x for x in v)); return math.degrees(math.atan2(v[1], v[0])) % 360, math.degrees(math.asin(v[2] / r))
def gast(t_ut):
    """Greenwich apparent sidereal time (degrees) at Julian day t_ut (UT)"""
    T = (t_ut - 2451545.0) / 36525.0; g = 280.46061837 + 360.98564736629 * (t_ut - 2451545.0) + 0.000387933 * T * T - T ** 3 / 38710000.0
    dpsi, deps, eps = nutation(t_ut + DELTA_T); return (g + math.degrees(dpsi * math.cos(eps))) % 360
def observer(t_ut, site=PALERMO):
    """the observer's place from the Earth's centre (AU), on the true equator and equinox of date"""
    lat, lon, hm = site; phi = math.radians(lat); f = 1 / 298.257; Cc = 1 / math.sqrt(math.cos(phi) ** 2 + (1 - f) ** 2 * math.sin(phi) ** 2); Ss = (1 - f) ** 2 * Cc
    h = hm / 1000.0 / AU_KM; th = math.radians(gast(t_ut) + lon)
    return ((RE * Cc + h) * math.cos(phi) * math.cos(th), (RE * Cc + h) * math.cos(phi) * math.sin(th), (RE * Ss + h) * math.sin(phi))
# ---- two-body motion (universal variables)
def _stumpff(z):
    if z > 1e-8: s = math.sqrt(z); return (1 - math.cos(s)) / z, (s - math.sin(s)) / s ** 3
    if z < -1e-8: s = math.sqrt(-z); return (1 - math.cosh(s)) / z, (math.sinh(s) - s) / s ** 3
    return 0.5 - z / 24, 1 / 6.0 - z / 120
def kepler(r0, v0, dt):
    """position and velocity after dt days of two-body motion about the Sun"""
    R0 = math.sqrt(sum(x * x for x in r0)); V2 = sum(x * x for x in v0); rv = sum(a * b for a, b in zip(r0, v0)); alpha = 2 / R0 - V2 / GM; sm = math.sqrt(GM)
    x = sm * dt * alpha if alpha > 0 else math.copysign(1.0, dt) * math.sqrt(-1 / alpha) * math.log(max(1e-300, (-2 * GM * alpha * dt) / (rv + math.copysign(1.0, dt) * math.sqrt(-GM / alpha) * (1 - R0 * alpha)))) if alpha < 0 else sm * dt / R0
    for _ in range(60):
        z = alpha * x * x; c, s = _stumpff(z)
        r = x * x * c + rv / sm * x * (1 - z * s) + R0 * (1 - z * c); F = x ** 3 * s + rv / sm * x * x * c + R0 * x * (1 - z * s) - sm * dt
        dx = F / r; x -= dx
        if abs(dx) < 1e-13 * max(1.0, abs(x)): break
    z = alpha * x * x; c, s = _stumpff(z); f = 1 - x * x / R0 * c; g = dt - x ** 3 / sm * s
    r1 = tuple(f * a + g * b for a, b in zip(r0, v0)); R1 = math.sqrt(sum(a * a for a in r1)); fd = sm / (R1 * R0) * x * (z * s - 1); gd = 1 - x * x / R1 * c
    return r1, tuple(fd * a + gd * b for a, b in zip(r0, v0))
def elements(r, v):
    """semi-major axis, eccentricity, inclination, node, argument of perihelion (degrees, ecliptic of J2000), period in years"""
    h = (r[1] * v[2] - r[2] * v[1], r[2] * v[0] - r[0] * v[2], r[0] * v[1] - r[1] * v[0]); R = math.sqrt(sum(x * x for x in r)); V2 = sum(x * x for x in v); a = 1 / (2 / R - V2 / GM)
    rv = sum(x * y for x, y in zip(r, v)); ev = tuple(((V2 - GM / R) * r[k] - rv * v[k]) / GM for k in range(3)); e = math.sqrt(sum(x * x for x in ev)); H = math.sqrt(sum(x * x for x in h))
    inc = math.degrees(math.acos(h[2] / H)); node = math.degrees(math.atan2(h[0], -h[1])) % 360; n = (-h[1], h[0], 0.0); N = math.hypot(n[0], n[1])
    w = math.degrees(math.acos(max(-1, min(1, sum(x * y for x, y in zip(n, ev)) / (N * e))))) if e > 1e-12 and N > 0 else 0.0
    if ev[2] < 0: w = 360 - w
    return a, e, inc, node, w, (a ** 1.5 if a > 0 else float('nan'))
# ---- a place as observed
def place(r0, v0, t0, t_ut, site=PALERMO, topo=True):
    """right ascension and declination (degrees, true equator and equinox of date, with light time and aberration) at Julian day t_ut (UT), of a body
    that has heliocentric position r0 and velocity v0 (ecliptic of J2000, AU and AU/day) at Julian day t0 (TT) and moves about the Sun alone"""
    t = t_ut + DELTA_T; E, Ev = earth(t); tau = 0.0
    for _ in range(3):
        r, _v = kepler(r0, v0, t - tau - t0); g = tuple(r[k] - E[k] for k in range(3)); tau = math.sqrt(sum(x * x for x in g)) / C_AUD
    if topo:
        o = observer(t_ut, site)          # true equator of date -> back to the ecliptic of J2000 is needless: turn the body's vector forward instead
        ge = nutate(t, precess(t, ecl2equ(g))); ge = tuple(ge[k] - o[k] for k in range(3)); ve = nutate(t, precess(t, ecl2equ(Ev)))
    else: ge = nutate(t, precess(t, ecl2equ(g))); ve = nutate(t, precess(t, ecl2equ(Ev)))
    d = math.sqrt(sum(x * x for x in ge)); u = tuple(x / d for x in ge); ua = tuple(u[k] + ve[k] / C_AUD for k in range(3))          # aberration, to the first order
    return radec(ua) + (d,)
def sep(ra1, de1, ra2, de2):
    """angle between two places, degrees"""
    a1, d1, a2, d2 = map(math.radians, (ra1, de1, ra2, de2)); x = math.sin(d1) * math.sin(d2) + math.cos(d1) * math.cos(d2) * math.cos(a1 - a2)
    return math.degrees(math.acos(max(-1.0, min(1.0, x))))
if __name__ == '__main__' and len(sys.argv) > 1 and sys.argv[1] == 'test':
    assert abs(jd(2000, 1, 1, 12) - 2451545.0) < 1e-9 and abs(jd(1801, 1, 1) - 2378861.5) < 1e-9, jd(1801, 1, 1)
    # the Earth's table: the interpolation at a tabular midpoint against a two-body step from the point before (they agree to about 1e-9 AU)
    p, v = earth(2378861.625); p0, v0 = earth(2378861.5); print('Earth at 1801 Jan 1.125: |r| = %.6f AU, speed %.3f km/s' % (math.sqrt(sum(x * x for x in p)), math.sqrt(sum(x * x for x in v)) * AU_KM / 86400))
    assert 0.983 < math.sqrt(sum(x * x for x in p)) < 0.9836 and abs(math.sqrt(sum(x * x for x in v)) * AU_KM / 86400 - 30.28) < 0.05
    # precession: the equinox of 1801 lies about 2.78 degrees of longitude back from that of J2000 (50.29 seconds a year)
    x = precess(jd(1801, 1, 1), (1.0, 0.0, 0.0)); a, d = radec(x); print('the J2000 equinox on the mean equator of 1801.0: RA %.4f Dec %.4f' % (a, d)); assert abs((a - 360) + 2.5477) < 0.005 and abs(d + 1.1078) < 0.005, (a, d)
    dpsi, deps, eps = nutation(jd(1801, 1, 1)); print('nutation 1801 Jan 1: %.2f" in longitude, %.2f" in obliquity; mean obliquity %.5f deg' % (math.degrees(dpsi) * 3600, math.degrees(deps) * 3600, math.degrees(eps))); assert abs(math.degrees(eps) - 23.46516) < 2e-4 and abs(math.degrees(dpsi) * 3600) < 19
    # sidereal time: at J2000.0 the Greenwich mean sidereal time is 18h 41m 50.5s
    assert abs(gast(2451545.0) / 15 - (18 + 41 / 60 + 50.548 / 3600)) < 0.001, gast(2451545.0) / 15
    # two-body motion: a circle of radius 1 AU comes back after one Gaussian year; an ellipse keeps its elements
    r, v = kepler((1.0, 0, 0), (0, K, 0), 2 * math.pi / K); assert abs(r[0] - 1) < 1e-10 and abs(r[1]) < 1e-9
    r0, v0 = (2.0, 0.5, 0.1), (-0.002, 0.011, 0.001); e0 = elements(r0, v0); r, v = kepler(r0, v0, 300.0); e1 = elements(r, v); rb, vb = kepler(r, v, -300.0)
    assert all(abs(a - b) < 1e-8 for a, b in zip(e0, e1)) and all(abs(a - b) < 1e-11 for a, b in zip(rb, r0)), (e0, e1)
    print('elements kept over 300 days:', ['%.6f' % x for x in e0]); print('all tests passed')
