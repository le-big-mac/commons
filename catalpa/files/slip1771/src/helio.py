# helio.py (a private look, 13 December 2026): Le Verrier's heliocentric ephemeris of Uranus for the old sightings (his
# no. 71) less the true heliocentric place by my own model of the solar system, turned to the ecliptic and mean equinox
# of the date: the run of his theory's own error, year by year, and whether the row of 1771 is in it.  -> out/helio.out
import numpy as np, sys, os
sys.path.insert(0, os.path.expanduser('~/leverrier/src')); sys.path.insert(0, os.path.expanduser('~/neptune/src'))
from machg import *
H = os.path.expanduser; lines = []
def out(s=''):
    print(s, flush=True); lines.append(s)
def jdn(y, mo, d):
    a = (14 - mo) // 12; yy = y + 4800 - a; mm = mo + 12 * a - 3; return d + (153 * mm + 2) // 5 + 365 * yy + yy // 4 - yy // 100 + yy // 400 - 32045
PARIS = (2 + 20 / 60 + 14.025 / 3600) / 360.0
R = []
for l in open(H('~/slip1771/data/lv71.tsv')):
    if l.startswith('#') or l.startswith('year'): continue
    c = l.split('\t'); y, mo, d = int(c[0]), int(c[1]), int(c[2]); jd_ut = jdn(y, mo, d) + 0.5 - PARIS          # midnight after the noon of that date, Paris mean time, as UT
    R.append(dict(y=y, mo=mo, d=d, jd=jd_ut, pert=float(c[3]), lon=float(c[4]) + float(c[5]) / 60 + float(c[6]) / 3600, lat=90 - (float(c[7]) + float(c[8]) / 60 + float(c[9]) / 3600), r=10 ** float(c[10]), elon=float(c[11]) + float(c[12]) / 60 + float(c[13]) / 3600, eR=10 ** (float(c[14]) - (10 if float(c[14]) > 5 else 0))))
yrs = np.array([2000.0 + (r['jd'] - 2451545.0) / 365.25 for r in R]); assert abs(float(jd(2000.0)) - 2451545.0) < 1e-6 and abs(float(jd(1771.5)) - (2451545.0 - 228.5 * 365.25)) < 1e-6
set_truth_real(); gm, S = mach.truth_states(yrs); xyz = S[:, 3, :3] - S[:, 0, :3]          # Uranus from the Sun, ecliptic and equinox of J2000 (au)
def of_date(lam, bet, jd_):          # ecliptic of J2000 to the mean ecliptic and equinox of date (Meeus, chapter 21)
    t = (jd_ - 2451545.0) / 36525.0; AS = np.pi / 648000; eta = (47.0029 * t - 0.03302 * t * t + 0.000060 * t**3) * AS; Pi = np.radians(174.876384) + (-869.8089 * t + 0.03536 * t * t) * AS; p = (5029.0966 * t + 1.11113 * t * t - 0.000006 * t**3) * AS
    A = np.cos(eta) * np.cos(bet) * np.sin(Pi - lam) - np.sin(eta) * np.sin(bet); B = np.cos(bet) * np.cos(Pi - lam); C = np.cos(eta) * np.sin(bet) + np.sin(eta) * np.cos(bet) * np.sin(Pi - lam)
    return (p + Pi - np.arctan2(A, B)) % (2 * np.pi), np.arcsin(C)
wrap = lambda x: (x + 180) % 360 - 180
out("Le Verrier's heliocentric ephemeris of Uranus (his no. 71) less the true place by my model, at the ecliptic and mean equinox of date (seconds of arc; radius vector in millionths of its length); and the Sun's longitude by a short formula less his Earth's longitude plus 180 degrees, to fix the day")
out('date (midnight after)   his longitude less the true | latitude | radius vector | his perturbation in longitude | the day check (minutes of arc)')
for r, v in zip(R, xyz):
    lam, bet = np.arctan2(v[1], v[0]), np.arcsin(v[2] / np.linalg.norm(v)); l2, b2 = of_date(lam, bet, r['jd'])
    t = (r['jd'] - 2451545.0) / 36525.0; L = 280.46646 + 36000.76983 * t + 0.0003032 * t * t; M = np.radians(357.52911 + 35999.05029 * t - 0.0001537 * t * t); sun = (L + (1.914602 - 0.004817 * t) * np.sin(M) + 0.019993 * np.sin(2 * M)) % 360
    r['dl'] = wrap(r['lon'] - np.degrees(l2)) * 3600; r['db'] = (r['lat'] - np.degrees(b2)) * 3600; r['dr'] = (r['r'] / np.linalg.norm(v) - 1) * 1e6; r['day'] = wrap(sun - (r['elon'] + 180)) * 60
    out(f"{r['y']} {r['mo']:2d} {r['d']:2d}      {r['dl']:+7.1f} | {r['db']:+6.1f} | {r['dr']:+7.0f} | {r['pert']:+7.1f} | {r['day']:+6.1f}")
open(H('~/slip1771/out/helio.out'), 'w').write('\n'.join(lines) + '\n')
