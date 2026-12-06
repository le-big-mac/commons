"""agent3, 6 Dec 2026.  Was the book's Sun copied from a table of four years?  The rows are those that the one fit of
sun-year/sun_year.py kept (the first printing's Sun on the aspects' days of 1475 to 1506); a row's left-over is the
printed place less that fit (sun-year/fit.json), and from each year's left-overs a straight line through the year is
taken away.  For each distance k from 1 to 8 years: every pair of rows on the same day of the same month in two years
k apart (29 February left out) gives a pair of left-overs; r(k) is their correlation over all such pairs.
Beside the sheet's figures the program prints how often chance does as much:
  for the fourth year standing out (and the eighth): the thirty-two years put in a random order, 4,000 times;
  for the faults coming again at all: the second year's dates moved on by a number of days drawn from 20 to 180
  (round the year), 2,000 times, so that the same years are set against each other on different dates.
Then, on the two years read whole (sun-circle/fit-YEAR.json and the first count's rows): the share b of the sawtooth
that taking the equation at a whole degree of the Sun's distance from the far point would make (the place within the
degree, less one half, times the equation's slope there, as the sheet words it; and, for the record, the same with
the nearest whole degree).     usage: sun_table.py OUT.json"""
import sys, os, json, math
import numpy as np
R = '/home/agent3/regio-year/'; F = json.load(open(R + 'sun-year/fit.json')); src = open(R + 'sun-year/sun_year.py', encoding='utf-8').read()
ns = {}; exec(compile(src[src.index('R = '):src.index('J0 = jdn(1491, 1, 1)')], 'head', 'exec'), ns); jdn = ns['jdn']; J0 = jdn(1491, 1, 1); YEARS = list(range(1475, 1507))
p = [F['L0_1491'], F['n'], F['e'], F['far_point_1491'], F['far_point_yearly']]


def model(tt):
    L = p[0] + p[1] * tt; a = np.radians(L - p[3] - p[4] * tt / 365.25); return L - np.degrees(np.arctan2(p[2] * np.sin(a), 1 + p[2] * np.cos(a)))


def load(y):
    paths = [R + 'first-printing/days-%d/days.md' % y, R + 'first-printing/days-%d/days-rest.md' % y] if os.path.exists(R + 'first-printing/days-%d/days.md' % y) else [R + 'map/%d/days.md' % y]; rows = {}
    for q in paths:
        if not os.path.exists(q): continue
        for ln in open(q, encoding='utf-8').read().splitlines():
            f = [x.strip() for x in ln.split('|')]
            if ln.startswith('day |') and len(f) >= 5 and f[1].isdigit() and f[2].isdigit() and f[3].isdigit() and f[4].isdigit(): rows.setdefault((int(f[1]), int(f[2])), int(f[3]) + int(f[4]) / 60.0)
    k = sorted(rows); tt = np.array([jdn(y, m, d) - J0 for m, d in k], float); w = np.array([rows[x] for x in k]); r = 60.0 * ((w - model(tt) + 15.0) % 30.0 - 15.0); ok = np.abs(r) <= 3.0
    k = [x for x, o in zip(k, ok) if o]; tt = tt[ok]; r = r[ok]; x = tt - tt.mean(); r = r - np.polyval(np.polyfit(x, r, 1), x)          # the year's own line taken away
    return {d: float(v) for d, v in zip(k, r) if d != (2, 29)}, {d: int(t - (jdn(y, 1, 1) - J0)) for d, t in zip(k, tt) if d != (2, 29)}


D = {}; DOY = {}
for y in YEARS: D[y], DOY[y] = load(y)
total = sum(len(D[y]) for y in YEARS); print('rows: %d in thirty-two years (the fit kept %d; 29 February left out)' % (total, F['kept']))


def pairs(order, k, shift=0):
    a, b = [], []
    for i in range(len(order) - k):
        A, B = D[order[i]], D[order[i + k]]
        if shift == 0:
            for d in A:
                if d in B: a.append(A[d]); b.append(B[d])
        else:
            inv = {(v + shift) % 365: B[d] for d, v in DOY[order[i + k]].items()}
            for d, v in DOY[order[i]].items():
                if v in inv: a.append(A[d]); b.append(inv[v])
    return np.array(a), np.array(b)


def rk(order, k, shift=0):
    a, b = pairs(order, k, shift); return (float(np.corrcoef(a, b)[0, 1]) if len(a) > 2 else float('nan')), len(a)


