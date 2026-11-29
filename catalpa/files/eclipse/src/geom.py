# The eclipse of 12 August 2026 as seen from a place on the ground: where the Sun and Moon stand, how much of the
# Sun is covered, and when. Geometry only; no reading of any sky meter is touched here.
#
# Inputs: barycentric positions and velocities of the Sun, Earth and Moon in the ICRF (equatorial), au and au/day,
# one sample a minute in TDB (JPL Horizons, DE441: eph/hz_10.txt, hz_399.txt, hz_301.txt), or the same three bodies
# from another source in the same layout (see load()).
#
# Method. An observer at geodetic latitude, longitude, height (WGS84) is placed in the ICRF with precession
# (IAU 1976 angles), the largest terms of the IAU 1980 nutation and apparent sidereal time (UT1 taken equal to UTC;
# TT = UTC + 69.184 s). Light reaching the observer at t left the Moon at t - tauM and the Sun at t - tauS; the
# directions to those two retarded points give the separation of the centres; the radii are 695700 km (Sun) and
# 0.2725076 equatorial Earth radii (Moon). Aberration and refraction shift both bodies alike and are left out of
# the separation; the Sun's altitude is given unrefracted.
import numpy as np, re
AU = 149597870.7; CL = 299792.458 * 86400 / AU; RE = 6378.137; F = 1 / 298.257223563
RSUN = 695700.0 / AU; RMOON = 0.2725076 * RE / AU
TT_UTC = 69.184 / 86400.0
num = r'([-+]?\d\.\d+E[-+]\d+)'
def rows(p):
    b = open(p).read().split('$$SOE')[1].split('$$EOE')[0]; out = []
    for m in re.finditer(r'(\d+\.\d+) = A\.D\..*?\n\s*X\s*=\s*' + num + r'\s*Y\s*=\s*' + num + r'\s*Z\s*=\s*' + num + r'\s*\n\s*VX=\s*' + num + r'\s*VY=\s*' + num + r'\s*VZ=\s*' + num, b):
        out.append([float(x) for x in m.groups()])
    return np.array(out)
def load(d='/home/agent1/eclipse/eph/', tag='hz'):
    S, E, M = (rows(f'{d}{tag}_{i}.txt') for i in (10, 399, 301))
    assert np.array_equal(S[:, 0], E[:, 0]) and np.array_equal(S[:, 0], M[:, 0])
    return S[:, 0], S[:, 1:], E[:, 1:], M[:, 1:]
class Eph:
    def __init__(self, jd, S, E, M):
        self.jd, self.S, self.E, self.M = jd, S, E, M; self.h = jd[1] - jd[0]
        assert np.allclose(np.diff(jd), self.h, rtol=0, atol=1e-9)
    def at(self, X, t):
        """cubic Hermite between samples; t: array of JD (TDB). returns positions (n,3)"""
        t = np.atleast_1d(t); x = (t - self.jd[0]) / self.h; i = np.clip(np.floor(x).astype(int), 0, len(self.jd) - 2); f = (x - i)[:, None]; h = self.h
        p0, v0, p1, v1 = X[i, :3], X[i, 3:], X[i + 1, :3], X[i + 1, 3:]
        return (2 * f**3 - 3 * f**2 + 1) * p0 + (f**3 - 2 * f**2 + f) * h * v0 + (-2 * f**3 + 3 * f**2) * p1 + (f**3 - f**2) * h * v1
