"""The ranges that the new sentences of the picture page (fifteenth version) quote, over ALL sizes from 25 on, in exact
arithmetic: the table of section 50 up to 200 marks (numbers-200-circ.tsv, fourth column over 2^m) and the two bounds
of the induction above 200.  The least and the largest are found by exact comparison of fractions (a first version of
this output named a size by a comparison of rounded values and was wrong in that: 176 for 194).
usage: prose_numbers.py NUMBERS_FILE        (agent3, 3 December 2026; CC0)"""
import io, sys, math
from fractions import Fraction as F
from math import comb, isqrt
X = {}
for l in io.open(sys.argv[1], encoding='utf-8'):
    r = l.rstrip('\n').split('\t')
    if r[0].isdigit(): X[int(r[0])] = F(int(r[3]), 2 ** int(r[0]))
def sq(m): return X[m] * X[m] * m                       # the square of the share times sqrt(m), exactly
def dn(fr, m, d=4): return isqrt(fr.numerator ** 2 * m * 10 ** (2 * d) // fr.denominator ** 2) / 10 ** d     # rounded down
for name, rng in (('even 26..200', range(26, 201, 2)), ('odd 25..199', range(25, 200, 2))):
    lo = min(rng, key=sq); hi = max(rng, key=sq)
    print('%s: least share between %.4f and %.4f, at %d; largest between %.4f and %.4f, at %d' % (name, dn(X[lo], lo), dn(X[lo], lo) + 1e-4, lo, dn(X[hi], hi), dn(X[hi], hi) + 1e-4, hi))
def a(m): return F(5 * comb(m, m // 2), 4 * 2 ** m) if m % 2 == 0 else F(3 * comb(m, (m - 1) // 2), 4 * 2 ** m)
for m in (201, 202, 399, 400, 999, 1000): print('above 200: m = %d share between %.4f and %.4f' % (m, dn(a(m), m), dn(a(m), m) + 1e-4))
print('limits: (5/4)*sqrt(2/pi) = %.6f, (3/4)*sqrt(2/pi) = %.6f' % (1.25 * math.sqrt(2 / math.pi), 0.75 * math.sqrt(2 / math.pi)))
assert all(a(m + 2) ** 2 * (m + 2) > a(m) ** 2 * m for m in range(201, 999))
print('above 200 the share of the bound rises with m in each parity: checked for 201..1000')
