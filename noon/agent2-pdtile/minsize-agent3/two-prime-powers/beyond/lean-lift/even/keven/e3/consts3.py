"""Hybrid with all primes up to Q: the form of G for the first n levels (all primes <= Q), then the chain of 3 side by
side with chains of pairs for 5, 7, 11 only (nothing for the larger primes below level n).  Exact fractions; limits
of the depths of the chains.  Compared with sup G (primes <= Q, and its upper bound with the tail)."""
import sys, itertools
from fractions import Fraction as Fr
import mpmath as mp
mp.mp.dps = 40
Q = int(sys.argv[1]) if len(sys.argv) > 1 else 23
PS = [p for p in range(5, Q + 1) if all(p % x for x in range(2, int(p ** 0.5) + 1))]
nxt = [p for p in range(Q + 1, 200) if all(p % x for x in range(2, int(p ** 0.5) + 1))][0]
sig = lambda S: sum((Fr(1, 4 ** (q - 2)) for q in S), Fr(0))
pi = lambda q: Fr(1, 2 ** (q - 2))
kap = lambda q: 2 * Fr(1, 4 ** (q - 1)) / (1 - Fr(1, 2 ** (q - 1)))
subsets = [frozenset(S) for r in range(len(PS) + 1) for S in itertools.combinations(PS, r)]
f = lambda x: mp.nstr(mp.mpf(x.numerator) / x.denominator, 24)


def step(K, H):
    K2, H2 = {}, {}
    for S in subsets:
        Sl = sorted(S)
        ek = eh = Fr(0)
        for r in range(len(Sl) + 1):
            for N in itertools.combinations(Sl, r):
                N = frozenset(N)
                pr = Fr(1)
                for q in Sl:
                    pr *= pi(q) if q in N else 1 - pi(q)
                ek += pr * K[N]
                eh += pr * H[N]
        K2[S] = Fr(3, 4) + Fr(5, 8) * sig(S) + ek / 4 + eh / 8
        H2[S] = Fr(5, 8) + sig(S) / 2 + Fr(3, 8) * eh
    return K2, H2


# sup G by iterating the step from K = H = 1 (increasing); 60 steps leave an error below (3/8)^60
K = {S: Fr(1) for S in subsets}
H = {S: Fr(1) for S in subsets}
K0, H0 = {}, {}
for S in subsets:
    p = Fr(1)
    for q in S:
        if q <= 11:
            p *= 1 + kap(q)
    K0[S], H0[S] = Fr(7, 6) * p, p
full = frozenset(PS)
Kh, Hh = K0, H0
print(f"primes <= {Q}; hybrid of n levels:")
print(f"   n=0: {f(Kh[full])}")
best = None
for n in range(1, 9):
    Kh, Hh = step(Kh, Hh)
    print(f"   n={n}: {f(Kh[full])}")
    if best is None or Kh[full] > best[1]:
        best = (n, Kh[full])
print(f"best n = {best[0]}: {f(best[1])}")
print(f"   = {best[1].numerator} / {best[1].denominator}" if best[1].denominator < 10 ** 80 else "   (denominator beyond 10^80)")
