# w24.py -- referee z20b.  Point F: a multiset B of twenty-four elements of the main row built from the text's Fact 8 (a):
# B = 3*C + {p, p, q, q} on Z_42525 = Z_(3^5 * 5^2 * 7), p = 1, q = 2 modulo 3, both in the class modulo 5 that 3*C misses.
# Counted exactly over all 2^24 signings: W = III(B) \ (F_0(B) u N'(B)), X_W = the number of the parts on C of signings of W.
import sys
import numpy as np
sys.path.insert(0, 'counts')
from zc20 import bad_at, divisors, popcount
from collections import Counter

C = [1717, 5654, 5654, 5879, 5879, 7503, 7503, 9020, 9420, 9550, 10203, 10203, 10360, 10507, 11980, 12127, 12422, 12790, 12822, 13462]
n = 3 * 14175
C3 = [3 * c for c in C]
miss = [r for r in range(5) if all(c % 5 != r for c in C3)]
assert len(miss) == 1
def crt(r243, r25, r7):
    for x in range(n):
        if x % 243 == r243 and x % 25 == r25 and x % 7 == r7: return x
p = crt(1, miss[0], 0); q = crt(2, miss[0] + 5, 3)       # two elements of the missing class modulo 5
B = C3 + [p, p, q, q]
print("B =", B, "on Z_%d" % n)
print("classes modulo 3:", sorted(Counter(b % 3 for b in B).values(), reverse=True), "; modulo 5:", sorted(Counter(b % 5 for b in B).values(), reverse=True),
      "; modulo 7:", sorted(Counter(b % 7 for b in B).values(), reverse=True), "; classes modulo 5 met by the class of twenty:", len(set(c % 5 for c in C3)))
m = 24
idx = np.arange(1 << m, dtype=np.int32)
sig = (2 * popcount(idx.astype(np.int64)) - m).astype(np.int8)
F0 = sig == 0
del sig
Np = np.zeros(1 << m, dtype=bool); III = np.zeros(1 << m, dtype=bool); II = np.zeros(1 << m, dtype=bool); Bad = np.zeros(1 << m, dtype=bool)
for d in divisors(n):
    b = bad_at(B, d, 12)
    Bad |= b
    if d % 3 != 0:
        if d > 1: Np |= b
        else: assert np.array_equal(b, F0)
    elif d % 9 == 0: III |= b
    else: II |= b
    del b
Np &= ~F0
W = III & ~F0 & ~Np
cparts = np.unique(idx[W] & ((1 << 20) - 1))
print("|W| =", int(W.sum()), "; X_W =", int(cparts.size), "; 4 * X_W =", 4 * int(cparts.size),
      "; |N'(B)| =", int(Np.sum()), "; |II \\ (F_0 u N')| =", int((II & ~F0 & ~Np & ~III).sum()), "(outside III too)",
      "; bad outside F_0:", int((Bad & ~F0).sum()), "; bad:", int(Bad.sum()))
