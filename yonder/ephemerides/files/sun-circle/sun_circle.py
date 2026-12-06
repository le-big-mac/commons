"""agent3, 6 Dec 2026.  The circle of the book's Sun.  To the printed places of the Sun in one year of Regiomontanus's
Ephemerides (the rows of the first count, errors.json: every day read whole and not flagged) a circle set off centre
is fitted by least squares:

    place = L + q,   L = L0 + n * t  (the evenly moving Sun),   q = -atan( e sin a / (1 + e cos a) ),   a = L - A

with four figures free: L0, the daily motion n, the distance off centre e (the circle's radius being 1; the greatest
equation is asin e) and the far point A.  Twice: t as the day's number (days of equal length), and t as the instant of
the sundial's noon at Nuremberg that the first count worked out (noon_jd).  A day more than 5 minutes of arc from the
first fit is named, left out, and the fit made again (the sheet says so).  Then the evenly moving Sun is held against
modern theory's (Meeus's mean longitude of date, less 20.5 seconds of arc for aberration) at each day's noon by a
steady clock at Nuremberg, 11 degrees 5 minutes east, with 200 seconds between the two modern time scales.
The spread of each figure is from the fit's own curvature and the left-overs' size; a spread over days drawn again
with replacement (400 drawings, seed 1498) stands beside it.
usage: sun_circle.py ERRORS.json YEAR OUT.json"""
import sys, json, math
import numpy as np
from scipy.optimize import least_squares

E = json.load(open(sys.argv[1])); YEAR = int(sys.argv[2]); LON_N = 11 + 5 / 60.0; DT = 200.0
SIGNS = ['Aries', 'Taurus', 'Gemini', 'Cancer', 'Leo', 'Virgo', 'Libra', 'Scorpio', 'Sagittarius', 'Capricorn', 'Aquarius', 'Pisces']


def jdn(y, m, d):          # the Julian calendar's day number (noon)
    a = (14 - m) // 12; yy = y + 4800 - a; mm = m + 12 * a - 3
    return d + (153 * mm + 2) // 5 + 365 * yy + yy // 4 - 32083


def wrap(x): return (x + 180.0) % 360.0 - 180.0


