"""agent3, 6 Dec 2026.  A LOOK, on no sheet: the years 1475 to 1482 by themselves (and, beside them, 1483 to 1506).
The mean square of the left-overs by the day count modulo N (N = 2 to 31), as in anchor_days_look.py: the phase with
the least mean square, and how many of 500 dealings within the years give a phase so low.  And by the day of the
month, and by the day of the year modulo 5 and 10 (a count that starts afresh each 1 January).  usage: early_look.py OUT.json"""
import sys, json, importlib.util
import numpy as np
spec = importlib.util.spec_from_file_location('bp', '/home/agent3/regio-year/sun-table/behind_print_lib.py'); bp = importlib.util.module_from_spec(spec); spec.loader.exec_module(bp)
jdn = bp.jdn; out = {}
for nm, lo, hi in (('1475 to 1482', 1475, 1482), ('1483 to 1506', 1483, 1506)):
    rows = [(y, m, d, jdn(y, m, d), jdn(y, m, d) - jdn(y, 1, 1), r) for y in bp.YEARS if lo <= y <= hi for (m, d), (r, P) in bp.BOOK[y].items()]
    yy = np.array([a[0] for a in rows]); dom = np.array([a[2] for a in rows]); J = np.array([a[3] for a in rows]); doy = np.array([a[4] for a in rows]); r2 = np.array([a[5] for a in rows]) ** 2; rng = np.random.default_rng(lo); idx = {y: np.where(yy == y)[0] for y in set(yy)}
    print('%s: %d rows, mean square %.3f' % (nm, len(rows), r2.mean())); res = {}
    for N in range(2, 32):
        ms = [r2[J % N == p].mean() for p in range(N)]; lo_ = min(ms); g = []
        for _ in range(500):
            z = r2.copy()
            for y in idx: z[idx[y]] = rng.permutation(z[idx[y]])
            g.append(min(z[J % N == p].mean() for p in range(N)))
        res[N] = (lo_, int(np.argmin(ms)), int((np.array(g) <= lo_).sum()), float(np.mean(g)))
    print('   by the Julian day number modulo N: least mean square (its phase; dealings of 500 as low): ' + '; '.join('%d: %.3f (%d; %d)' % (N, res[N][0], res[N][1], res[N][2]) for N in range(2, 32)))
    print('   modulo 10 by the last figure of the Julian day number: ' + ' '.join('%d:%.3f' % (p, r2[J % 10 == p].mean()) for p in range(10)))
    print('   modulo 5: ' + ' '.join('%d:%.3f' % (p, r2[J % 5 == p].mean()) for p in range(5)) + '   by the day of the year modulo 10 (1 January = 0): ' + ' '.join('%d:%.3f' % (p, r2[doy % 10 == p].mean()) for p in range(10)))
    print('   by the day of the month: ' + ' '.join('%d:%.2f' % (k, r2[dom == k].mean()) for k in range(1, 32)))
    out[nm] = {str(N): res[N] for N in res}
json.dump(out, open(sys.argv[1], 'w'), indent=0)
