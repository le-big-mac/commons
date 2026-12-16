#!/usr/bin/env python3
"""Star places for Maskelyne's sector observations of 1774: the apparent declination of a catalogue star at its
upper passage over the meridian of Schiehallion on a given date.

Catalogue: the Bright Star Catalogue, 5th ed. (VizieR V/50: J2000 place to 0.1 s and 1", proper motion to 0.001"/yr).
Reckoning: proper motion from 2000.0, precession by the IAU (1976) angles, nutation by the largest terms of the IAU
(1980) series as tabulated by Meeus (ch. 22), annual aberration by Meeus's formula 23.3 with the Sun's true
longitude (ch. 25) and the constant 20.49552". No parallax, no refraction, no diurnal aberration (it does not touch
the declination on the meridian).

A mean place good to a second is enough here: every star gets an unknown of its own in the fit, and what the
reckoning must give rightly is how the declination CHANGES between two dates some weeks apart.

usage: stars.py NAME CON YYYY-MM-DD [...]     e.g. stars.py alpha Cas 1774-07-28
"""
import os, sys, math, gzip, datetime

HOME = os.path.expanduser('~/maskelyne/')
LON = -4.10            # Schiehallion, degrees east
LAT0 = 56.0 + 40.0 / 60.0   # a round latitude, only to say how far from the zenith a star should pass
KAPPA = 20.49552       # constant of aberration, seconds
AS = math.pi / 648000.0
GREEK = dict(alpha='Alp', beta='Bet', gamma='Gam', delta='Del', epsilon='Eps', zeta='Zet', eta='Eta', theta='The', iota='Iot', kappa='Kap',
             mu='Mu', nu='Nu', xi='Xi', omicron='Omi', pi='Pi', rho='Rho', sigma='Sig', tau='Tau', upsilon='Ups', phi='Phi', chi='Chi', psi='Psi', omega='Ome')
GREEK['lambda'] = 'Lam'

# the largest terms of the 1980 nutation series: multiples of D, M, M', F, Omega; longitude (0.0001") and its rate per century; obliquity and its rate
NUT = [
    (0, 0, 0, 0, 1, -171996, -174.2, 92025, 8.9), (-2, 0, 0, 2, 2, -13187, -1.6, 5736, -3.1), (0, 0, 0, 2, 2, -2274, -0.2, 977, -0.5),
    (0, 0, 0, 0, 2, 2062, 0.2, -895, 0.5), (0, 1, 0, 0, 0, 1426, -3.4, 54, -0.1), (0, 0, 1, 0, 0, 712, 0.1, -7, 0.0),
    (-2, 1, 0, 2, 2, -517, 1.2, 224, -0.6), (0, 0, 0, 2, 1, -386, -0.4, 200, 0.0), (0, 0, 1, 2, 2, -301, 0.0, 129, -0.1),
    (-2, -1, 0, 2, 2, 217, -0.5, -95, 0.3), (-2, 0, 1, 0, 0, -158, 0.0, 0, 0.0), (-2, 0, 0, 2, 1, 129, 0.1, -70, 0.0),
    (0, 0, -1, 2, 2, 123, 0.0, -53, 0.0), (2, 0, 0, 0, 0, 63, 0.0, 0, 0.0), (0, 0, 1, 0, 1, 63, 0.1, -33, 0.0),
    (2, 0, -1, 2, 2, -59, 0.0, 26, 0.0), (0, 0, -1, 0, 1, -58, -0.1, 32, 0.0), (0, 0, 1, 2, 1, -51, 0.0, 27, 0.0),
    (-2, 0, 2, 0, 0, 48, 0.0, 0, 0.0), (0, 0, -2, 2, 1, 46, 0.0, -24, 0.0), (2, 0, 0, 2, 2, -38, 0.0, 16, 0.0),
    (0, 0, 2, 2, 2, -31, 0.0, 13, 0.0), (0, 0, 2, 0, 0, 29, 0.0, 0, 0.0), (-2, 0, 1, 2, 2, 29, 0.0, -12, 0.0),
    (0, 0, 0, 2, 0, 26, 0.0, 0, 0.0), (-2, 0, 0, 2, 0, -22, 0.0, 0, 0.0), (0, 0, -1, 2, 1, 21, 0.0, -10, 0.0),
    (0, 2, 0, 0, 0, 17, -0.1, 0, 0.0), (2, 0, -1, 0, 1, 16, 0.0, -8, 0.0), (-2, 2, 0, 2, 2, -16, 0.1, 7, 0.0),
    (0, 1, 0, 0, 1, -15, 0.0, 9, 0.0),
]


