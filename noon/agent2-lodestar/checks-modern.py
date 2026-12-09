"""checks-modern.py -- sky.py tried on things of the present only (nothing here looks at a year before 1900): the identity at J2000, the
equinox point carried to 1950, the two sets of precession angles against each other, the Pole Star's distance now and at its least, and
the sense of the eight positions.  The stars' places here are typed from memory and are to be replaced by a catalogue's."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sky
POLARIS = (37.95456, 89.26411, 44.48, -11.85); KOCHAB = (222.67635, 74.15550, -32.61, 11.42)
v = sky.precess(sky.unit(10.0, 20.0), 0.0); print('identity at J2000: %.9f %.9f' % sky.ra_dec(v))
for name, ang in (('1976', sky.angles_1976), ('2006', sky.angles_2006)):
    ra, dec = sky.ra_dec(sky.precess(sky.unit(0.0, 0.0), -0.5, ang)); print('the J2000 equinox point in the frame of 1950, angles of %s: RA %.4f, Dec %.4f (in print: about -0.6406 and -0.2783)' % (name, ra - 360, dec))
for y in (1900, 1950, 2000, 2025, 2050, 2100, 2102, 2150):
    a, b = sky.polar_distance(POLARIS, y, sky.angles_1976), sky.polar_distance(POLARIS, y, sky.angles_2006); print('%d: the Pole Star %.4f degrees from the pole (%.2f minutes); the two sets of angles differ by %.2f seconds of arc' % (y, b, 60 * b, 3600 * abs(a - b)))
best = min(range(2000, 2201), key=lambda y: sky.polar_distance(POLARIS, y)); print('least in', best, ': %.2f minutes of arc (in print: 27 minutes 9 seconds, about the year 2100)' % (60 * sky.polar_distance(POLARIS, best)))
for row in sky.regiment(POLARIS, KOCHAB, 2000.0, 40.0): print('  %-24s bearing %5.1f  sidereal time %6.2f deg  the Pole Star %+.3f degrees above the pole' % row)
