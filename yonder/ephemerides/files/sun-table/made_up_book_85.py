"""agent3, 6 Dec 2026.  [made_up_book.py with the cut of the years moved from 1482/1483 to 1484/1485 by make_85.py; nothing else is changed.]
  A check on no sheet: a MADE-UP BOOK from the two rules alone, put through the counts that
were made on the real one.  For 1485 to 1506: the circle fitted to the real tenth days (tenth_fit.py's first fit,
made again here), rounded to the minute on every tenth day (Julian day number ending in 4); the nine days between
dealt out by deal_table.py, slowing or quickening being judged from the made-up tenth days themselves (the ten days
before against the ten days after; if they are equal, from the circle).  Then, on the same dates as the real rows:
 (1) the one circle fitted to the tenth days alone and to the days between alone: greatest equation, the wave three
     times round (as minus the sine of three times the distance from the far point), the mean square left;
 (2) the left-overs of two years on the same date, k years apart: r(k) for k = 1 to 8 (as sun_table.py; each year's
     line taken away);
 (3) in the made-up years 1493 and 1498, all days: how a day's left-over goes with the next day's, and the drift
     through the year (a straight line through the left-overs: its fall from 1 January to 31 December).
Beside each: the real book's figure from the files of the earlier counts.     usage: made_up_book.py OUT.json"""
import sys, json, math, importlib.util
import numpy as np
from scipy.optimize import least_squares
spec = importlib.util.spec_from_file_location('bp', '/home/agent3/regio-year/sun-table/behind_print_lib.py'); bp = importlib.util.module_from_spec(spec); spec.loader.exec_module(bp)
spec2 = importlib.util.spec_from_file_location('dt', '/home/agent3/regio-year/sun-table/deal_table.py'); dt = importlib.util.module_from_spec(spec2); spec2.loader.exec_module(dt)
jdn = bp.jdn; J0 = bp.J0; p0 = list(bp.p); XS = [1, 1e-6, 1e-3, 1, 1e-2]; R = bp.R


def mdl(p, tt):
    L = p[0] + p[1] * tt; a = np.radians(L - p[3] - p[4] * tt / 365.25); return L - np.degrees(np.arctan2(p[2] * np.sin(a), 1 + p[2] * np.cos(a)))


rows = []
for y in range(1485, 1507):
    k, tt, w = bp.RAW[y]
    for (m, d), t, v in zip(k, tt, w):
        r = 60.0 * ((v - mdl(p0, np.array([t]))[0] + 15.0) % 30.0 - 15.0)
        if abs(r) <= 3.0 and (m, d) != (2, 29): rows.append((y, m, d, t, v, jdn(y, m, d)))
Y = np.array([a[0] for a in rows]); T = np.array([a[3] for a in rows]); W = np.array([a[4] for a in rows]); JJ = np.array([a[5] for a in rows]); TEN = JJ % 10 == 4
pc = least_squares(lambda q: 60.0 * ((W[TEN] - mdl(q, T[TEN]) + 15.0) % 30.0 - 15.0), p0, x_scale=XS).x
# the made-up book, every day from late 1484 to early 1507
ja = [j for j in range(jdn(1484, 12, 1), jdn(1507, 1, 31)) if j % 10 == 4]; A = {j: int(round(60.0 * mdl(pc, np.array([float(j - J0)]))[0])) for j in ja}; M = dict(A)
for j in ja[1:-2]:
    D = A[j + 10] - A[j]; Dm = A[j] - A[j - 10]; Dp = A[j + 20] - A[j + 10]
    if Dm != Dp: slow = Dm > Dp
    else: c = lambda q: 60.0 * mdl(pc, np.array([float(q - J0)]))[0]; slow = (c(j) - c(j - 10)) > (c(j + 20) - c(j + 10))
    cs = np.cumsum(dt.deal(D, slow))
    for i in range(1, 10): M[j + i] = A[j] + int(cs[i - 1])
Wm = np.array([M[j] / 60.0 for j in JJ])          # the made-up places on the real rows' dates (degrees, not within a sign)


def fit(t, w, yy, start, within):
    left = (lambda p: 60.0 * ((w - mdl(p, t) + 15.0) % 30.0 - 15.0)) if within else (lambda p: 60.0 * (w - mdl(p, t)))
    p = least_squares(left, start, x_scale=XS).x; r = left(p); lv = {y: r[yy == y].mean() for y in set(yy)}; r = r - np.array([lv[y] for y in yy]); L = p[0] + p[1] * t; a = np.radians(L - p[3] - p[4] * t / 365.25)
    c = np.linalg.lstsq(np.column_stack([np.cos(3 * a), np.sin(3 * a)]), r, rcond=None)[0]; return {'greatest_equation_arcmin_over_2deg': (math.degrees(math.asin(p[2])) - 2) * 60, 'wave3_minus_sine': float(-c[1]), 'mean_square': float((r * r).mean())}


