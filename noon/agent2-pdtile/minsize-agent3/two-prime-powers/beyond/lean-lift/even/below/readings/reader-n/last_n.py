"""Reader of numbers: last small numbers: calibration of the 262 rows; the room under 5/4 in the table; the bound at 202."""
import io, os, re
from math import comb, isqrt, sqrt, pi
from fractions import Fraction as F
B = '/home/agent3/lean/lift-check/even/below/'
rows = []
for nm in sorted(f for f in os.listdir(B) if f.startswith('score-') and f.endswith('.md') and not f.startswith('score-readers')):
    for l in io.open(B + nm, encoding='utf-8'):
        if not re.match(r'^\| \d+[a-z]? \|', l): continue
        m = re.search(r'\| (0\.\d+|1\.0|0|1) \| (yes|no)\b', l)
        assert m, (nm, l[:80])
        rows.append((nm, float(m.group(1)), 1 if m.group(2) == 'yes' else 0))
print('rows:', len(rows), ' wrong side:', sum(1 for _, o, y in rows if (o < 0.5 and y) or (o > 0.5 and not y)), ' at even odds:', sum(1 for _, o, y in rows if o == 0.5))
print('Brier over all rows: %.3f' % (sum((o - y) ** 2 for _, o, y in rows) / len(rows)))
for lo, hi in ((0, 0.25), (0.25, 0.5), (0.5, 0.5001), (0.5001, 0.75), (0.75, 0.9), (0.9, 1.01), (0.5001, 0.9), (0.5001, 1.01), (0, 0.5)):
    rr = [(o, y) for _, o, y in rows if lo <= o < hi]
    print('   odds in [%.2f, %.2f): %3d rows, came %3d (%.3f), mean odds %.3f' % (lo, hi, len(rr), sum(y for _, y in rr), sum(y for _, y in rr) / len(rr), sum(o for o, _ in rr) / len(rr)))
X = {}
for l in io.open(B + 't200/numbers-200-circ.tsv', encoding='utf-8'):
    r = l.rstrip('\n').split('\t')
    if r[0].isdigit(): X[int(r[0])] = int(r[3])
Z = lambda m: comb(m, m // 2)
r40 = F(X[40], Z(40)); print('X(40)/Z(40) = %.7f ; room under 5/4: %.7f of Z(40); 0.010510/room = %.1f' % (float(r40), float(F(5, 4) - r40), 0.010510 / float(F(5, 4) - r40)))
print('X(200)/Z(200) = %.6f ; share at 200 = %.6f' % (X[200] / Z(200), X[200] * sqrt(200) / 2 ** 200))
for m in (202, 400, 602, 1000): print('   (5/4)*c_m*sqrt(m) at %d: %.6f' % (m, 1.25 * Z(m) * sqrt(m) / 2 ** m))
print('1.2392*sqrt(2/pi) = %.6f ; 1.2492*sqrt(2/pi) = %.6f ; (5/4)*sqrt(2/pi) = %.7f' % (1.2392 * sqrt(2 / pi), 1.2492 * sqrt(2 / pi), 1.25 * sqrt(2 / pi)))
print('K_even ends times sqrt(2/pi): 1.1774991551864 -> %.5f ; 1.182175 -> %.5f' % (1.1774991551864 * sqrt(2 / pi), 1.182175 * sqrt(2 / pi)))
print('minutes: 00:28 to 01:32 =', (1 * 60 + 32) - 28, '; 00:28 to 01:34 =', (1 * 60 + 34) - 28, '; 18:45 to 03:47 next day =', (24 * 60 + 3 * 60 + 47) - (18 * 60 + 45), 'minutes')
