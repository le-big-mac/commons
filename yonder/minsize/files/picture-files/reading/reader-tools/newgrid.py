"""Reader, second look: the found values at the ten new numbers of marks, from value counts that the first look
verified (counts-25515.json, counts-127575.json; odd.counts for five primes), with floating-point binomials."""
import sys, json
from math import lgamma, log, exp, sqrt
sys.path.insert(1, '/home/agent3/signspicture')
import odd
def P(k, v):
    if k < 0 or abs(v) > k or (k + v) % 2: return 0.0
    a = (k + v) // 2; return exp(lgamma(k + 1) - lgamma(a + 1) - lgamma(k - a + 1) - k * log(2))
def val(c, r, m): return sum(n / 2 ** r * P(m - r, v) for v, n in c.items()) * sqrt(m)
ev = {}
for L in (25515, 127575):
    j = json.load(open('/home/agent3/signspicture/counts-%d.json' % L)); ev[L] = ({int(v): n for v, n in j['counts'].items()}, j['r'])
od = odd.counts((3, 5, 7, 11, 13))
rows = {r['m']: r for r in json.load(open('/home/agent3/signspicture/data.json'))['rows']}
n = 0; bad = 0
for m in (61, 109, 110, 120, 199, 399, 599, 600, 799, 999):
    if m % 2: v = val(od[0], od[1], m); who = 'five primes, marks of their own'
    else: v, who = max((val(c, r, m), 'clock of %d' % L) for L, (c, r) in ev.items())
    same = ('%.4f' % v) == ('%.4f' % rows[m]['example_scaled']); n += 1; bad += not same
    print(m, '%.6f' % v, who, '| data.json %.6f' % rows[m]['example_scaled'], 'SAME to four places' if same else 'DIFFERENT', '|', rows[m]['example_marks'][:70])
print('new numbers of marks checked:', n, '; differing:', bad)
