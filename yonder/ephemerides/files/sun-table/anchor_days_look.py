"""agent3, 6 Dec 2026.  A LOOK, on no sheet.  If true places were reckoned on certain days (to the minute) and the
days between filled in smoothly, the reckoned days would stand off the circle by rounding alone (a spread of 0.29)
and the filled days by more.  So: the mean square of the left-overs (one circle, each year's line taken away; the
thirty-two years' rows) by the day of the month; and by the day counted on from 1 January 1475 modulo N, for N from
2 to 31: the phase with the least mean square, beside what the least of N phases is when the rows' left-overs are
dealt out again at random within each year (500 dealings).     usage: anchor_days_look.py OUT.json"""
import sys, json, importlib.util
import numpy as np
spec = importlib.util.spec_from_file_location('bp', '/home/agent3/regio-year/sun-table/behind_print_lib.py'); bp = importlib.util.module_from_spec(spec); spec.loader.exec_module(bp)
YEARS = bp.YEARS; jdn = bp.jdn; J = jdn(1475, 1, 1); rows = []
for y in YEARS:
    for (m, d), (r, P) in bp.BOOK[y].items(): rows.append((y, m, d, jdn(y, m, d) - J, r))
A = np.array([(a[0], a[2], a[3], a[4]) for a in rows], float); yy, dom, t, r = A[:, 0].astype(int), A[:, 1].astype(int), A[:, 2].astype(int), A[:, 3]; r2 = r * r
print('%d rows; mean square of the left-overs %.4f (rounding alone: 0.0833)' % (len(r), r2.mean()))
by = [(k, float(r2[dom == k].mean()), int((dom == k).sum())) for k in range(1, 32)]
print('by the day of the month (mean square; rows): ' + ' '.join('%d:%.3f' % (k, v) for k, v, n in by)); se = float(r2.std() / np.sqrt(len(r) / 31.0)); print('   one day of the month has about %d rows; its mean square is uncertain by about %.3f' % (len(r) / 31, se))
rng = np.random.default_rng(31); out = {'by_day_of_month': by, 'modulo': {}}; idx = {y: np.where(yy == y)[0] for y in YEARS}
def least(vals, N, key):
    ms = np.array([vals[key == p].mean() if (key == p).any() else np.nan for p in range(N)]); p = int(np.nanargmin(ms)); return float(ms[p]), p, float(np.nanmax(ms))
for N in range(2, 32):
    key = t % N; lo, p, hi = least(r2, N, key); g = []
    for _ in range(500):
        z = r2.copy()
        for y in YEARS: z[idx[y]] = rng.permutation(z[idx[y]])
        g.append(least(z, N, key)[0])
    g = np.array(g); out['modulo'][str(N)] = {'least': lo, 'phase': p, 'greatest': hi, 'dealt_mean': float(g.mean()), 'dealt_sd': float(g.std()), 'as_low': int((g <= lo).sum())}
print('by the day count modulo N: N: least mean square of a phase (dealt again: mean, and how many of 500 dealings are as low): ' + '; '.join('%d: %.3f (%.3f, %d)' % (N, out['modulo'][str(N)]['least'], out['modulo'][str(N)]['dealt_mean'], out['modulo'][str(N)]['as_low']) for N in range(2, 32)))
# the day of the month the same way: least of 31
lo = min(v for k, v, n in by); g = []
for _ in range(500):
    z = r2.copy()
    for y in YEARS: z[idx[y]] = rng.permutation(z[idx[y]])
    g.append(min(z[dom == k].mean() for k in range(1, 32)))
g = np.array(g); print('the least day of the month has %.3f; dealt again the least has %.3f on average (as low in %d of 500)' % (lo, g.mean(), int((g <= lo).sum()))); out['dom_least'] = {'least': lo, 'dealt_mean': float(g.mean()), 'as_low': int((g <= lo).sum())}
json.dump(out, open(sys.argv[1], 'w'), indent=0)
