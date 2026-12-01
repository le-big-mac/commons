"""other-ways.py PRODUCT -- does "four windows of five years show no fall, no window of ten" hang on my way of taking the seasons out?
A look made after the page was built.  The same count, the seasons taken out in six ways:
  A  the page's: level, trend and two harmonics fitted in each window by itself
  B  one harmonic only, in each window
  C  three harmonics, in each window
  D  the seasons from the whole record (two harmonics, with the whole record's own trend), taken off; then a straight line in each window
  E  the mean of each calendar month over the whole record, after the whole record's straight trend is taken off, taken off;
     then a straight line in each window
  F  as E with the means of four seasons (January to March, ...), the way Bates and others (2014) describe
  G  no seasons taken out at all: a straight line through the window's raw values
Prints, for each way, the windows of five years with no fall, and how many of ten and of twenty."""
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import load
t, d = load(sys.argv[1]); ok = ~np.isnan(d['pHcalc_insitu']); t = t[ok]; y = d['pHcalc_insitu'][ok]
def harm(tt, k):
    cols = [np.ones_like(tt), tt - 2000.0]
    for j in range(1, k + 1): cols += [np.cos(2 * np.pi * j * tt), np.sin(2 * np.pi * j * tt)]
    return np.stack(cols, axis=1)
def trend_h(tt, yy, k): return np.linalg.lstsq(harm(tt, k), yy, rcond=None)[0][1]
def line(tt, yy): return np.polyfit(tt - 2000.0, yy, 1)[0]
b = np.linalg.lstsq(harm(t, 2), y, rcond=None)[0]; yD = y - harm(t, 2)[:, 2:] @ b[2:]
det = y - np.polyval(np.polyfit(t - 2000.0, y, 1), t - 2000.0); month = np.minimum((np.mod(t, 1) * 12).astype(int), 11)
yE = y - np.array([det[month == m].mean() for m in range(12)])[month]
yF = y - np.array([det[month // 3 == q].mean() for q in range(4)])[month // 3]
WAYS = [('A', lambda m: trend_h(t[m], y[m], 2)), ('B', lambda m: trend_h(t[m], y[m], 1)), ('C', lambda m: trend_h(t[m], y[m], 3)),
        ('D', lambda m: line(t[m], yD[m])), ('E', lambda m: line(t[m], yE[m])), ('F', lambda m: line(t[m], yF[m])), ('G', lambda m: line(t[m], y[m]))]
for name, f in WAYS:
    out = {}
    for N in (5, 10, 20):
        tr = {a: f((t >= a) & (t < a + N)) for a in range(1989, 2026 - N)}
        out[N] = (sorted(a for a in tr if tr[a] >= 0), len(tr), min(tr.values()), max(tr.values()))
    print('%s  five years: %d of %d with no fall (%s), trend from %+.5f to %+.5f;  ten: %d of %d (largest %+.5f);  twenty: %d of %d' % (
        name, len(out[5][0]), out[5][1], ', '.join(map(str, out[5][0])), out[5][2], out[5][3], len(out[10][0]), out[10][1], out[10][3], len(out[20][0]), out[20][1]))
# and the windows moved: beginning on 1 July instead of 1 January, the page's way
for N in (5, 10):
    tr = {a: trend_h(t[(t >= a + 0.5) & (t < a + 0.5 + N)], y[(t >= a + 0.5) & (t < a + 0.5 + N)], 2) for a in range(1989, 2025 - N + 1) if a + 0.5 + N <= 2025.01}
    print('windows of %d years beginning on 1 July (the page\'s way): %d of %d with no fall (%s)' % (N, sum(1 for v in tr.values() if v >= 0), len(tr), ', '.join(str(a) for a in sorted(tr) if tr[a] >= 0)))