def jd_of(y, m, d):
    """Julian day number at 0h of a Gregorian date (d may carry a fraction)"""
    if m <= 2:
        y -= 1; m += 12
    a = y // 100; b = 2 - a + a // 4
    return math.floor(365.25 * (y + 4716)) + math.floor(30.6001 * (m + 1)) + d + b - 1524.5


def load_bsc():
    S = []
    for line in gzip.open(HOME + 'lit/cat/bsc-catalog.gz', 'rt', encoding='latin-1'):
        if len(line) < 160 or not line[75:77].strip():
            continue
        try:
            ra = (int(line[75:77]) + int(line[77:79]) / 60.0 + float(line[79:83]) / 3600.0) * 15.0
            de = (int(line[84:86]) + int(line[86:88]) / 60.0 + int(line[88:90]) / 3600.0) * (-1 if line[83] == '-' else 1)
            pmra = float(line[148:154]); pmde = float(line[154:160])
            v = float(line[102:107]) if line[102:107].strip() else 99.0
        except ValueError:
            continue
        S.append(dict(hr=int(line[0:4]), flam=line[4:7].strip(), bayer=line[7:11].strip(), con=line[11:14].strip(), ra=ra, de=de, pmra=pmra, pmde=pmde, v=v))
    return S


def obliquity(T):
    return (23 * 3600 + 26 * 60 + 21.448 - 46.8150 * T - 0.00059 * T * T + 0.001813 * T ** 3) * AS


def nutation(T):
    """(dpsi, deps) in radians"""
    r = math.radians
    D = r(297.85036 + 445267.111480 * T - 0.0019142 * T * T + T ** 3 / 189474.0)
    M = r(357.52772 + 35999.050340 * T - 0.0001603 * T * T - T ** 3 / 300000.0)
    Mp = r(134.96298 + 477198.867398 * T + 0.0086972 * T * T + T ** 3 / 56250.0)
    F = r(93.27191 + 483202.017538 * T - 0.0036825 * T * T + T ** 3 / 327270.0)
    Om = r(125.04452 - 1934.136261 * T + 0.0020708 * T * T + T ** 3 / 450000.0)
    dpsi = deps = 0.0
    for (a, b, c, d, e, s0, s1, c0, c1) in NUT:
        arg = a * D + b * M + c * Mp + d * F + e * Om
        dpsi += (s0 + s1 * T) * math.sin(arg); deps += (c0 + c1 * T) * math.cos(arg)
    return dpsi * 1e-4 * AS, deps * 1e-4 * AS


def sun(T):
    """the Sun's true longitude (mean equinox of date), the eccentricity, the longitude of perihelion; radians"""
    L0 = 280.46646 + 36000.76983 * T + 0.0003032 * T * T
    M = math.radians(357.52911 + 35999.05029 * T - 0.0001537 * T * T)
    e = 0.016708634 - 0.000042037 * T - 0.0000001267 * T * T
    C = (1.914602 - 0.004817 * T - 0.000014 * T * T) * math.sin(M) + (0.019993 - 0.000101 * T) * math.sin(2 * M) + 0.000289 * math.sin(3 * M)
    return math.radians((L0 + C) % 360.0), e, math.radians(102.93735 + 1.71946 * T + 0.00046 * T * T)


