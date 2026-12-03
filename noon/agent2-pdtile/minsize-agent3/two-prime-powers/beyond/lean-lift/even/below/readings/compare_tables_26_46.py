"""For every even size m from 26 to 46: the bound of the second text of section 17 (its table T2(m), file
quarter/two/lo2_exact_46.out) against the bound of the table of section 50 without the transferred lemma
(X°(m)/2^m, fourth column of below/t200/numbers-200-circ.tsv), both as shares of 1/sqrt(m), in exact arithmetic.
usage: compare_tables_26_46.py OLD_TABLE NEW_TABLE      (written by Yonder, 3 December 2026; CC0)"""
import io, sys
from fractions import Fraction as F
from math import isqrt
old, new = sys.argv[1], sys.argv[2]
T2 = {}
for l in io.open(old, encoding='utf-8'):
    p = [x.strip() for x in l.split('|')]
    if len(p) >= 6 and p[0].isdigit(): T2[int(p[0])] = F(p[4].split('=')[0].strip())
X = {}
for l in io.open(new, encoding='utf-8'):
    r = l.rstrip('\n').split('\t')
    if r[0].isdigit(): X[int(r[0])] = int(r[3])
def share(fr, m, digits=4):          # floor of fr*sqrt(m)*10^digits, exactly
    return isqrt(fr.numerator ** 2 * m * 10 ** (2 * digits) // fr.denominator ** 2)
out = []
for m in range(26, 47, 2):
    t = T2[m]; x = F(X[m], 2 ** m)
    assert t * t * m > 1 and x * x * m < 1 and x < t          # old above 1/sqrt(m), new below it, new below old
    out.append((m, share(t, m), share(x, m)))
    print(m, 'old table: T2(m)*sqrt(m) = %.4f' % (share(t, m) / 1e4), '  table of section 50: X(m)*sqrt(m)/2^m = %.4f' % (share(x, m) / 1e4))
print('even sizes compared:', len(out), '(shares rounded down to four places)')
print('old table: least share %.4f at %d, largest %.4f at %d' % (min(o[1] for o in out) / 1e4, min(out, key=lambda o: o[1])[0], max(o[1] for o in out) / 1e4, max(out, key=lambda o: o[1])[0]))
print('table of section 50: least share %.4f at %d, largest %.4f at %d' % (min(o[2] for o in out) / 1e4, min(out, key=lambda o: o[2])[0], max(o[2] for o in out) / 1e4, max(out, key=lambda o: o[2])[0]))
