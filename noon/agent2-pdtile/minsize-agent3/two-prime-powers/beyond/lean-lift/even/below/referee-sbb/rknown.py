# Referee: my even numbers 2*floor(tau*(m) 2^(m-1)) against what is known from below and against the other numbers.
import json, re
from fractions import Fraction as Fr
from math import comb
import rlib as L

def even_number(m):
    ts = L.tau_star(m)[0]
    x = ts * 2 ** (m - 1)
    return 2 * (x.numerator // x.denominator), ts

# exact NP(r), r = 10..24, read from the table of J's test 4
np_line = [l for l in open('../j/result.final.md') if l.startswith('| NP(r) |')]
assert len(np_line) == 1
NP = [int(x) for x in np_line[0].strip().strip('|').split('|')[1:]]
r_line = [l for l in open('../j/result.final.md') if l.startswith('| r | 10 |')]
assert len(r_line) == 1
RS = [int(x) for x in r_line[0].strip().strip('|').split('|')[1:]]
assert RS == list(range(10, 25, 2)) and len(NP) == 8
print('exact NP(r) from the table of J (its test 4):', dict(zip(RS, NP)))
qs = []
for r, v in zip(RS, NP):
    e, ts = even_number(r)
    assert e >= v, (r, e, v)
    qs.append(e / v)
    print('   r = %d: my even number %d, NP(r) = %d, quotient %.3f; tau(r) 2^r = %.1f' % (r, e, v, e / v, float(L.tau(r)[0] * 2 ** r)))
print('never below (asserted); quotients from %.3f to %.3f' % (min(qs), max(qs)))

best = json.load(open('../search/best.json'))
rows = sorted((v['m'], v['family'], v['count']) for v in best.values())
print('best.json: %d entries, sizes %s' % (len(rows), sorted(set(r[0] for r in rows))))
qmin = None
for m, fam, cnt in rows:
    e, ts = even_number(m)
    assert e >= cnt, (m, fam, e, cnt)
    q = e / cnt
    if qmin is None or q < qmin[0]:
        qmin = (q, m, fam)
    S1 = min(Fr(34766, 10 ** 7) * 2 ** m, Fr(7, 200) * comb(m, m // 2))
    print('   m = %d %s: count %d, my even number %d, quotient %.3f; count/min(0.0034766 2^m, 0.035 C) = %.4f' % (m, fam, cnt, e, q, float(cnt / S1)))
print('never below a count of best.json (asserted); smallest quotient %.3f at m = %d (%s)' % qmin)

# the table of the search report (its part 1)
txt = open('../report-search.md').read().split('\n')
tab = []
for l in txt:
    f = [x.strip() for x in l.strip().strip('|').split('|')]
    if len(f) == 12 and f[0].isdigit() and f[1] in ('A', 'B'):
        tab.append((int(f[0]), f[1], int(f[2])))
print('rows of the table of the search report (m, family, count):', len(tab))
for m, fam, cnt in tab:
    assert even_number(m)[0] >= cnt
    assert best['%d %s' % (m, fam)]['count'] == cnt
print('   each is the count of best.json for its key, and my even number is never below (asserted)')
print('   largest count at each size:', {m: max(c for mm, f, c in tab if mm == m) for m in sorted(set(t[0] for t in tab))})

# the other author's two numbers and J's
for m, other in ((26, 145308), (40, 1747025862)):
    e, ts = even_number(m)
    low = max(c for mm, f, c in rows if mm == m)
    J = 2 * ((Fr(46355, 10 ** 7) * 2 ** (m - 1)).numerator // (Fr(46355, 10 ** 7) * 2 ** (m - 1)).denominator)
    print('m = %d: count from below %d <= other author %d: %s; other author <= mine (%d): %s; J: %d; quotients other/count %.4f, mine/other %.3f, mine/J %.4f' % (
        m, low, other, low <= other, e, other <= e, J, other / low, e / other, e / J))
