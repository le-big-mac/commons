"""agent3, 6 Dec 2026.  A LOOK after the third sheet (on no sheet): what makes v so large?  For every row of the
thirty-two years: its left-over (one circle, the year's line taken away) less the median of the left-overs of the
four nearest read days of the same year (two before, two after).  A row that stands a minute or more from its
neighbours is a single cell that is off (a reader's slip, a misprint, or a slip of the reckoner in one day).  Then
v(k) as in behind_print.py with such rows left out, and the left-overs' spread by year.   usage: tails_look.py OUT.json"""
import sys, json, importlib.util
import numpy as np
spec = importlib.util.spec_from_file_location('bp', '/home/agent3/regio-year/sun-table/behind_print_lib.py'); bp = importlib.util.module_from_spec(spec); spec.loader.exec_module(bp)
YEARS = bp.YEARS; jdn = bp.jdn; out = {}; CLEAN = {}; tot = 0; off = {1.0: 0, 1.5: 0, 2.0: 0}; lone = []
for y in YEARS:
    D = bp.BOOK[y]; ks = sorted(D, key=lambda d: jdn(y, d[0], d[1])); r = np.array([D[d][0] for d in ks]); keep = {}
    for i, d in enumerate(ks):
        nb = [r[j] for j in (i - 2, i - 1, i + 1, i + 2) if 0 <= j < len(ks)]; dev = r[i] - float(np.median(nb)); tot += 1
        for c in off: off[c] += abs(dev) >= c
        if abs(dev) >= 1.0: lone.append((y, d[0], d[1], round(float(r[i]), 2), round(dev, 2)))
        else: keep[d] = D[d]
    CLEAN[y] = keep
print('%d rows; standing off the median of their four neighbours by 1.0, 1.5, 2.0 minutes of arc or more: %d, %d, %d' % (tot, off[1.0], off[1.5], off[2.0]))
by = {}
for y, m, d, r, dev in lone: by[y] = by.get(y, 0) + 1
print('such rows (1.0 or more) by year: ' + ' '.join('%d:%d' % (y, by.get(y, 0)) for y in YEARS))
V0 = {k: bp.v_of(bp.BOOK, k)[0] for k in range(1, 21)}; V1 = {k: bp.v_of(CLEAN, k)[0] for k in range(1, 21)}
print('v(k) with all rows:      ' + ' '.join('%.3f' % V0[k] for k in range(1, 21))); print('v(k) without such rows:  ' + ' '.join('%.3f' % V1[k] for k in range(1, 21)))
m = lambda V, ks: float(np.mean([V[k] for k in ks])); print('means, all rows: 1-4 %.3f, 7-8 %.3f, 13-20 %.3f; without such rows: 1-4 %.3f, 7-8 %.3f, 13-20 %.3f' % (m(V0, (1, 2, 3, 4)), m(V0, (7, 8)), m(V0, range(13, 21)), m(V1, (1, 2, 3, 4)), m(V1, (7, 8)), m(V1, range(13, 21))))
sp = {y: float(np.std([v[0] for v in bp.BOOK[y].values()])) for y in YEARS}; print('spread of the left-overs by year (rounding alone makes 0.29): ' + ' '.join('%d:%.2f' % (y, sp[y]) for y in YEARS))
json.dump({'rows': tot, 'off': {str(c): int(n) for c, n in off.items()}, 'lone': lone, 'v_all': V0, 'v_clean': V1, 'spread_by_year': sp}, open(sys.argv[1], 'w'), indent=0)
