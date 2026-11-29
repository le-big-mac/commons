"""Checks made after the referee's report, with my own evaluator and recursions.
(A) its counterexample to the literal reading of the hybrid: Z_75, pairs at 1, 56, 27, 3, 54, 30, 60, 15, 45,
    against the same with 26 for 56.
(B) its example for section 7 (b): Lambda({7}) beside one chain layer of 5 on Z_105; which divisors carry what, and
    in which of the four cases of the Lambda({7})-part the values at 35 and 105 arise.
(C) its lead (item 7): G-levels 1 to 12 over the primes 5 to 23, except that 5 leaves the overlay after level 4
    (plain chain of 5 below its level 4, chain of 3 below level 12): the recursion level by level, exact fractions."""
import itertools
from fractions import Fraction as Fr
import numpy as np
import mpmath as mp
from kev import analyse, crt, show
mp.mp.dps = 40

print("(A)")
for x2 in (56, 26):
    sl = [(b, 2) for b in (1, x2, 27, 3, 54, 30, 60, 15, 45)]
    show(f"Z_75 with x_2 = {x2} (x_1 = 1; residues of x_2: mod 3 = {x2 % 3}, mod 5 = {x2 % 5}, mod 25 = {x2 % 25})", 75, sl)

print("(B)")
L = 105
sl = []
for t in (1, 2):
    sl.append((crt({3: t, 7: 1, 5: 0})[1], 2))            # the two pairs of the first layer of 3, class 1 modulo 7
for c in range(2, 7):
    sl.append((crt({3: 0, 7: c, 5: 0})[1], 2))            # R^7_c
for c in range(1, 5):
    sl.append((crt({3: 0, 7: 0, 5: c})[1], 2))            # one chain layer of 5
ks, ko, per, (T, W, vals, newmask, ds) = analyse(L, sl, want_states=True)
print(f"Lambda({{7}}) beside a chain layer of 5 on Z_105: pairs at {sorted(b for b, m in sl)}")
print(f"   K_same = {ks} = {float(ks):.10f};  (9221/8192)(129/128) = {Fr(9221, 8192) * Fr(129, 128)}")
print("   " + "; ".join(f"{d}:{s}" for d, (s, o) in per.items() if s))
s1, s2 = T[:, 0], T[:, 1]
case = np.where((s1 == 0) & (s2 == 0), 1, np.where((s1 == -s2), 2, np.where(s1 == s2, 3, 4)))
den = 2 ** sum(m for b, m in sl)
for d in (35, 105):
    k = ds.index(d)
    out = []
    for cno, name in ((1, '(i)'), (2, '(ii)'), (3, '(iii)'), (4, '(iv)')):
        w = int(W[newmask[:, k] & (case == cno)].sum())
        out.append(f"{name}: {Fr(w, den)}")
    print(f"   new value at {d}, by the case of the two pairs of 3: " + "; ".join(out))

print("(C)")
PS = [5, 7, 11, 13, 17, 19, 23]
sig = lambda S: sum((Fr(1, 4 ** (q - 2)) for q in S), Fr(0))
pi = lambda q: Fr(1, 2 ** (q - 2))
kap = lambda q: 2 * Fr(1, 4 ** (q - 1)) / (1 - Fr(1, 2 ** (q - 1)))
subsets = [frozenset(S) for r in range(len(PS) + 1) for S in itertools.combinations(PS, r)]


def step(K, H, subs):
    K2, H2 = {}, {}
    for S in subs:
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


f = lambda x: mp.nstr(mp.mpf(x.numerator) / x.denominator, 22)
# below level 4: for the primes 7..23 still open, G-levels 5..12 and then a chain of 3 (limit 7/6, reduced 1)
sub7 = [S for S in subsets if 5 not in S]
A = {S: Fr(7, 6) for S in sub7}
B = {S: Fr(1) for S in sub7}
for _ in range(8):
    A, B = step(A, B, sub7)
# at the switch: if 5 is still open, the plain chain of 5 stands side by side with the rest (Lemma P; factor 1 + kappa_5
# by the no-coincidence argument: the differences inside V of the rest are never +-10)
K = {S: A[S - {5}] * (1 + kap(5) if 5 in S else 1) for S in subsets}
H = {S: B[S - {5}] * (1 + kap(5) if 5 in S else 1) for S in subsets}
for _ in range(4):
    K, H = step(K, H, subsets)
variant = K[frozenset(PS)]
# Theorem H's number by the same code: base (7/6) prod_{q in S, q <= 11} (1 + kappa_q), four steps
K0 = {}
H0 = {}
for S in subsets:
    p = Fr(1)
    for q in S:
        if q <= 11:
            p *= 1 + kap(q)
    K0[S], H0[S] = Fr(7, 6) * p, p
for _ in range(4):
    K0, H0 = step(K0, H0, subsets)
th = K0[frozenset(PS)]
print(f"   Theorem H's hybrid (n = 4, primes to 23):          {f(th)}")
print(f"   the referee's variant, by my recursion:            {f(variant)}")
print(f"   difference: {mp.nstr(mp.mpf((variant - th).numerator) / (variant - th).denominator, 6)}")
