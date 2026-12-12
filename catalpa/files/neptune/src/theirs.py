# 12 December 2026 (this line added then): the last part, on Adams's own figures, is the first-published reckoning of 11 December, with each
# figure at the middle of its printed year; it is superseded by adams_dates_more.py (part theirs) and kept for the record.
# theirs.py (AFTERWARDS; not on the sealed sheet): the two men's own printed orbits put through my model.
# Elements as printed in Herschel's Outlines of Astronomy (1858 edition, article 769); Adams's first orbit from his memoir.
# For each orbit: where it puts the planet on 23 September 1846 and at 1847.0, against the real Neptune; and how well it
# explains a faultless watch (Adams's dates), with its own mass and with the mass that fits best.
import numpy as np, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mach import *
set_truth_real()
def prec(year):                         # general precession in longitude from the equinox of the year to J2000 (degrees, to be ADDED)
    T = (year - 2000.0) / 100.0
    return -(5028.796195 * T + 1.1054348 * T * T) / 3600.0
yr = lambda jd_: 2000.0 + (jd_ - J2000) / 365.25      # my year count from a Julian day
S = make_setting(0.0, 'adams')
ORBITS = [  # name, epoch (year), mean longitude, a, e, perihelion (degrees, equinox of the epoch), mass (Suns)
    ("Le Verrier (a 36.15)", yr(2395662.5), 318 + 47.4 / 60, 36.1539, 0.107610, 284 + 45.8 / 60, 0.00010727),          # 1 January 1847
    ("Adams, second orbit (a 37.25)", yr(2395575.5), 323 + 2 / 60, 37.2474, 0.120615, 299 + 11 / 60, 0.00015003),   # 6 October 1846
    ("Adams, first orbit (a 38.4)", yr(2395575.5), 325 + 7 / 60, 2 * 19.191, 0.16103, 315 + 57 / 60, 0.0001656),
]
GMSUN_ONLY = GMALL[0]
DISC = yr(2395562.5)                   # 23 September 1846, 0 h (Julian day 2395562.5)
gm, St = truth_states(np.array([DISC, yr(2395662.5)]))
nep = [np.degrees(hlon(St[k], 4)) % 360 for k in (0, 1)]
print(f'the real Neptune, longitude from the Sun: {nep[0]:.2f} on 23 Sept 1846 and {nep[1]:.2f} on 1 Jan 1847 (ecliptic of J2000); in the equinox of 1846.7: {nep[0] - prec(DISC):.2f} (Herschel: 326 deg 52\' = {326+52/60:.2f}, from Galle\'s observation)')
v = S.yt; c0 = float(v @ v)
EARLY_V = [92.7, 73.8, -47.6, -39.5, -45.7, -34.9, -19.3, -2.3]       # Adams's memoir, section 8 (as in adams_watch.py)
MODERN_V = [3.46, 8.45, 12.36, 19.02, 18.70, 21.38, 20.95, 22.21, 24.16, 22.07, 23.16, 22.00, 22.88, 20.69, 20.97, 18.16, 10.82, -3.98, -20.80, -42.66, -66.64]
vA = S.proj(S.w * np.array(EARLY_V + MODERN_V)); cA = float(vA @ vA)
print(f'a faultless watch on Adams\'s dates: chi-square with no planet {c0:.0f} (29 dates; errors of 7 and 1.5 seconds would add about 20)')
for name, ep, lam, a, e, vp, mass in ORBITS:
    p = prec(ep); mN = mass * GMSUN_ONLY / GMN
    gm_e, Se = truth_states(np.array([ep])); gm4, st4 = gm_e[:4], Se[0][:4]
    ps = kepler_state(gm4[0] + mN * GMN, np.array([a]), np.array([e]), np.array([np.radians(vp + p)]), np.array([np.radians(lam + p)]), jd(ep), jd(ep))[0]
    times = np.concatenate([S.times, [jd(DISC), 2395662.5]])
    w_ = run(gm4, st4, jd(ep), times, np.concatenate([[mN * GMN], ps]), 'lon', 8.0)[0]
    wo = run(gm4, st4, jd(ep), times, DUMMY, 'lon', 8.0)[0]
    pull = ((w_[:-2, 0] - wo[:-2, 0] + np.pi) % (2 * np.pi) - np.pi) * AS
    m = S.proj(S.w * pull)
    k = float(m @ v) / float(m @ m)
    place = [np.degrees(w_[-2, 1]) % 360, np.degrees(w_[-1, 1]) % 360]
    print(f'{name}: mass {mN:.2f} Neptunes; its planet on 23 Sept 1846 at {place[0] - prec(DISC):.2f} in the equinox of the date, {(place[0]-nep[0]+180)%360-180:+.2f} degrees from the real one; on 1 Jan 1847 {(place[1]-nep[1]+180)%360-180:+.2f}')
    print(f'    against the faultless watch: chi-square {float((v-m)@(v-m)):.0f} with its own mass; {c0 - float(m@v)**2/float(m@m):.0f} with the best mass for its shape ({k*mN:.2f} Neptunes); the largest leftover with its own mass {np.abs((v-m)/1).max():.1f} sigma')
    kA = float(m @ vA) / float(m @ m); rA = (vA - m) / S.w
    print(f'    against Adams\'s own 29 printed figures: chi-square {float((vA-m)@(vA-m)):.0f} with its own mass; {cA - float(m@vA)**2/float(m@m):.0f} with the best mass for its shape ({kA*mN:.2f} Neptunes); leftovers with its own mass, root mean square: early sightings {np.sqrt((rA[:8]**2).mean()):.1f}, three-year places {np.sqrt((rA[8:]**2).mean()):.1f} arcsec (his own printed leftovers: 6.2 and 1.24)')
    res = (v - m) / S.w    # arcsec, after Uranus's own corrections
    print('    leftovers with its own mass (arcsec), by date: ' + ' '.join(f'{int(y)}:{r:+.0f}' for y, r in zip(S.yrs, res)))
