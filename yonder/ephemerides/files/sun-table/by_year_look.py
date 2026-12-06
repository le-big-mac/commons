"""agent3, 6 Dec 2026.  A LOOK, on no sheet: where does the book's way of making the Sun change?  The circle fitted
to the tenth days of 1483 to 1506 (tenth_fit.py's first fit, made again here) is held fixed; for every year the
left-overs of its rows against that circle, a straight line through the year taken away.  Printed by year:
 lvl   the year's level against that circle (the line's value at mid-year), minutes of arc
 eq    the share of sin(distance from the far point) in the left-overs: minus = a smaller greatest equation
 w3    the wave three times round, as minus the sine of three times the distance
 ten   the mean square of the left-overs on the tenth days (Julian day number ending in 4), and "oth" on the others
 tab   read days between two read tenth days that the dealing table gives to the minute / such days
usage: by_year_look.py OUT.json"""
import sys, json, math, importlib.util
import numpy as np
from scipy.optimize import least_squares
spec = importlib.util.spec_from_file_location('bp', '/home/agent3/regio-year/sun-table/behind_print_lib.py'); bp = importlib.util.module_from_spec(spec); spec.loader.exec_module(bp)
jdn = bp.jdn; J0 = bp.J0; p0 = list(bp.p); XS = [1, 1e-6, 1e-3, 1, 1e-2]; DT = json.load(open('deal-test.json'))


def mdl(p, tt):
    L = p[0] + p[1] * tt; a = np.radians(L - p[3] - p[4] * tt / 365.25); return L - np.degrees(np.arctan2(p[2] * np.sin(a), 1 + p[2] * np.cos(a)))


rows = []
for y in bp.YEARS:
    k, tt, w = bp.RAW[y]
    for (m, d), t, v in zip(k, tt, w):
        r = 60.0 * ((v - mdl(p0, np.array([t]))[0] + 15.0) % 30.0 - 15.0)
        if abs(r) <= 3.0 and (m, d) != (2, 29): rows.append((y, t, v, jdn(y, m, d) % 10 == 4))
Y = np.array([a[0] for a in rows]); T = np.array([a[1] for a in rows]); W = np.array([a[2] for a in rows]); TEN = np.array([a[3] for a in rows])
sel = TEN & (Y >= 1483); p = least_squares(lambda q: 60.0 * ((W[sel] - mdl(q, T[sel]) + 15.0) % 30.0 - 15.0), p0, x_scale=XS).x
print('the circle of the tenth days of 1483 to 1506: greatest equation 2°%.2f′' % ((math.degrees(math.asin(p[2])) - 2) * 60)); out = {}
tab = {}; 
for span in DT:
    for yk, v in DT[span]['book']['by_year'].items(): tab[int(yk)] = v
for y in bp.YEARS:
    k = Y == y; t = T[k]; r = 60.0 * ((W[k] - mdl(p, t) + 15.0) % 30.0 - 15.0); x = t - t.mean(); c = np.polyfit(x, r, 1); lvl = float(c[1]); r0 = r - np.polyval(c, x)
    L = p[0] + p[1] * t; a = np.radians(L - p[3] - p[4] * t / 365.25); M = np.column_stack([np.ones(len(t)), x, np.sin(a), np.cos(a), np.sin(3 * a), np.cos(3 * a)]); cc = np.linalg.lstsq(M, r, rcond=None)[0]
    ten = TEN[k]; o = {'level': lvl, 'eq': float(cc[2]), 'w3': float(-cc[4]), 'ten': float((r0[ten] ** 2).mean()), 'oth': float((r0[~ten] ** 2).mean()), 'tab': tab.get(y)}; out[str(y)] = o
    print('%d  lvl %+.2f  eq %+.2f  w3 %+.2f  ten %.2f  oth %.2f  %s' % (y, lvl, o['eq'], o['w3'], o['ten'], o['oth'], ('tab %d/%d' % (tab[y][1], tab[y][0])) if y in tab else ''))
json.dump(out, open(sys.argv[1], 'w'), indent=1)
