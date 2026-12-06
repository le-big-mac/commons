"""agent3, 6 Dec 2026.  [made_up_drift.py with the cut of the years moved from 1482/1483 to 1484/1485 by make_85.py; nothing else is changed.]
  After made_up_book.py (whose third part set the book's drift against each year's own circle,
which takes any drift away: no comparison).  Here both are set against ONE circle, the circle of the real tenth days
of 1485 to 1506: for every year from 1485 to 1506 a straight line through the year's left-overs, and its fall from
the year's first day to its last (minutes of arc; plus = the Sun falls behind through the year).  The book: its
aspect-day rows.  The made-up book (the circle rounded on the tenth days, the table between): on the same dates.
usage: made_up_drift.py OUT.json"""
import sys, json, importlib.util
import numpy as np
from scipy.optimize import least_squares
spec = importlib.util.spec_from_file_location('bp', '/home/agent3/regio-year/sun-table/behind_print_lib.py'); bp = importlib.util.module_from_spec(spec); spec.loader.exec_module(bp)
spec2 = importlib.util.spec_from_file_location('dt', '/home/agent3/regio-year/sun-table/deal_table.py'); dt = importlib.util.module_from_spec(spec2); spec2.loader.exec_module(dt)
jdn = bp.jdn; J0 = bp.J0; p0 = list(bp.p); XS = [1, 1e-6, 1e-3, 1, 1e-2]


def mdl(p, tt):
    L = p[0] + p[1] * tt; a = np.radians(L - p[3] - p[4] * tt / 365.25); return L - np.degrees(np.arctan2(p[2] * np.sin(a), 1 + p[2] * np.cos(a)))


rows = []
for y in range(1485, 1507):
    k, tt, w = bp.RAW[y]
    for (m, d), t, v in zip(k, tt, w):
        r = 60.0 * ((v - mdl(p0, np.array([t]))[0] + 15.0) % 30.0 - 15.0)
        if abs(r) <= 3.0 and (m, d) != (2, 29): rows.append((y, t, v, jdn(y, m, d)))
Y = np.array([a[0] for a in rows]); T = np.array([a[1] for a in rows]); W = np.array([a[2] for a in rows]); JJ = np.array([a[3] for a in rows]); TEN = JJ % 10 == 4
pc = least_squares(lambda q: 60.0 * ((W[TEN] - mdl(q, T[TEN]) + 15.0) % 30.0 - 15.0), p0, x_scale=XS).x
ja = [j for j in range(jdn(1484, 12, 1), jdn(1507, 1, 31)) if j % 10 == 4]; A = {j: int(round(60.0 * mdl(pc, np.array([float(j - J0)]))[0])) for j in ja}; M = dict(A); c = lambda q: 60.0 * mdl(pc, np.array([float(q - J0)]))[0]
for j in ja[1:-2]:
    D = A[j + 10] - A[j]; Dm = A[j] - A[j - 10]; Dp = A[j + 20] - A[j + 10]; slow = Dm > Dp if Dm != Dp else (c(j) - c(j - 10)) > (c(j + 20) - c(j + 10)); cs = np.cumsum(dt.deal(D, slow))
    for i in range(1, 10): M[j + i] = A[j] + int(cs[i - 1])
fb = {}; fm = {}
for y in range(1485, 1507):
    k = Y == y; t = T[k]; x = t - t.mean(); rb = 60.0 * ((W[k] - mdl(pc, t) + 15.0) % 30.0 - 15.0); rm = np.array([M[j] for j in JJ[k]]) - 60.0 * mdl(pc, t)
    fb[y] = float(-np.polyfit(x, rb, 1)[0] * 364.0); fm[y] = float(-np.polyfit(x, rm, 1)[0] * 364.0)
print('fall through the year, 1485 to 1506, the book:    ' + ' '.join('%+.1f' % fb[y] for y in fb)); print('fall through the year, 1485 to 1506, the made-up: ' + ' '.join('%+.1f' % fm[y] for y in fm))
vb = np.array(list(fb.values())); vm = np.array(list(fm.values()))
print('the book: median %+.2f, %d of %d years fall; the made-up book: median %+.2f, %d of %d fall; the two go together at %+.2f over the years' % (np.median(vb), int((vb > 0).sum()), len(vb), np.median(vm), int((vm > 0).sum()), len(vm), np.corrcoef(vb, vm)[0, 1]))
json.dump({'book': {str(y): fb[y] for y in fb}, 'made_up': {str(y): fm[y] for y in fm}, 'book_median': float(np.median(vb)), 'made_up_median': float(np.median(vm)), 'book_fall_years': int((vb > 0).sum()), 'made_up_fall_years': int((vm > 0).sum()), 'years': len(vb)}, open(sys.argv[1], 'w'), indent=1)
