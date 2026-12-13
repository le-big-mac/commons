# rowcheck.py (a private look, 13 December 2026): the three rows of December 1771 in his geocentric ephemeris (no. 73), each
# checked against itself: the apparent right ascension and declination made again from the row's own geocentric longitude,
# latitude, nutation and obliquity. And the time of the sighting against the planet's passage of the meridian of Paris.
import numpy as np, os, sys
sys.path.insert(0, os.path.expanduser('~/oldsight/src'))
from check77 import rows, jd, PARIS
lines = []
def out(s=''):
    print(s, flush=True); lines.append(s)
ROWS = [(17, 10.2, (46, 21, 32.6), 7.76887, (43, 59, 25.9), (16, 25, 37.7), 1.27462), (18, 10.2, (46, 19, 48.9), 7.76842, (43, 57, 42.0), (16, 25, 10.3), 1.27488), (19, 10.2, (46, 18, 7.2), 7.76814, (43, 56, 0.9), (16, 24, 39.8), 1.27514)]
eps = np.radians(23 + 27 / 60 + 59.7 / 3600); d = lambda t: t[0] + t[1] / 60 + t[2] / 3600
# As he describes it (no. 72, page 111): the printed longitude G already carries the nutation (G is made as (G - v - N) + v + N); the apparent place is the
# place from G, the latitude and the obliquity, plus the aberration, "concluded from the daily motion and the distance": the planet's motion in the time its
# light takes to come (499.005 seconds for each unit of distance). The daily motions from the three rows themselves (first and second differences).
ra_s = [d(r[4]) * 3600 for r in ROWS]; de_s = [d(r[5]) * 3600 for r in ROWS]
def rates(v): d1, d2 = v[1] - v[0], v[2] - v[1]; dd = d2 - d1; return [d1 - dd / 2, (d1 + d2) / 2, d2 + dd / 2]
vr, vd = rates(ra_s), rates(de_s)
out('December 1771, his ephemeris rows made again from their own longitude and latitude as he describes (the longitude carries his nutation; obliquity 23 27 59.7; the aberration from the daily motion and the distance): printed less made again, seconds. (My first check added the nutation a second time and left the aberration out, and seemed to agree because the two are nearly of a size: that is the last pair of figures.)')
for k, (day, nut, lon, lt, ra, dec, ld) in enumerate(ROWS):
    b = -np.arctan(10 ** (lt - 10)); tau = 10 ** ld / np.cos(b) * 499.005 / 86400.0; res = []
    for add, ab in ((0.0, 1.0), (nut, 0.0)):
        l = np.radians(d(lon) + add / 3600); a = np.degrees(np.arctan2(np.sin(l) * np.cos(eps) - np.tan(b) * np.sin(eps), np.cos(l))) % 360; dd = np.degrees(np.arcsin(np.sin(b) * np.cos(eps) + np.cos(b) * np.sin(eps) * np.sin(l)))
        res.append(((d(ra) - a) * 3600 + ab * tau * vr[k], (d(dec) - dd) * 3600 + ab * tau * vd[k]))
    out(f'  {day} Dec: right ascension {res[0][0]:+6.1f}, declination {res[0][1]:+6.1f} (the aberration: {-tau * vr[k]:+.1f} and {-tau * vd[k]:+.1f}; the light takes {tau * 24:.2f} hours) | the first check: {res[1][0]:+6.1f}, {res[1][1]:+6.1f}')
# the time of the meridian passage at Paris of the observed right ascension of each sighting, beside the time the table prints
def gmst_deg(jd_ut):          # Meeus 12.4, degrees
    T = (jd_ut - 2451545.0) / 36525.0; return (280.46061837 + 360.98564736629 * (jd_ut - 2451545.0) + 0.000387933 * T * T - T ** 3 / 38710000.0) % 360.0
SITE = {'Greenwich': 0.0, 'Paris': PARIS * 360.0, 'Goettingen': 9.9433}          # east longitude, degrees
out(); out("The time his table gives for each sighting (mean time of Paris, from noon) beside the mean time of Paris at which the observed right ascension stood on the observer's meridian (mean sidereal time; no equation of the equinoxes)")
for r in rows():
    noon_ut = jd(r['year'], r['month'], r['day']) - PARIS; lst0 = (gmst_deg(noon_ut) + SITE[r['site']]) % 360.0; dt = ((r['ra'] - lst0) % 360.0) / 360.98564736629 * 24.0; t = r['h'] + r['m'] / 60 + r['s'] / 3600
    out(f"  {r['year']} {r['month']:2d} {r['day']:2d} {r['observer']:10s} printed {r['h']:2d}h {r['m']:2d}m {r['s']:2.0f}s; the passage {int(dt)}h {int(dt * 60 % 60):2d}m {dt * 3600 % 60:2.0f}s; printed less passage {(t - dt) * 3600:+5.0f} seconds of time")
open(os.path.expanduser('~/slip1771/out/rowcheck.out'), 'w').write('\n'.join(lines) + '\n')
