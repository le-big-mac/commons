"""AFTER-LOOK: Busch's table of p. 8, "the fraction by which the date of the day of observation is to be corrected" (read on the scan,
held-to-scan.md), held to my reckoning of the instant at which the Sun's mean longitude, less the 20.5 seconds of its own aberration, is 280
degrees: the beginning of Bessel's year. Printed: his fraction; minus that instant in days after noon of 31 December at Greenwich; the
difference (a whole day in leap years, where his fraction serves the dates after the leap day).
usage: fractions.py"""
import os, sys
sys.path.insert(0, os.path.expanduser('~/maskelyne/src'))
import stars
def bessel_start(y):
    """days after the midnight that begins 0 January of year y (new style) at Greenwich"""
    j0 = stars.jd_of(y, 1, 1) - 1.0
    f = lambda j: (((280.46646 + 36000.76983 * ((j - 2451545.0) / 36525.0) + 0.0003032 * ((j - 2451545.0) / 36525.0) ** 2 - 20.4898 / 3600.0) - 280.0 + 180.0) % 360.0) - 180.0
    a, b = j0 - 2.0, j0 + 3.0
    for _ in range(60):
        m = (a + b) / 2
        if f(a) * f(m) <= 0: b = m
        else: a = m
    return (a + b) / 2 - j0
FR = {1725: 0.071, 1726: -0.170, 1727: -0.412, 1728: 0.346, 1729: 0.104, 1730: -0.139, 1731: -0.381, 1732: 0.377, 1733: 0.135, 1734: -0.107, 1735: -0.350, 1736: 0.408,
      1737: 0.166, 1738: -0.076, 1739: -0.319, 1740: 0.439, 1741: 0.197, 1742: -0.045, 1743: -0.287, 1744: 0.470, 1745: 0.228, 1746: -0.014, 1747: -0.256, 1748: 0.502}
worst = 0.0
for y in sorted(FR):
    m = -(bessel_start(y) - 0.5); d = FR[y] - m; leap = (y % 4 == 0); r = d - (1.0 if leap else 0.0); worst = max(worst, abs(r))
    print('  %d: his %+.3f; mine %+.3f; difference %+.3f%s' % (y, FR[y], m, d, '  (a leap year: less one day %+.3f)' % r if leap else ''))
print('the largest difference, a whole day taken off in the leap years: %.3f day, over %d years' % (worst, len(FR)))