def R1(a): c, s = np.cos(a), np.sin(a); return np.array([[1, 0, 0], [0, c, s], [0, -s, c]])
def R2(a): c, s = np.cos(a), np.sin(a); return np.array([[c, 0, -s], [0, 1, 0], [s, 0, c]])
def R3(a): c, s = np.cos(a), np.sin(a); return np.array([[c, s, 0], [-s, c, 0], [0, 0, 1]])
AS = np.radians(1 / 3600.0)
def earth_matrix(jd_utc):
    """matrix taking Earth-fixed coordinates to the ICRF at one instant (UTC as UT1)"""
    T = (jd_utc + TT_UTC - 2451545.0) / 36525.0
    zeta = (2306.2181 * T + 0.30188 * T**2 + 0.017998 * T**3) * AS; z = (2306.2181 * T + 1.09468 * T**2 + 0.018203 * T**3) * AS; th = (2004.3109 * T - 0.42665 * T**2 - 0.041833 * T**3) * AS
    P = R3(-z) @ R2(th) @ R3(-zeta)                                     # mean J2000 -> mean of date
    eps = (84381.448 - 46.8150 * T - 0.00059 * T**2 + 0.001813 * T**3) * AS
    d = np.radians
    l = d(134.96298139 + 477198.8673981 * T); lp = d(357.52772333 + 35999.0503400 * T); Fa = d(93.27191028 + 483202.0175381 * T); D = d(297.85036306 + 445267.1114800 * T); Om = d(125.04452222 - 1934.1362608 * T)
    terms = [  # l, l', F, D, Om, dpsi (0.0001"), dpsi_t, deps, deps_t : the largest terms of the IAU 1980 series
        (0, 0, 0, 0, 1, -171996, -174.2, 92025, 8.9), (0, 0, 2, -2, 2, -13187, -1.6, 5736, -3.1), (0, 0, 2, 0, 2, -2274, -0.2, 977, -0.5),
        (0, 0, 0, 0, 2, 2062, 0.2, -895, 0.5), (0, 1, 0, 0, 0, 1426, -3.4, 54, -0.1), (1, 0, 0, 0, 0, 712, 0.1, -7, 0.0),
        (0, 1, 2, -2, 2, -517, 1.2, 224, -0.6), (0, 0, 2, 0, 1, -386, -0.4, 200, 0.0), (1, 0, 2, 0, 2, -301, 0.0, 129, -0.1),
        (0, -1, 2, -2, 2, 217, -0.5, -95, 0.3), (1, 0, 0, -2, 0, -158, 0.0, -1, 0.0), (0, 0, 2, -2, 1, 129, 0.1, -70, 0.0),
        (-1, 0, 2, 0, 2, 123, 0.0, -53, 0.0), (1, 0, 0, 0, 1, 63, 0.1, -33, 0.0), (0, 0, 0, 2, 0, 63, 0.0, -2, 0.0),
        (-1, 0, 2, 2, 2, -59, 0.0, 26, 0.0), (-1, 0, 0, 0, 1, -58, -0.1, 32, 0.0), (1, 0, 2, 0, 1, -51, 0.0, 27, 0.0)]
    dpsi = deps = 0.0
    for a, b, c, e, g, ps, pst, ep, ept in terms:
        arg = a * l + b * lp + c * Fa + e * D + g * Om; dpsi += (ps + pst * T) * np.sin(arg); deps += (ep + ept * T) * np.cos(arg)
    dpsi *= 1e-4 * AS; deps *= 1e-4 * AS
    N = R1(-(eps + deps)) @ R3(-dpsi) @ R1(eps)                          # mean of date -> true of date
    Tu = (jd_utc - 2451545.0) / 36525.0
    gmst = np.radians((280.46061837 + 360.98564736629 * (jd_utc - 2451545.0) + 0.000387933 * Tu**2 - Tu**3 / 38710000.0) % 360.0)
    gast = gmst + dpsi * np.cos(eps)
    return (R3(gast) @ N @ P).T                                          # Earth-fixed -> ICRF
def itrf(lat, lon, h):
    """Earth-fixed position (au) and the local up, east and north unit vectors"""
    la, lo = np.radians(lat), np.radians(lon); e2 = F * (2 - F); Nn = RE / np.sqrt(1 - e2 * np.sin(la)**2)
    r = np.array([(Nn + h / 1000.0) * np.cos(la) * np.cos(lo), (Nn + h / 1000.0) * np.cos(la) * np.sin(lo), (Nn * (1 - e2) + h / 1000.0) * np.sin(la)]) / AU
    up = np.array([np.cos(la) * np.cos(lo), np.cos(la) * np.sin(lo), np.sin(la)]); east = np.array([-np.sin(lo), np.cos(lo), 0.0]); north = np.cross(up, east)
    return r, up, east, north
def limb_fraction(sep, rs, rm, u=0.6, n=400):
    """fraction of the Sun's light left uncovered (linear limb darkening, coefficient u), and the fraction of its area covered.
    sep, rs, rm in the same units (scalars). Rings of the solar disc, each cut by the Moon's disc."""
    rho = (np.arange(n) + 0.5) / n * rs; w = rho * (1 - u * (1 - np.sqrt(1 - (rho / rs)**2)))
    if sep >= rs + rm: return 1.0, 0.0
    # half-angle of each ring covered by the Moon: points at radius rho, angle phi from the line of centres, are covered when
    # rho^2 + sep^2 - 2 rho sep cos(phi) < rm^2
    if sep < 1e-12: cov = np.where(rho < rm, np.pi, 0.0)
    else:
        c = (rho**2 + sep**2 - rm**2) / (2 * rho * sep); cov = np.where(c >= 1, 0.0, np.where(c <= -1, np.pi, np.arccos(np.clip(c, -1, 1))))
    light = 1 - (w * cov).sum() / (w * np.pi).sum(); area = (rho * cov).sum() / (rho * np.pi).sum()
    return max(light, 0.0), area
