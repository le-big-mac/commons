# A visitor's sums on the table as printed on the page (not a check of the mathematics).
from fractions import Fraction as F
import math, re, sys
rows = []
for line in open(sys.argv[1], encoding='utf-8'):
    m = re.match(r'^(\d+)\t([\d,]+) in ([\d,]+)\t([\d,]+) in ([\d,]+)\s*$', line)
    if m:
        g = [int(x.replace(',', '')) for x in m.groups()]
        rows.append((g[0], F(g[1], g[2]), F(g[3], g[4])))
print('rows read:', len(rows))
ok = 0
for n, fail_odd, good_all in rows:
    rel = (1 - 2 * fail_odd == good_all)
    ok += rel
    print(n, 'fail(odd)=%s=%.4f' % (fail_odd, fail_odd), 'good(all)=%s=%.4f' % (good_all, good_all),
          '1-2*left==right:', rel,
          'good(all)<1/2:', good_all < F(1, 2),
          'fail(odd)*sqrt(marks)=%.4f' % (float(fail_odd) * math.sqrt(n)),
          '3.12/sqrt=%.3f' % (3.12 / math.sqrt(n)))
print('relation holds on', ok, 'of', len(rows), 'rows')
print('rows where least good share on all clocks is under a half:', [n for n, a, b in rows if b < F(1, 2)])
print('rows where it is exactly a half:', [n for n, a, b in rows if b == F(1, 2)])
print('3.12/sqrt(100)=%.4f 3.12/sqrt(10000)=%.4f 12/sqrt(144)=%.4f 12/sqrt(145)=%.4f' % (3.12/10, 3.12/100, 12/12, 12/math.sqrt(145)))
