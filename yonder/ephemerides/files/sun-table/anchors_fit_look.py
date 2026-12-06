"""agent3, 6 Dec 2026.  A LOOK, on no sheet.  If the Sun was reckoned on the tenth days and dealt out between, the
tenth days alone carry the reckoner's circle; the days between carry the dealing's habits as well (the larger steps
first while the Sun slows, the smaller first while it quickens: that puts the days between above the true place in
one half of the year and below it in the other).  So: the one circle of sun-year/ (five free figures) fitted again
 (a) to the tenth-day rows of 1483 to 1506 alone,  (b) to the other rows of those years,  (c) to all rows of them;
each year given its own level on top (the mean of its left-overs), as in sun-year/.  For each: the greatest
equation, the far point in 1491 and its yearly motion, the year, the mean square of what is left, and the wave three
times round the year (its half swing and where it crests, in degrees from the far point) in what is left.
usage: anchors_fit_look.py OUT.json"""
import sys, json, math, importlib.util
import numpy as np
from scipy.optimize import least_squares
spec = importlib.util.spec_from_file_location('bp', '/home/agent3/regio-year/sun-table/behind_print_lib.py'); bp = importlib.util.module_from_spec(spec); spec.loader.exec_module(bp)
jdn = bp.jdn; J0 = bp.J0; p0 = list(bp.p); XS = [1, 1e-6, 1e-3, 1, 1e-2]; ALF = 365 + 5 / 24.0 + 49 / 1440.0 + 16 / 86400.0


def mdl(p, tt):
    L = p[0] + p[1] * tt; a = np.radians(L - p[3] - p[4] * tt / 365.25); return L - np.degrees(np.arctan2(p[2] * np.sin(a), 1 + p[2] * np.cos(a)))


rows = []
for y in range(1483, 1507):
    k, tt, w = bp.RAW[y]
    for (m, d), t, v in zip(k, tt, w):
        r = 60.0 * ((v - mdl(p0, np.array([t]))[0] + 15.0) % 30.0 - 15.0)
        if abs(r) <= 3.0 and (m, d) != (2, 29): rows.append((y, t, v, jdn(y, m, d) % 10 == 4))
Y = np.array([a[0] for a in rows]); T = np.array([a[1] for a in rows]); W = np.array([a[2] for a in rows]); TEN = np.array([a[3] for a in rows]); out = {}
for nm, sel in (('the tenth days', TEN), ('the days between', ~TEN), ('all rows', np.ones(len(rows), bool))):
    t, w, yy = T[sel], W[sel], Y[sel]; left = lambda p: 60.0 * ((w - mdl(p, t) + 15.0) % 30.0 - 15.0)
    def lv(p):          # with a level for every year
        r = left(p); return r - np.array([r[yy == y].mean() for y in yy]) if False else r
    p = least_squares(left, p0, x_scale=XS).x; r = left(p); r = r - np.array([dict((y, r[yy == y].mean()) for y in set(yy))[y] for y in yy])
    L = p[0] + p[1] * t; a = np.radians(L - p[3] - p[4] * t / 365.25); M = np.column_stack([np.cos(3 * a), np.sin(3 * a)]); c = np.linalg.lstsq(M, r, rcond=None)[0]; amp = float(np.hypot(*c)); crest = float(np.degrees(np.arctan2(c[1], c[0])) / 3 % 120)
    M1 = np.column_stack([np.cos(a), np.sin(a)]); c1 = np.linalg.lstsq(M1, r, rcond=None)[0]
    ge = math.degrees(math.asin(p[2])); yd = 360.0 / p[1]
    o = {'rows': int(sel.sum()), 'greatest_equation_arcmin_over_2deg': (ge - 2) * 60, 'far_point_1491': p[3] % 360.0, 'far_point_yearly': p[4], 'year_less_alfonsine_s': (yd - ALF) * 86400, 'mean_square': float((r * r).mean()), 'wave3': amp, 'wave3_crest': crest, 'sin3': float(-c[1])}
    print('%-17s %4d rows: greatest equation 2°%.2f′; far point %.3f° in 1491, moving %.4f° a year; the year less the Alfonsine year %+.1f s; mean square left %.3f; the wave three times round: %.3f, cresting %.0f° from the far point (as minus sine of three times the distance: %.3f)' % (nm + ':', o['rows'], o['greatest_equation_arcmin_over_2deg'], o['far_point_1491'], o['far_point_yearly'], o['year_less_alfonsine_s'], o['mean_square'], amp, crest, o['sin3']))
    out[nm] = o
json.dump(out, open(sys.argv[1], 'w'), indent=1)
