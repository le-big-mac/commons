#!/usr/bin/env python3
"""The value of Bradley's micrometer screw, by the modern places of the two stars he calibrated it on.
Busch (1838, p. 4, READ IN THE SCAN; his machine text has 108 for 103 and 84 for 34): on "the 14th of Sept. 1747" the difference of the apparent
zenith distances of beta and gamma Draconis was 103 rev. 26.8 div. of the screw (34 divisions to a revolution), and "according to the mural
quadrant" 58' 9''.5: one revolution 33''.6213. Busch gives dates in the new style (his "30th of Aug. 1727" is Bradley's 19 August).
usage: screw.py > out/screw.out      (uses no figure of the reduction's tables)"""
import os, sys, math
sys.path.insert(0, os.path.expanduser('~/maskelyne/src'))
import stars
stars.LON = 0.03; LAT = 51.0 + 34.5 / 60.0; AS = stars.AS
S = stars.load_bsc(); g = stars.find(S, 'gamma', 'Dra')[0]; b = stars.find(S, 'beta', 'Dra')[0]
revs = 103 + 26.8 / 34.0; quad = 58 * 60 + 9.5
print('the screw: 103 rev. 26.8 div. = %.4f revolutions; the quadrant 58\' 9.5" = %.1f"; one revolution %.4f"' % (revs, quad, quad / revs))
for (y, m, d, note) in ((1747, 9, 14, '14 September 1747 new style, as Busch gives it'), (1747, 9, 14 + 11, 'the same date if it were old style'), (1727, 9, 14, 'twenty years earlier, for the change')):
    jg = stars.transit_jd(g, y, m, d, 'civil'); jb = stars.transit_jd(b, y, m, d, 'civil')
    dg = stars.apparent(g, jg)[1] / AS; db = stars.apparent(b, jb)[1] / AS
    zg = dg / 3600.0 - LAT; zb = db / 3600.0 - LAT                      # degrees north of the zenith (negative: south)
    rg = 58.2 * math.tan(math.radians(abs(zg))); rb = 58.2 * math.tan(math.radians(abs(zb)))
    true = db - dg; app = true - (rb + rg if zg * zb < 0 else abs(rb - rg))
    pg = stars.apparent(g, jg, parts=True); pb = stars.apparent(b, jb, parts=True)
    print('%s: beta %.2f deg north of the zenith, gamma %.2f; difference of declination %.2f" (mean places %.2f", aberration %+.2f", nutation %+.2f"); with refraction (%.2f" and %.2f") the difference of apparent zenith distances %.2f" = 58\' %.1f"'
          % (note, zb, zg, true, (pb['mean_dec'] - pg['mean_dec']) / AS, (pb['aber'] - pg['aber']) / AS, (pb['nut'] - pg['nut']) / AS, rb, rg, app, app - 58 * 60))
    print('   so one revolution of the screw was %.4f" (he took 33.6213"; ratio %.5f; 34" would be %.5f of it)' % (app / revs, (app / revs) / 33.6213, 34.0 / (app / revs)))
