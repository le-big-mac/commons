#!/usr/bin/env python3
"""AFTER-LOOK: the pole star's distance from the pole in September 1669 and October 1670, from a catalogue, to set
beside his 2 degrees 28 minutes. Catalogue and reckoning: the Bright Star Catalogue (5th ed.) with my program of the
Maskelyne study (~/maskelyne/src/stars.py: proper motion from 2000, precession by the IAU 1976 angles, the largest
terms of nutation, annual aberration). Then the star's greatest digression in azimuth at his latitude of 49 d 5',
by his figure and by the catalogue's: sin(digression) = sin(polar distance) / cos(latitude)."""
import os, sys, math
sys.path.insert(0, os.path.expanduser('~/maskelyne/src'))
import stars
S = stars.load_bsc(); P = stars.find(S, 'alpha', 'UMi'); assert len(P) == 1, len(P); P = P[0]
print('the star: HR %d, J2000 place %.5f deg, %+.5f deg; proper motion %+.3f, %+.3f seconds a year' % (P['hr'], P['ra'], P['de'], P['pmra'], P['pmde']))
def dig(pd_min, lat): return math.degrees(math.asin(math.sin(math.radians(pd_min / 60)) / math.cos(math.radians(lat)))) * 60
his = 2 * 60 + 28.0
for (y, m, d, lat, what) in ((1669, 9, 15, 49 + 5 / 60, 'Mareuil, September 1669'), (1670, 10, 15, 49 + 43 / 60, 'Sourdon, October 1670'), (1900, 1, 1, 49.0, 'a check: 1900'), (2000, 1, 1.5, 49.0, 'a check: 2000')):
    jd = stars.jd_of(y, m, d); ra, de = stars.apparent(P, jd); parts = stars.apparent(P, jd, parts=True)
    pd = (90 - math.degrees(de)) * 60; pdm = (90 - math.degrees(parts['mean_dec'])) * 60
    line = '%-26s polar distance: mean of date %.2f\', apparent %.2f\'' % (what, pdm, pd)
    if y < 1700:
        line += '; his 2d28\' less it %+.2f\'; digression at latitude %.3f: by his figure %.2f\', by the catalogue %.2f\': %+.2f\'' % (his - pd, lat, dig(his, lat), dig(pd, lat), dig(his, lat) - dig(pd, lat))
    print(line)
print('his own digression: 3 d 46\' = 226\' (from 2 d 28\' at 49 d 5\': %.2f\')' % dig(his, 49 + 5 / 60))
