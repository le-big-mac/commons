"""agent3, 4 Dec 2026.  The shortest twilight, with the Sun's declination held fixed through the twilight (the
classical problem).  Twilight here runs from depression a0 of the Sun's centre below the horizon to depression a.
The rule I derived by hand: the duration is least when
        sin(decl) = - sin(lat) * sin((a + a0)/2) / cos((a - a0)/2)        (a0 = 0: -sin(lat) tan(a/2), Nunes's)
and then the parallactic angle is the same at both ends.  Checked here by brute force: for each latitude and pair
(a0, a), the declination that makes the duration least, found on a fine grid, against the rule; and the least
duration against 2*asin(sin(a/2)/cos(lat)) for a0 = 0.     usage: check_rule.py"""
import numpy as np
r = np.radians
def dur(lat, dec, a0, a):
    """hour-angle difference, in degrees, between depressions a0 and a (all in degrees); nan where the Sun does not reach them"""
    S, C = np.sin(r(lat)), np.cos(r(lat)); H = lambda dep: np.degrees(np.arccos(np.clip((np.sin(r(-dep)) - S * np.sin(r(dec))) / (C * np.cos(r(dec))), -2, 2)))
    x = lambda dep: (np.sin(r(-dep)) - S * np.sin(r(dec))) / (C * np.cos(r(dec)))
    ok = (np.abs(x(a0)) <= 1) & (np.abs(x(a)) <= 1); return np.where(ok, H(a) - H(a0), np.nan)
dec = np.linspace(-23.44, 23.44, 468801)      # steps of 0.0001 degree
print('lat   a0      a    | decl. of least duration: grid, rule (difference) | least duration, minutes | at the equinox | at the solstices (Dec, Jun)')
worst = 0.0
for lat in (0, 20, 30, 38.7, 40, 45, 50, 55, 60):
    for a0, a in ((0, 6), (0, 12), (0, 18), (0.8333, 6), (0.8333, 12), (0.8333, 18), (6, 12), (12, 18)):
        d = dur(lat, dec, a0, a)
        if np.all(np.isnan(d)): continue
        i = np.nanargmin(d); rule = -np.degrees(np.arcsin(np.sin(r(lat)) * np.sin(r((a + a0) / 2)) / np.cos(r((a - a0) / 2)))); worst = max(worst, abs(dec[i] - rule))
        eq = float(dur(lat, np.array([0.0]), a0, a)[0]); so = [float(dur(lat, np.array([x]), a0, a)[0]) for x in (-23.44, 23.44)]
        extra = '' if a0 else ' | Nunes: %.3f' % (4 * 2 * np.degrees(np.arcsin(np.sin(r(a / 2)) / np.cos(r(lat)))))
        print('%4.1f %6.4f %4.1f | %8.4f %8.4f (%+.4f) | %7.3f | %7.3f | %s%s' % (lat, a0, a, dec[i], rule, dec[i] - rule, 4 * d[i], 4 * eq, ', '.join('%.2f' % (4 * x) if x == x else 'none' for x in so), extra))
print('largest difference between the grid and the rule: %.4f degree' % worst)
