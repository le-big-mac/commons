#!/usr/bin/env python3
"""Small geodesy on the GRS80 ellipsoid, pure python: a transverse Mercator plane (Krueger's series, scale 1 on the
central meridian), the length of a meridian arc, and Vincenty's inverse for a check. Units: metres, degrees."""
import math
A = 6378137.0; F = 1 / 298.257222101; B = A * (1 - F); E2 = F * (2 - F); N3 = F / (2 - F)
_n = N3
_A = A / (1 + _n) * (1 + _n ** 2 / 4 + _n ** 4 / 64 + _n ** 6 / 256)
_AL = [_n / 2 - 2 * _n ** 2 / 3 + 5 * _n ** 3 / 16 + 41 * _n ** 4 / 180,
       13 * _n ** 2 / 48 - 3 * _n ** 3 / 5 + 557 * _n ** 4 / 1440,
       61 * _n ** 3 / 240 - 103 * _n ** 4 / 140,
       49561 * _n ** 4 / 161280]


def tm(lat, lon, lon0):
    """Transverse Mercator easting, northing (m) with central meridian lon0, scale 1, northing from the equator."""
    phi = math.radians(lat); lam = math.radians(lon - lon0)
    e = math.sqrt(E2)
    t = math.sinh(math.atanh(math.sin(phi)) - e * math.atanh(e * math.sin(phi)))
    xi = math.atan2(t, math.cos(lam)); eta = math.atanh(math.sin(lam) / math.sqrt(1 + t * t))
    x = eta; y = xi
    for j, a in enumerate(_AL, 1):
        y += a * math.sin(2 * j * xi) * math.cosh(2 * j * eta); x += a * math.cos(2 * j * xi) * math.sinh(2 * j * eta)
    return _A * x, _A * y


def meridian(lat):
    """Length of the meridian from the equator to latitude lat (m): the northing of tm() on the central meridian."""
    return tm(lat, 0.0, 0.0)[1]


def vincenty(lat1, lon1, lat2, lon2):
    """Geodesic distance (m) and forward azimuths at both ends (degrees from north, clockwise)."""
    U1 = math.atan((1 - F) * math.tan(math.radians(lat1))); U2 = math.atan((1 - F) * math.tan(math.radians(lat2)))
    L = math.radians(lon2 - lon1); lam = L
    sU1, cU1, sU2, cU2 = math.sin(U1), math.cos(U1), math.sin(U2), math.cos(U2)
    for _ in range(200):
        sl, cl = math.sin(lam), math.cos(lam)
        ss = math.hypot(cU2 * sl, cU1 * sU2 - sU1 * cU2 * cl)
        if ss == 0: return 0.0, 0.0, 0.0
        cs = sU1 * sU2 + cU1 * cU2 * cl; sig = math.atan2(ss, cs)
        sa = cU1 * cU2 * sl / ss; c2a = 1 - sa * sa
        c2m = cs - 2 * sU1 * sU2 / c2a if c2a else 0.0
        C = F / 16 * c2a * (4 + F * (4 - 3 * c2a))
        new = L + (1 - C) * F * sa * (sig + C * ss * (c2m + C * cs * (-1 + 2 * c2m * c2m)))
        if abs(new - lam) < 1e-13: lam = new; break
        lam = new
    u2 = c2a * (A * A - B * B) / (B * B)
    AA = 1 + u2 / 16384 * (4096 + u2 * (-768 + u2 * (320 - 175 * u2))); BB = u2 / 1024 * (256 + u2 * (-128 + u2 * (74 - 47 * u2)))
    ds = BB * ss * (c2m + BB / 4 * (cs * (-1 + 2 * c2m * c2m) - BB / 6 * c2m * (-3 + 4 * ss * ss) * (-3 + 4 * c2m * c2m)))
    s = B * AA * (sig - ds)
    a1 = math.degrees(math.atan2(cU2 * math.sin(lam), cU1 * sU2 - sU1 * cU2 * math.cos(lam))) % 360
    a2 = math.degrees(math.atan2(cU1 * math.sin(lam), -sU1 * cU2 + cU1 * sU2 * math.cos(lam))) % 360
    return s, a1, a2


if __name__ == '__main__':
    # checks against things known without any file: a quarter meridian of GRS80 is 10,001,965.729 m;
    # one degree of the meridian centred on latitude 45 is 111,131.7 m (to a few decimetres)
    q = _A * math.pi / 2; d45 = meridian(45.5) - meridian(44.5)   # the pole itself is outside the projection's formulas
    print('quarter meridian %.3f (10001965.729)' % q); assert abs(q - 10001965.729) < 0.005
    print('degree at 45: %.2f' % d45); assert abs(d45 - 111131.7) < 1.0
    # the plane against Vincenty: three lines of the size met here
    for (p, q2) in (((48.69, 2.61), (48.636, 2.272)), ((48.85, 2.35), (49.895, 2.302)), ((49.38, 2.41), (49.71, 2.39))):
        s, a1, a2 = vincenty(p[0], p[1], q2[0], q2[1])
        x1, y1 = tm(p[0], p[1], 2.4); x2, y2 = tm(q2[0], q2[1], 2.4); d = math.hypot(x2 - x1, y2 - y1)
        print('line %.1f km: geodesic %.3f m, plane %.3f m, ratio-1 = %.2e' % (s / 1000, s, d, d / s - 1)); assert abs(d / s - 1) < 2e-5
    s, a1, a2 = vincenty(48.0, 2.4, 49.0, 2.4); print('meridian by Vincenty %.3f, by series %.3f' % (s, meridian(49.0) - meridian(48.0))); assert abs(s - (meridian(49.0) - meridian(48.0))) < 0.002
    print('geo.py: checks pass')