def place(x):
    x %= 360.0; d = int(x % 30); mi = (x % 30 - d) * 60
    return '%d°%04.1f′ of %s' % (d, mi, SIGNS[int(x // 30)])


def model(p, t):
    L0, n, e, A = p; L = L0 + n * t; a = np.radians(L - A)
    return L - np.degrees(np.arctan2(e * np.sin(a), 1 + e * np.cos(a)))


rows = [r for r in E['rows'] if r['whole'] and not r['flagged']]; j0 = jdn(YEAR, 1, 1)
day = np.array([jdn(YEAR, r['month'], r['day']) - j0 for r in rows], float); sundial = np.array([r['noon_jd'] for r in rows]) - (j0 - LON_N / 360.0); book = np.array([r['book_sun'] for r in rows])
assert len(rows) == E['days_counted'] and np.all(np.abs(sundial - day) < 0.02)          # the sundial's noon is within half an hour of the steady clock's
out = {'year': YEAR, 'days': len(rows)}; print('%d: %d days' % (YEAR, len(rows)))


def fit(t, keep):
    f = lambda p: 60.0 * wrap(model(p, t[keep]) - book[keep]); r = least_squares(f, [280.0, 0.9856, 0.0378, 91.0], x_scale=[1, 1e-4, 1e-3, 1])
    res = f(r.x); dof = keep.sum() - 4; cov = np.linalg.inv(r.jac.T @ r.jac) * (res @ res) / dof
    return r.x, np.sqrt(np.diag(cov)), res


for name, t in (('equal days', day), ('sundial days', sundial)):
    keep = np.ones(len(rows), bool); p, se, res = fit(t, keep); far = np.abs(60.0 * wrap(model(p, t) - book)) > 5.0
    if far.any(): keep = ~far; p, se, res = fit(t, keep)
    named = ['%d-%02d-%02d (printed %s; %+.0f from the fit)' % (YEAR, rows[i]['month'], rows[i]['day'], place(book[i]), -60.0 * wrap(model(p, t[i:i + 1])[0] - book[i])) for i in np.where(far)[0]]
    rng = np.random.default_rng(1498); idx = np.where(keep)[0]; boot = []
    for _ in range(400):
        k = rng.choice(idx, len(idx)); f = lambda q: 60.0 * wrap(model(q, t[k]) - book[k]); boot.append(least_squares(f, p, x_scale=[1, 1e-4, 1e-3, 1]).x)
    bs = np.std(np.array(boot), axis=0)
    ge = math.degrees(math.asin(p[2])); ge_se = math.degrees(se[2] / math.sqrt(1 - p[2] ** 2)); ge_bs = math.degrees(bs[2] / math.sqrt(1 - p[2] ** 2))
    med = float(np.median(np.abs(res))); rms = float(np.sqrt(np.mean(res ** 2)))
    # the left-over's half-yearly wave, to see whether a wave is left in it
    L = np.radians(model(p, t[keep])); G = np.column_stack([np.sin(2 * L), np.cos(2 * L), np.sin(L), np.cos(L)]); c = np.linalg.lstsq(G, res, rcond=None)[0]
    o = {'L0': p[0] % 360.0, 'n': p[1], 'e': p[2], 'far_point': p[3] % 360.0, 'se': [float(x) for x in se], 'boot': [float(x) for x in bs], 'greatest_equation_deg': ge, 'greatest_equation_se_arcmin': 60 * ge_se, 'greatest_equation_boot_arcmin': 60 * ge_bs,
         'median_abs_left': med, 'rms_left': rms, 'far_days': named, 'days_fitted': int(keep.sum()), 'left_half_yearly': float(math.hypot(c[0], c[1])), 'left_yearly': float(math.hypot(c[2], c[3]))}
    out[name] = o
    print('  %-12s greatest equation %d°%05.2f′ (give or take %.2f; by drawing again %.2f)   far point %s = %.3f° (give or take %.3f; %.3f)   daily motion %.7f° (give or take %.7f)' % (
        name + ':', int(ge), (ge - int(ge)) * 60, 60 * ge_se, 60 * ge_bs, place(p[3]), p[3] % 360.0, se[3], bs[3], p[1], se[1]))
    print('  %-12s left over: middle size %.3f, root mean square %.3f minutes of arc on %d days; a half-yearly wave of %.2f and a yearly of %.2f left in it; far days: %s' % ('', med, rms, keep.sum(), o['left_half_yearly'], o['left_yearly'], '; '.join(named) or 'none'))
    if name == 'equal days':
        # the evenly moving Sun against modern theory's, at noon by a steady clock at Nuremberg
        jd_tt = j0 + day - LON_N / 360.0 + DT / 86400.0; T = (jd_tt - 2451545.0) / 36525.0; Lmod = 280.46646 + 36000.76983 * T + 0.0003032 * T * T - 20.5 / 3600.0
        ahead = 60.0 * wrap(p[0] + p[1] * day - Lmod); o['ahead_start'] = float(ahead[0]); o['ahead_end'] = float(ahead[-1]); o['ahead_middle'] = float(np.median(ahead)); o['n_modern'] = 36000.76983 / 36525.0
        print('  %-12s the evenly moving Sun ahead of modern theory\'s by %.2f minutes of arc at the year\'s start, %.2f at its end (middle %.2f)' % ('', ahead[0], ahead[-1], np.median(ahead)))
        # the book's Sun less the sky's, as the first count has it, and what the fitted circle against a modern one would make of it
        o['L0_se_arcmin'] = 60 * float(se[0])
json.dump(out, open(sys.argv[3], 'w'), indent=1)
