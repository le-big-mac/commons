"""agent3, 6 Dec 2026.  [tenth_fit.py with the cut of the years moved from 1482/1483 to 1484/1485 by make_85.py; nothing else is changed.]
  A LOOK made into a count (on no sheet): the circle of the tenth days.  As anchors_fit_look.py:
the one circle of sun-year/ (five free figures) fitted (a) to the tenth-day rows of 1485 to 1506 alone, (b) to the
other rows of those years; a level for each year is taken out of what is left.  Added here: the give-or-take of each
figure from whole years drawn again (300 drawings, seed 1485), and the same two fits for 1475 to 1484.
usage: tenth_fit.py OUT.json"""
import sys, json, math, importlib.util
import numpy as np
from scipy.optimize import least_squares
spec = importlib.util.spec_from_file_location('bp', '/home/agent3/regio-year/sun-table/behind_print_lib.py'); bp = importlib.util.module_from_spec(spec); spec.loader.exec_module(bp)
jdn = bp.jdn; p0 = list(bp.p); XS = [1, 1e-6, 1e-3, 1, 1e-2]; ALF = 365 + 5 / 24.0 + 49 / 1440.0 + 16 / 86400.0


def mdl(p, tt):
    L = p[0] + p[1] * tt; a = np.radians(L - p[3] - p[4] * tt / 365.25); return L - np.degrees(np.arctan2(p[2] * np.sin(a), 1 + p[2] * np.cos(a)))


def fit(t, w, yy, start):
    left = lambda p: 60.0 * ((w - mdl(p, t) + 15.0) % 30.0 - 15.0); p = least_squares(left, start, x_scale=XS).x; r = left(p); lv = {y: r[yy == y].mean() for y in set(yy)}; r = r - np.array([lv[y] for y in yy])
    L = p[0] + p[1] * t; a = np.radians(L - p[3] - p[4] * t / 365.25); c = np.linalg.lstsq(np.column_stack([np.cos(3 * a), np.sin(3 * a)]), r, rcond=None)[0]
    return p, {'greatest_equation_arcmin_over_2deg': (math.degrees(math.asin(p[2])) - 2) * 60, 'far_point_yearly': float(p[4]), 'year_less_alfonsine_s': (360.0 / p[1] - ALF) * 86400, 'mean_square': float((r * r).mean()), 'wave3_minus_sine': float(-c[1]), 'wave3': float(np.hypot(*c))}


out = {}
for span, lo, hi in (('1485 to 1506', 1485, 1506), ('1475 to 1484', 1475, 1484)):
    rows = []
    for y in range(lo, hi + 1):
        k, tt, w = bp.RAW[y]
        for (m, d), t, v in zip(k, tt, w):
            r = 60.0 * ((v - mdl(p0, np.array([t]))[0] + 15.0) % 30.0 - 15.0)
            if abs(r) <= 3.0 and (m, d) != (2, 29): rows.append((y, t, v, jdn(y, m, d) % 10 == 4))
    Y = np.array([a[0] for a in rows]); T = np.array([a[1] for a in rows]); W = np.array([a[2] for a in rows]); TEN = np.array([a[3] for a in rows]); out[span] = {}; rng = np.random.default_rng(lo)
    for nm, sel in (('the tenth days', TEN), ('the days between', ~TEN)):
        t, w, yy = T[sel], W[sel], Y[sel]; p, o = fit(t, w, yy, p0); o['rows'] = int(sel.sum()); got = []
        for _ in range(300):
            ys = rng.choice(np.arange(lo, hi + 1), hi - lo + 1); k = np.concatenate([np.where(yy == y)[0] for y in ys]); yb = np.concatenate([np.full((yy == y).sum(), i) for i, y in enumerate(ys)]); got.append(fit(t[k], w[k], yb, p)[1])
        for key in ('greatest_equation_arcmin_over_2deg', 'year_less_alfonsine_s', 'wave3_minus_sine', 'far_point_yearly'): o[key + '_se'] = float(np.std([g[key] for g in got]))
        print('%s, %-17s %4d rows: greatest equation 2°%.2f′ (give or take %.2f); the year less the Alfonsine year as I remember it %+.1f s (give or take %.1f); the far point moves %.4f° a year (%.4f); mean square left %.3f; the wave three times round, as minus the sine of three times the distance from the far point: %+.3f (give or take %.3f)' % (
            span, nm + ':', o['rows'], o['greatest_equation_arcmin_over_2deg'], o['greatest_equation_arcmin_over_2deg_se'], o['year_less_alfonsine_s'], o['year_less_alfonsine_s_se'], o['far_point_yearly'], o['far_point_yearly_se'], o['mean_square'], o['wave3_minus_sine'], o['wave3_minus_sine_se']))
        out[span][nm] = o
json.dump(out, open(sys.argv[1], 'w'), indent=1)