def apparent(star, jd, parts=False):
    """apparent right ascension and declination (radians) of a catalogue star at a Julian date"""
    T = (jd - 2451545.0) / 36525.0; yrs = T * 100.0
    de0 = math.radians(star['de'] + star['pmde'] * yrs / 3600.0)
    ra0 = math.radians(star['ra'] + star['pmra'] * yrs / 3600.0 / math.cos(math.radians(star['de'])))
    # precession from J2000 to the date
    zeta = (2306.2181 * T + 0.30188 * T * T + 0.017998 * T ** 3) * AS
    z = (2306.2181 * T + 1.09468 * T * T + 0.018203 * T ** 3) * AS
    th = (2004.3109 * T - 0.42665 * T * T - 0.041833 * T ** 3) * AS
    A = math.cos(de0) * math.sin(ra0 + zeta)
    B = math.cos(th) * math.cos(de0) * math.cos(ra0 + zeta) - math.sin(th) * math.sin(de0)
    Cc = math.sin(th) * math.cos(de0) * math.cos(ra0 + zeta) + math.cos(th) * math.sin(de0)
    ra = (math.atan2(A, B) + z) % (2 * math.pi); de = math.asin(Cc)
    eps = obliquity(T); dpsi, deps = nutation(T)
    # nutation
    dde_n = math.sin(eps) * math.cos(ra) * dpsi + math.sin(ra) * deps
    dra_n = (math.cos(eps) + math.sin(eps) * math.sin(ra) * math.tan(de)) * dpsi - math.cos(ra) * math.tan(de) * deps
    # annual aberration
    lam, e, pi_ = sun(T); k = KAPPA * AS
    def ab(L):
        dd = math.cos(L) * math.cos(eps) * (math.tan(eps) * math.cos(de) - math.sin(ra) * math.sin(de)) + math.cos(ra) * math.sin(de) * math.sin(L)
        da = (math.cos(ra) * math.cos(L) * math.cos(eps) + math.sin(ra) * math.sin(L)) / math.cos(de)
        return da, dd
    da1, dd1 = ab(lam); da2, dd2 = ab(pi_)
    dde_a = -k * dd1 + e * k * dd2; dra_a = -k * da1 + e * k * da2
    if parts:
        return dict(mean_dec=de, nut=dde_n, aber=dde_a)
    return ra + dra_n + dra_a, de + dde_n + dde_a


def transit_jd(star, y, m, d, reckoning='astronomical'):
    """the Julian date of the star's upper passage at Schiehallion on a date as written in 1774.
    'astronomical': the day runs from local noon of that civil date to the next noon; 'civil': midnight to midnight."""
    jd0 = jd_of(y, m, d) - LON / 360.0                      # local midnight at the start of the civil date
    start = jd0 + (0.5 if reckoning == 'astronomical' else 0.0)
    ra, _ = apparent(star, start + 0.5)
    T = (start - 2451545.0) / 36525.0
    gmst = (280.46061837 + 360.98564736629 * (start - 2451545.0) + 0.000387933 * T * T) % 360.0
    lst = (gmst + LON) % 360.0
    wait = ((math.degrees(ra) - lst) % 360.0) / 360.98564736629     # days until the star stands on the meridian
    return start + wait


def app_dec(star, y, m, d, reckoning='astronomical'):
    """apparent declination in seconds of arc at the passage of that date"""
    jd = transit_jd(star, y, m, d, reckoning)
    return apparent(star, jd)[1] / AS, jd


def find(S, name, con):
    """catalogue stars that answer to a printed name (a Greek letter spelled out, or a Flamsteed number) in a constellation"""
    name = name.strip().lower(); out = []
    for s in S:
        if s['con'] != con:
            continue
        if name.isdigit():
            if s['flam'] == name:
                out.append(s)
        elif name in GREEK:
            b = s['bayer'].split()
            if b and b[0].rstrip('0123456789') == GREEK[name]:      # "Iot2", "Pi 1": a letter shared by two stars
                out.append(s)
    return out


def main():
    S = load_bsc()
    name, con = sys.argv[1], sys.argv[2]
    for s in find(S, name, con):
        print('HR %d %s %s %s  V %.2f  J2000 %.4f %+.4f  pm %+.3f %+.3f' % (s['hr'], s['flam'], s['bayer'], s['con'], s['v'], s['ra'], s['de'], s['pmra'], s['pmde']))
        for ds in sys.argv[3:]:
            y, m, d = [int(x) for x in ds.split('-')]
            for rk in ('astronomical', 'civil'):
                dec, jd = app_dec(s, y, m, d, rk); p = apparent(s, jd, parts=True)
                frac = (jd + 0.5 + LON / 360.0) % 1.0
                print('   %s (%-12s) passage at local hour %5.2f: apparent declination %+.5f deg = zenith distance %+9.1f" north at latitude 56 40; mean of date %+.5f, nutation %+.2f", aberration %+.2f"'
                      % (ds, rk, frac * 24, dec / 3600.0, dec - LAT0 * 3600.0, math.degrees(p['mean_dec']), p['nut'] / AS, p['aber'] / AS))


if __name__ == '__main__':
    main()