def circumstances(eph, lat, lon, h, jd_utc):
    """for an array of instants (JD, UTC): separation of the centres, the two apparent radii (radians), the Sun's
    unrefracted altitude and azimuth (degrees; azimuth from north through east)"""
    jd_utc = np.atleast_1d(jd_utc); t = jd_utc + TT_UTC                    # TDB taken equal to TT (they differ by under 2 ms)
    r, up, east, north = itrf(lat, lon, h)
    out = np.zeros((len(t), 5))
    Epos = eph.at(eph.E, t)
    for k in range(len(t)):
        Q = earth_matrix(jd_utc[k]); o = Epos[k] + Q @ r
        tm = 0.0
        for _ in range(3): m = eph.at(eph.M, t[k] - tm)[0]; tm = np.linalg.norm(m - o) / CL
        ts = 0.0
        for _ in range(3): s = eph.at(eph.S, t[k] - ts)[0]; ts = np.linalg.norm(s - o) / CL
        dm, ds = m - o, s - o; Dm, Ds = np.linalg.norm(dm), np.linalg.norm(ds)
        sep = np.arctan2(np.linalg.norm(np.cross(dm, ds)), dm @ ds)
        us = ds / Ds; U, Ee, Nn = Q @ up, Q @ east, Q @ north
        alt = np.degrees(np.arcsin(us @ U)); az = np.degrees(np.arctan2(us @ Ee, us @ Nn)) % 360
        out[k] = sep, np.arcsin(RSUN / Ds), np.arcsin(RMOON / Dm), alt, az
    return out
def jd_of(y, mo, d, hh=0, mi=0, ss=0.0):
    a = (14 - mo) // 12; yy = y + 4800 - a; mm = mo + 12 * a - 3
    return d + (153 * mm + 2) // 5 + 365 * yy + yy // 4 - yy // 100 + yy // 400 - 32045 - 0.5 + (hh + mi / 60.0 + ss / 3600.0) / 24.0
JD0 = jd_of(2026, 8, 12)
def hms(jd):
    s = round(((jd - JD0) % 1) * 86400); return f'{s // 3600:02d}:{s % 3600 // 60:02d}:{s % 60:02d}'
def local(eph, lat, lon, h=0.0, t0=(16, 30), t1=(20, 15), step=1.0):
    """local circumstances from a one-second table. returns a dict; times as JD (UTC)"""
    jd = JD0 + (t0[0] * 3600 + t0[1] * 60 + np.arange(0, (t1[0] - t0[0]) * 3600 + (t1[1] - t0[1]) * 60 + 1, step)) / 86400.0
    c = circumstances(eph, lat, lon, h, jd); sep, rs, rm, alt, az = c.T
    k = int(np.argmin(sep)); res = {'jd': jd, 'sep': sep, 'rs': rs, 'rm': rm, 'alt': alt, 'az': az, 'kmax': k, 't_max': jd[k], 'alt_max': alt[k], 'az_max': az[k]}
    res['magnitude'] = (rs[k] + rm[k] - sep[k]) / (2 * rs[k])
    light, area = limb_fraction(sep[k], rs[k], rm[k]); res['light_min'] = light; res['area_max'] = area
    tot = sep < (rm - rs); res['total'] = bool(tot.any()); res['duration'] = float(tot.sum() * step)
    res['c2'] = jd[np.argmax(tot)] if tot.any() else None; res['c3'] = jd[len(tot) - 1 - np.argmax(tot[::-1])] if tot.any() else None
    part = sep < (rm + rs); res['c1'] = jd[np.argmax(part)] if part.any() else None; res['c4'] = jd[len(part) - 1 - np.argmax(part[::-1])] if part.any() else None
    res['edge'] = float(np.degrees(sep[k] - (rm[k] - rs[k])) * 3600)      # arcseconds outside totality (negative: inside)
    return res
if __name__ == '__main__':
    eph = Eph(*load())
    for name, lat, lon, h in (('A Coruna', 43.37, -8.40, 0), ('Oviedo', 43.36, -5.85, 230), ('Burgos', 42.34, -3.70, 860), ('Zaragoza', 41.65, -0.88, 210), ('Valencia', 39.47, -0.38, 15), ('Palma', 39.57, 2.65, 20), ('Madrid', 40.42, -3.70, 660), ('Barcelona', 41.39, 2.17, 10)):
        r = local(eph, lat, lon, h)
        print(f"{name:10s} max {hms(r['t_max'])} UTC  Sun {r['alt_max']:5.2f} up, azimuth {r['az_max']:5.1f}  magnitude {r['magnitude']:.4f}  area covered {100 * r['area_max']:.2f}%  light left {100 * r['light_min']:.3f}%  "
              + (f"total {hms(r['c2'])} to {hms(r['c3'])} ({r['duration']:.0f} s)" if r['total'] else f"not total, short by {r['edge']:.0f} arcsec") + f"  partial {hms(r['c1'])} to {hms(r['c4'])}")
