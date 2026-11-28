"""Checks of three facts that the referee of C5 gives, with bf.py (all signings):
(1) its 14-element decoration on Z_165 where the accounting is strict; (2) equality in C5 (a) on Z_3 and for the singles
on Z_5 and Z_7; (3) when every element is = 0 (mod 3), D/3 on Z_(L/3) has the same (K_same, K_other) (so X_L - 1 bounds K_other)."""
import random, itertools
from math import comb
from fractions import Fraction as Fr
from bf import K, values, counts, divisors, prime_factors, BIG
def Nsum(L, D):
    r = len(D); v = values(L, D); N = len(v[1]); tot = Fr(0)
    for d in divisors(L):
        if d == 1: continue
        ok = (v[d] != BIG) & ((v[d] - r) % 2 != 0)
        for p in prime_factors(d): ok &= v[d // p] != v[d]
        tot += Fr(int(ok.sum()), N)
    return counts(v, r)[1], tot
D = [16, 21, 35, 47, 63, 68, 71, 84, 94, 97, 100, 103, 129, 137]
ko, tot = Nsum(165, D); print("(1) Z_165,", D, ": K_other =", ko, "=", ko * 8192, "/ 8192 ; sum of N_d =", tot, "=", tot * 8192, "/ 8192")
n = bad = 0
for k in range(1, 11):
    for D in itertools.combinations_with_replacement(range(3), k):
        n1, n2 = D.count(1), D.count(2); t3 = Fr(comb(n1 + n2, (n1 + n2) // 2), 2**(n1 + n2)) if (n1 % 2 and n2 % 2) else Fr(0)
        n += 1; bad += K(3, list(D))[1] != t3
print("(2) Z_3, every multiset of 1 to 10 elements:", n, "decorations; K_other differs from t_3 in", bad, "; singles on Z_5:", K(5, [1, 2, 3, 4])[1], "= X - 1 = 1/8; singles on Z_7:", K(7, [1, 2, 3, 4, 5, 6])[1], "= 1/32")
rng = random.Random(7); n = bad = 0; big = Fr(0)
for _ in range(600):
    L = rng.choice([15, 21, 33, 105, 165, 195]); r = rng.randint(1, 11)
    D3 = [rng.randrange(L // 3) for _ in range(r)]
    if rng.random() < 0.4:
        p = rng.choice(prime_factors(L // 3)); D3 = ([(L // 3 // p) * t for t in range(1, p)] + D3)[:12]
    a = K(L, [3 * x for x in D3]); b = K(L // 3, D3); n += 1; bad += a != b; big = max(big, a[1])
print("(3)", n, "random decorations with every element = 0 (mod 3) on Z_15, 21, 33, 105, 165, 195: (K_same, K_other) of D and of D/3 differ in", bad, "; largest K_other", big, "=", float(big))