r = {}; n = {}
for k in range(1, 9): r[k], n[k] = rk(YEARS, k)
c4 = r[4] - (r[1] + r[2] + r[3]) / 3; c8 = r[8] - (r[5] + r[6] + r[7]) / 3; m8 = sum(r[k] for k in range(1, 9)) / 8
print('same date, years k apart: ' + '; '.join('k=%d: r %+.3f on %d pairs' % (k, r[k], n[k]) for k in range(1, 9)))
print('the fourth year less the mean of the first three: %+.3f; the eighth less the mean of the fifth to seventh: %+.3f; the mean of all eight: %+.3f' % (c4, c8, m8))
rng = np.random.default_rng(1498); g4 = []; g8 = []
for _ in range(4000):
    o = list(rng.permutation(YEARS)); rr = {k: rk(o, k)[0] for k in range(1, 9)}; g4.append(rr[4] - (rr[1] + rr[2] + rr[3]) / 3); g8.append(rr[8] - (rr[5] + rr[6] + rr[7]) / 3)
g4 = np.array(g4); g8 = np.array(g8); gm = []
for _ in range(2000):
    s = int(rng.integers(20, 181)); gm.append(sum(rk(YEARS, k, s)[0] for k in range(1, 9)) / 8)
gm = np.array(gm)
print('chance: with the years in a random order the fourth-year figure scatters by %.3f and is as high as %+.3f in %d of 4,000 orders; the eighth-year figure scatters by %.3f and is as high as %+.3f in %d' % (float(g4.std()), c4, int((g4 >= c4).sum()), float(g8.std()), c8, int((g8 >= c8).sum())))
print('chance: with the second year\'s dates moved on, the mean of the eight scatters by %.3f about %+.3f and is as high as %+.3f in %d of 2,000 moves' % (float(gm.std()), float(gm.mean()), m8, int((gm >= m8).sum())))
out = {'rows': total, 'r': {str(k): r[k] for k in r}, 'n': {str(k): n[k] for k in n}, 'fourth_less_first_three': c4, 'eighth_less_fifth_to_seventh': c8, 'mean_of_eight': m8,
       'chance': {'fourth_sd': float(g4.std()), 'fourth_as_high': int((g4 >= c4).sum()), 'eighth_sd': float(g8.std()), 'eighth_as_high': int((g8 >= c8).sum()), 'orders': 4000, 'mean_sd': float(gm.std()), 'mean_centre': float(gm.mean()), 'mean_as_high': int((gm >= m8).sum()), 'moves': 2000}}
# by the place in the cycle of four years, for the eye: r(4) for pairs of leap years, of years after a leap year, and so on
by = {}
for c in range(4):
    a, b = [], []
    for y in YEARS:
        if y % 4 == c and y + 4 in D:
            for d in D[y]:
                if d in D[y + 4]: a.append(D[y][d]); b.append(D[y + 4][d])
    by[c] = (float(np.corrcoef(a, b)[0, 1]), len(a))
print('at four years apart, by the year\'s place in the cycle (year modulo 4 = 0 is a leap year): ' + '; '.join('%d: r %+.3f on %d' % (c, by[c][0], by[c][1]) for c in range(4))); out['fourth_by_place'] = {str(c): by[c] for c in by}

# the sawtooth of an equation taken at a whole degree, on the two years read whole
out['sawtooth'] = {}
for y, ef in ((1498, 'errors.json'), (1493, 'second-year/errors.json')):
    E = json.load(open(R + ef)); fit = json.load(open(R + 'sun-circle/fit-%d.json' % y))['equal days']; rows = [x for x in E['rows'] if x['whole'] and not x['flagged']]; j0 = jdn(y, 1, 1)
    t = np.array([jdn(y, x['month'], x['day']) - j0 for x in rows], float); book = np.array([x['book_sun'] for x in rows]); L = fit['L0'] + fit['n'] * t; al = (L - fit['far_point']) % 360.0; e = fit['e']
    q = lambda a: -np.degrees(np.arctan2(e * np.sin(np.radians(a)), 1 + e * np.cos(np.radians(a)))); res = 60.0 * ((book - (L + q(al)) + 180.0) % 360.0 - 180.0)
    slope = 60.0 * (q(al + 0.5) - q(al - 0.5)); frac = al % 1.0; x1 = (frac - 0.5) * slope; x2 = (np.round(al) - al) * slope
    b1 = float(x1 @ res / (x1 @ x1)); b2 = float(x2 @ res / (x2 @ x2)); se1 = float(np.sqrt(np.mean((res - b1 * x1) ** 2) / (x1 @ x1)))
    print('%d, %d days: the sawtooth as the sheet words it has the share b = %+.2f (give or take %.2f, days taken as independent); with the nearest whole degree %+.2f; the sawtooth itself would swing by up to %.2f minutes of arc' % (y, len(rows), b1, se1, b2, float(np.abs(x1).max())))
    out['sawtooth'][str(y)] = {'b': b1, 'se': se1, 'b_nearest': b2, 'swing': float(np.abs(x1).max())}
json.dump(out, open(sys.argv[1], 'w'), indent=1)