out = {'circle_greatest_equation': (math.degrees(math.asin(pc[2])) - 2) * 60}
print('the made-up book is built on a circle with a greatest equation of 2°%.2f′' % out['circle_greatest_equation'])
for nm, sel in (('the tenth days', TEN), ('the days between', ~TEN)):
    a = fit(T[sel], Wm[sel], Y[sel], pc, False); b = fit(T[sel], W[sel], Y[sel], p0, True); out[nm] = {'made_up': a, 'book': b}
    print('(1) %-17s made-up: greatest equation 2°%.2f′, wave thrice %+.3f, mean square %.3f   |   the book: 2°%.2f′, %+.3f, %.3f' % (nm + ':', a['greatest_equation_arcmin_over_2deg'], a['wave3_minus_sine'], a['mean_square'], b['greatest_equation_arcmin_over_2deg'], b['wave3_minus_sine'], b['mean_square']))
# (2) r(k)
def resid(Wv, within):
    D = {}
    for y in range(1485, 1507):
        k = Y == y; t = T[k]; r = (60.0 * ((Wv[k] - mdl(pc, t) + 15.0) % 30.0 - 15.0)) if within else 60.0 * (Wv[k] - mdl(pc, t)); x = t - t.mean(); r = r - np.polyval(np.polyfit(x, r, 1), x)
        D[y] = {(rows[i][1], rows[i][2]): float(v) for i, v in zip(np.where(k)[0], r)}
    return D
def rk(D, k):
    a, b = [], []
    for y in range(1485, 1507 - k):
        for d in D[y]:
            if d in D[y + k]: a.append(D[y][d]); b.append(D[y + k][d])
    return float(np.corrcoef(a, b)[0, 1])
Dm_, Db_ = resid(Wm, False), resid(W, True); out['r'] = {'made_up': [rk(Dm_, k) for k in range(1, 9)], 'book': [rk(Db_, k) for k in range(1, 9)]}
print('(2) same date, k = 1 to 8 years apart, 1485 to 1506: made-up ' + ' '.join('%+.2f' % v for v in out['r']['made_up']) + '   |   the book ' + ' '.join('%+.2f' % v for v in out['r']['book']))
# (3) the two whole years
out['whole'] = {}
for y, ef in ((1498, 'errors.json'), (1493, 'second-year/errors.json')):
    js = list(range(jdn(y, 1, 1), jdn(y, 12, 31) + 1)); t = np.array([float(j - J0) for j in js]); m = np.array([float(M[j]) for j in js]); p = least_squares(lambda q: m - 60.0 * mdl(q, t), pc, x_scale=XS).x; r = m - 60.0 * mdl(p, t); go = float(np.corrcoef(r[:-1], r[1:])[0, 1])
    rc = m - 60.0 * mdl(pc, t); sl = np.polyfit(t - t.mean(), rc, 1)[0] * 364.0; ten = np.array([j % 10 == 4 for j in js]); U = json.load(open('unround-9.json'))[str(y)]['res']; bk = np.array([U[k] for k in sorted(U, key=int)]); kk = np.array(sorted(int(k) for k in U)); bsl = np.polyfit(kk - kk.mean(), bk, 1)[0] * 364.0
    E = json.load(open('two-years.json'))['9'][str(y)]
    out['whole'][str(y)] = {'made_up_goes_with_next': go, 'book_goes_with_next': E['book'], 'made_up_fall': float(-sl), 'book_fall': float(-bsl), 'made_up_ms_tenth': float((r[ten] ** 2).mean()), 'made_up_ms_between': float((r[~ten] ** 2).mean()), 'made_up_ge': (math.degrees(math.asin(p[2])) - 2) * 60}
    print('(3) %d, all days: made-up: a day goes with the next at %+.2f (the book %+.2f); mean square %.3f on tenth days, %.3f between; the year\'s own circle 2°%.2f′; fall through the year %.2f minutes of arc (the book, against its own circle: %.2f)' % (y, go, E['book'], out['whole'][str(y)]['made_up_ms_tenth'], out['whole'][str(y)]['made_up_ms_between'], out['whole'][str(y)]['made_up_ge'], -sl, -bsl))
json.dump(out, open(sys.argv[1], 'w'), indent=1)
