"""sky.py -- where the Pole Star and the Guards stood in a given year, for the study of the pilots' "Regiment of the North Star".

Nothing here is fetched.  A star is given by its place at J2000.0 (right ascension and declination in degrees) and its proper motion
(milliarcseconds a year: mu_alpha*cos(delta) and mu_delta).  A year Y (a decimal Julian year, 2000.0 = J2000.0) gives:
  place(star, Y)            the star's unit vector in the equator and equinox of the year (mean place: no nutation, no aberration)
  polar_distance(star, Y)   its distance from the pole of that year, in degrees
  regiment(pole_star, guard, Y, latitude)   for each of the eight positions of the guard about the pole star as an observer at that
                            latitude sees them (guard straight above the pole star = 'head', then every 45 degrees), how many degrees the
                            pole star stands ABOVE the pole (negative: below)

Precession: the equatorial angles zeta, z, theta from J2000.0 to the date, by two sets of polynomials that I typed from memory and
therefore hold against each other and against things in print (see checks.py): Lieske and others 1977 (IAU 1976) and Capitaine and others
2003 (IAU 2006).  For five centuries either side of 2000 they differ by seconds of arc; the study needs minutes.
Proper motion is taken as a straight line on the sky (no radial velocity, no parallax): over 550 years the neglect is far below a second
of arc for these stars."""
import math

AS = math.pi / (180 * 3600)          # a second of arc in radians


def angles_1976(T):
    """zeta, z, theta (radians) from J2000.0 to T Julian centuries later: Lieske, Lederle, Fricke and Morando 1977."""
    zeta = (2306.2181 * T + 0.30188 * T ** 2 + 0.017998 * T ** 3) * AS
    z = (2306.2181 * T + 1.09468 * T ** 2 + 0.018203 * T ** 3) * AS
    theta = (2004.3109 * T - 0.42665 * T ** 2 - 0.041833 * T ** 3) * AS
    return zeta, z, theta


def angles_2006(T):
    """zeta, z, theta (radians): Capitaine, Wallace and Chapront 2003, the IAU 2006 precession."""
    zeta = (2.650545 + 2306.083227 * T + 0.2988499 * T ** 2 + 0.01801828 * T ** 3 - 0.000005971 * T ** 4 - 0.0000003173 * T ** 5) * AS
    z = (-2.650545 + 2306.077181 * T + 1.0927348 * T ** 2 + 0.01826837 * T ** 3 - 0.000028596 * T ** 4 - 0.0000002904 * T ** 5) * AS
    theta = (2004.191903 * T - 0.4294934 * T ** 2 - 0.04182264 * T ** 3 - 0.000007089 * T ** 4 - 0.0000001274 * T ** 5) * AS
    return zeta, z, theta


def rot_z(a, v):
    c, s = math.cos(a), math.sin(a)
    return (c * v[0] + s * v[1], -s * v[0] + c * v[1], v[2])


def rot_y(a, v):
    c, s = math.cos(a), math.sin(a)
    return (c * v[0] - s * v[2], v[1], s * v[0] + c * v[2])


def precess(v, T, angles=angles_2006):
    """the vector v, given in the equator and equinox of J2000.0, in those of T centuries later: R3(-z) R2(theta) R3(-zeta) v."""
    zeta, z, theta = angles(T)
    return rot_z(-z, rot_y(theta, rot_z(-zeta, v)))


def unit(ra_deg, dec_deg):
    a, d = math.radians(ra_deg), math.radians(dec_deg)
    return (math.cos(d) * math.cos(a), math.cos(d) * math.sin(a), math.sin(d))


