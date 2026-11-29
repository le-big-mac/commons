"""Corollary R2: an upper bound for every decoration whose first layer is Lambda(P), from Proposition R, Theorem 1 of
the third text (7/6 on powers of 3) and the brief's bounds 1.248953 (every decoration) and 1.014671 (3 has no live level)."""
from fractions import Fraction as Fr
primes = [p for p in range(5, 200) if all(p % x for x in range(2, int(p ** 0.5) + 1))]
PS = [p for p in primes if p <= 23]
sig = sum(Fr(1, 4 ** (q - 2)) for q in PS) + Fr(16, 15) * Fr(1, 4 ** 27)       # upper bound of sigma over all primes
P0 = Fr(1)
for q in PS:
    P0 *= 1 - Fr(1, 2 ** (q - 2))
P0low = P0 * (1 - Fr(4, 3) * Fr(1, 2 ** 27))                                     # lower bound of P(N empty), all primes
A, B = Fr(1248953, 10 ** 6), Fr(1014671, 10 ** 6)
U = Fr(3, 4) + Fr(5, 8) * sig + P0 * (Fr(7, 24) + Fr(1, 8)) + (1 - P0low) * (A / 4 + B / 8)
print("P(N empty) for the primes <= 23:", float(P0), " lower bound for all primes:", float(P0low))
print("upper bound U =", float(U))
# one prime only: P = {5}
U5 = Fr(3, 4) + Fr(5, 8) * Fr(1, 64) + Fr(7, 8) * (Fr(7, 24) + Fr(1, 8)) + Fr(1, 8) * (A / 4 + B / 8)
print("the same for P = {5}:", float(U5))

# with 1.248953 alone (also for the moduli prime to 3)
U2 = Fr(3, 4) + Fr(5, 8) * sig + P0 * (Fr(7, 24) + Fr(1, 8)) + (1 - P0low) * (Fr(3, 8) * A)
print("upper bound with 1.248953 alone:", float(U2))

# A heuristic bracket for the conjecture (NOT a theorem): the recursion of Theorem G with H(N) replaced by
# prod_{q in N} (1 + kappa_q), the conjectured supremum of K_same on moduli prime to 3 with the primes of N.
import itertools
pi = lambda q: Fr(1, 2 ** (q - 2))
kap = lambda q: 2 * Fr(1, 4 ** (q - 1)) / (1 - Fr(1, 2 ** (q - 1)))
sg = lambda S: sum((Fr(1, 4 ** (q - 2)) for q in S), Fr(0))
X = {}
for r in range(len(PS) + 1):
    for S in itertools.combinations(PS, r):
        S = frozenset(S)
        Sl = sorted(S)
        ex = ey = Fr(0)
        pfull = Fr(1)
        for q in Sl:
            pfull *= pi(q)
        for rr in range(len(Sl) + 1):
            for N in itertools.combinations(Sl, rr):
                N = frozenset(N)
                pr = Fr(1)
                for q in Sl:
                    pr *= pi(q) if q in N else 1 - pi(q)
                y = Fr(1)
                for q in N:
                    y *= 1 + kap(q)
                ey += pr * y
                if N != S:
                    ex += pr * X[N]
        X[S] = (Fr(3, 4) + Fr(5, 8) * sg(S) + ex / 4 + ey / 8) / (1 - pfull / 4)
print("heuristic upper end (primes <= 23):", float(X[frozenset(PS)]), " for {5}:", float(X[frozenset([5])]))
