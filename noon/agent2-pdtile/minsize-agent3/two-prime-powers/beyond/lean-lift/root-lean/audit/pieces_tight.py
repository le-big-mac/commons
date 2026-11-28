# How tight is card_badSet_pieces as m grows?  For every multiset of Z_D (D = p^i d small) with the level i live:
# the quotient  b * 2^(N-2) / (C(s*, s*/2) * 2^(m-s*)),  s* = ceil(m/N), largest value for each s*, and where it is 1.
# usage: pieces_tight.py seconds
import sys, time, itertools
from fractions import Fraction
from math import comb
from core import *

T = float(sys.argv[1]); t0 = time.time()
best = {}
eq_by_s = {}
ncase = 0
fails = 0
for (p, i, d, mmax) in [(2, 1, 1, 16), (3, 1, 1, 14), (2, 2, 1, 13), (5, 1, 1, 12), (2, 1, 3, 11), (3, 1, 2, 11), (3, 2, 1, 10), (2, 3, 1, 10)]:
    D = p ** i * d
    for m in range(p, mmax + 1):
        if time.time() - t0 > T:
            break
        for e in itertools.combinations_with_replacement(range(D), m):
            if not live(e, p, i):
                continue
            ncase += 1
            K = len(set(x % p ** (i - 1) for x in e))
            N = K + p - 1
            b = int(bad_mask(list(e), D).sum())
            s = -(-m // N)
            r = Fraction(b * 2 ** (N - 2), comb(s, s // 2) * 2 ** (m - s))
            if r > 1:
                fails += 1
                print("FAIL", e, p, i, d)
            if r == 1:
                eq_by_s[s] = eq_by_s.get(s, 0) + 1
            if r > best.get(s, (Fraction(-1),))[0]:
                best[s] = (r, e, p, i, d, b, N)
            if time.time() - t0 > T:
                break
print("live multisets tested:", ncase, "fails:", fails, "seconds", round(time.time() - t0, 1))
print("equality cases by s*:", dict(sorted(eq_by_s.items())))
print("largest quotient by s* (quotient; e; p; i; d; b; N):")
for s, v in sorted(best.items()):
    print("   s*", s, ":", v[0], "=", round(float(v[0]), 4), ";", v[1], "; p", v[2], "i", v[3], "d", v[4], "; b", v[5], "; N", v[6])