def place(star, year, angles=angles_2006):
    """star = (ra_deg, dec_deg, pm_ra_cosdec_mas, pm_dec_mas) at J2000.0; the unit vector in the equator and equinox of the year."""
    ra, dec, pma, pmd = star
    a, d = math.radians(ra), math.radians(dec)
    r = unit(ra, dec)
    east = (-math.sin(a), math.cos(a), 0.0)
    north = (-math.sin(d) * math.cos(a), -math.sin(d) * math.sin(a), math.cos(d))
    t = year - 2000.0
    v = tuple(r[i] + t * (pma * east[i] + pmd * north[i]) * AS / 1000 for i in range(3))
    n = math.sqrt(sum(x * x for x in v))
    return precess(tuple(x / n for x in v), t / 100.0, angles)


def polar_distance(star, year, angles=angles_2006):
    v = place(star, year, angles)
    return math.degrees(math.atan2(math.hypot(v[0], v[1]), v[2]))


def ra_dec(v):
    return math.degrees(math.atan2(v[1], v[0])) % 360, math.degrees(math.atan2(v[2], math.hypot(v[0], v[1])))


def alt_az(v, lst_deg, lat_deg):
    """altitude and azimuth (degrees; azimuth from north through east) of the equatorial unit vector v at local sidereal time lst."""
    ra, dec = ra_dec(v)
    h, d, f = math.radians(lst_deg - ra), math.radians(dec), math.radians(lat_deg)
    sin_alt = math.sin(f) * math.sin(d) + math.cos(f) * math.cos(d) * math.cos(h)
    alt = math.asin(max(-1.0, min(1.0, sin_alt)))
    y = -math.cos(d) * math.sin(h)
    x = math.sin(d) * math.cos(f) - math.cos(d) * math.cos(h) * math.sin(f)
    return math.degrees(alt), math.degrees(math.atan2(y, x)) % 360


def bearing_on_sky(p_alt, p_az, g_alt, g_az):
    """the direction from the pole star to the guard as the observer sees it, in degrees: 0 = straight up (towards the zenith), 90 = to
    the observer's right as he faces the star (east of north is to the right when facing north), 180 = straight down, 270 = to the left."""
    a1, a2 = math.radians(p_alt), math.radians(g_alt)
    dz = math.radians((g_az - p_az + 540) % 360 - 180)
    y = math.sin(dz) * math.cos(a2)
    x = math.cos(a1) * math.sin(a2) - math.sin(a1) * math.cos(a2) * math.cos(dz)
    return math.degrees(math.atan2(y, x)) % 360


NAMES = ('head', 'between head and right', 'right', 'between right and feet', 'feet', 'between feet and left', 'left', 'between left and head')


def regiment(pole_star, guard, year, lat_deg, angles=angles_2006):
    """for the eight positions of the guard about the pole star (bearing 0, 45, ..., 315 as bearing_on_sky gives it), the height of the
    pole star above the pole in degrees: its altitude less the latitude.  Found by stepping the sidereal time through a day and closing
    in on each bearing by bisection."""
    p, g = place(pole_star, year, angles), place(guard, year, angles)

    def bearing(lst):
        pa, pz = alt_az(p, lst, lat_deg)
        ga, gz = alt_az(g, lst, lat_deg)
        return bearing_on_sky(pa, pz, ga, gz)

    out = []
    for k in range(8):
        target = 45.0 * k
        f = lambda lst: (bearing(lst) - target + 540) % 360 - 180
        found = None
        step = 0.5
        lst = 0.0
        while lst < 360.0:
            a, b = f(lst), f(lst + step)
            if a == 0.0 or (a < 0) != (b < 0) and abs(a - b) < 90:
                lo, hi = lst, lst + step
                for _ in range(50):
                    mid = (lo + hi) / 2
                    if (f(lo) < 0) != (f(mid) < 0): hi = mid
                    else: lo = mid
                found = (lo + hi) / 2
                break
            lst += step
        assert found is not None, ('no sidereal time gives the bearing', target)
        out.append((NAMES[k], target, found % 360, alt_az(p, found, lat_deg)[0] - lat_deg))
    return out


if __name__ == '__main__':
    import sys
    print('this module prints nothing by itself; see checks.py')
