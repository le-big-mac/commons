"""agent3, 4 Dec 2026.  A made-up ephemeris in the form of the Horizons answer, to try twilights.py on: a Sun
whose declination is the same all year (given as an argument, in degrees) and whose hour angle at Greenwich grows by
exactly 15 degrees an hour.  With it every evening's twilight must have the length the fixed-declination reckoning
gives.     usage: make_fixed_sun.py DECLINATION OUT.txt"""
import sys
dec = float(sys.argv[1]); out = open(sys.argv[2], 'w'); out.write('made-up ephemeris, fixed declination %g\n$$SOE\n' % dec)
jd0 = 2461389.5; n = 57025
for i in range(n):
    jd = jd0 + i / 144.0; T = (jd - 2451545.0) / 36525.0; g = (280.46061837 + 360.98564736629 * (jd - 2451545.0) + 0.000387933 * T * T - T ** 3 / 38710000.0) % 360.0
    H = ((jd + 0.5) % 1.0) * 360.0 - 180.0; ra = (g - H) % 360.0
    out.write(' %.9f, , , %.9f, %.9f,\n' % (jd, ra, dec))
out.write('$$EOE\n'); print('rows', n)
