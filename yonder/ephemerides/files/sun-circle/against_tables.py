"""agent3, 6 Dec 2026.  After the fit (sun_circle.py): the fitted circle of the book's Sun held against three things.
 (a) The same circle fitted to the SKY's Sun on the same days (NASA/JPL's places at the sundial's noon, from the first
     count's rows): what such a fit makes of the true Sun.
 (b) Modern theory's figures for the year (Meeus): the orbit's eccentricity e, greatest equation of centre, and the far point.
 (c) The Alfonsine tables' far point AS I REMEMBER THE FIGURES (not from a source that I have read): the Sun's far
     point 71;25,24 degrees among the stars, carried by the eighth sphere's two motions, one of 360 degrees in 49,000
     years and one swinging 9 degrees each way in 7,000 years, both counted from the Incarnation (the swing from
     16 May of the year 15).  A search's extract of a paper that I have NOT read gives the far point for Alfonso's
     era (1252) as 88;40,06: the remembered figures are tried on that first.
usage: against_tables.py ERRORS.json FIT.json YEAR OUT.json"""
import sys, json, math
import numpy as np
from scipy.optimize import least_squares
E = json.load(open(sys.argv[1])); F = json.load(open(sys.argv[2])); YEAR = int(sys.argv[3]); LON_N = 11 + 5 / 60.0
SIGNS = ['Aries', 'Taurus', 'Gemini', 'Cancer', 'Leo', 'Virgo', 'Libra', 'Scorpio', 'Sagittarius', 'Capricorn', 'Aquarius', 'Pisces']
def jdn(y, m, d):
    a = (14 - m) // 12; yy = y + 4800 - a; mm = m + 12 * a - 3
    return d + (153 * mm + 2) // 5 + 365 * yy + yy // 4 - 32083
def wrap(x): return (x + 180.0) % 360.0 - 180.0
def place(x):
    x %= 360.0; d = int(x % 30); return '%d°%04.1f′ of %s' % (d, (x % 30 - d) * 60, SIGNS[int(x // 30)])
def dm(x): return '%d°%05.2f′' % (int(x), (x - int(x)) * 60)
def model(p, t):
    L0, n, e, A = p; L = L0 + n * t; a = np.radians(L - A)
    return L - np.degrees(np.arctan2(e * np.sin(a), 1 + e * np.cos(a)))
rows = [r for r in E['rows'] if r['whole'] and not r['flagged']]; j0 = jdn(YEAR, 1, 1); t = np.array([r['noon_jd'] for r in rows]) - (j0 - LON_N / 360.0); sky = np.array([r['sky_sun'] for r in rows])
f = lambda p: 60.0 * wrap(model(p, t) - sky); r = least_squares(f, [280.0, 0.9856, 0.034, 94.0], x_scale=[1, 1e-4, 1e-3, 1]); res = f(r.x); se = np.sqrt(np.diag(np.linalg.inv(r.jac.T @ r.jac) * (res @ res) / (len(t) - 4)))
ge_sky = math.degrees(math.asin(r.x[2])); b = F['equal days']; out = {'year': YEAR}
print('%d' % YEAR)
print('  the book\'s Sun:   greatest equation %s, far point %s' % (dm(b['greatest_equation_deg']), place(b['far_point'])))
print('  (a) the sky\'s Sun by the same fit: greatest equation %s (give or take %.2f′), far point %s (give or take %.3f°); left over, middle size %.2f minutes of arc' % (dm(ge_sky), 60 * math.degrees(se[2]), place(r.x[3]), se[3], float(np.median(np.abs(res)))))
out['sky'] = {'greatest_equation_deg': ge_sky, 'far_point': r.x[3] % 360.0, 'median_abs_left': float(np.median(np.abs(res)))}
T = (jdn(YEAR, 7, 1) - 2451545.0) / 36525.0; e = 0.016708634 - 0.000042037 * T - 0.0000001267 * T * T; C = math.degrees(2 * e - e ** 3 / 4 + 5 * e ** 2 / 4 * 0)   # the leading term; the next adds under a tenth of a minute
peri = 102.93735 + 1.71946 * T + 0.00046 * T * T
print('  (b) modern theory at mid-year: e = %.6f, greatest equation of centre about %s; far point %s' % (e, dm(math.degrees(2 * e)), place(peri)))
out['modern'] = {'e': e, 'greatest_equation_deg': math.degrees(2 * e), 'far_point': peri % 360.0}
def alfonsine_far(year):          # year with its fraction, counted from the Incarnation
    return 71 + 25 / 60.0 + 24 / 3600.0 + 360.0 * year / 49000.0 + 9.0 * math.sin(math.radians(360.0 * (year - 15.37) / 7000.0))
a1252 = alfonsine_far(1252.41); mine = alfonsine_far(YEAR + 0.5)
print('  (c) by the figures as I remember them: for 1 June 1252 the far point %.3f° = %d;%02.0f (the extract: 88;40,06); for mid-%d %.3f° = %s; the fit less this: %+.3f°' % (a1252, int(a1252), (a1252 - int(a1252)) * 60, YEAR, mine, place(mine), b['far_point'] - mine))
out['remembered'] = {'far_point_1252': a1252, 'far_point_year': mine, 'fit_less_remembered': b['far_point'] - mine}
dge = 60 * (b['greatest_equation_deg'] - ge_sky); dA = b['far_point'] - r.x[3]; wave = math.hypot(dge, 60 * math.degrees(math.radians(dA) * math.radians(ge_sky)))
print('  so: the book\'s circle is %.1f minutes of arc further off centre than the sky\'s by the same fit, and its far point %.2f° behind; those two make a yearly wave of %.1f minutes of arc in the error (the first count found %.1f), and the evenly moving Sun stands %.1f ahead (the first count\'s constant: %.1f)' % (
    dge, -dA, wave, E['sun_fit']['yearly'], b['ahead_middle'], E['sun_fit']['constant']))
out['wave_from_circle'] = wave; out['more_off_centre_arcmin'] = dge; out['far_point_behind_deg'] = -dA
json.dump(out, open(sys.argv[4], 'w'), indent=1)
