# Copy B of the referee.  The arithmetic of Corollary 5 of kpairs/p1/result.md, exact fractions.
import sys, itertools, math
from fractions import Fraction as Fr

def is_prime(n):
    return n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))
def kappa(p): return Fr(2, 2 ** (p - 1) * (2 ** (p - 1) - 1))
def beta(p): return Fr(1, 2 ** (p - 2))

def dec(x, n=14):
    s = x.numerator * 10 ** n // x.denominator
    t = str(s).rjust(n + 1, '0')
    return t[:-n] + '.' + t[-n:] + ' (truncated)'

print("kappa_5, kappa_7, kappa_11, kappa_13:", kappa(5), kappa(7), kappa(11), kappa(13))
print("identity kappa_p (1 - 2^-(p-1)) = 2 4^-(p-1) for p = 5..61:", all(kappa(p) * (1 - Fr(1, 2 ** (p - 1))) == Fr(2, 4 ** (p - 1)) for p in range(5, 62, 2)))
print("beta_p / kappa_p = 2^(p-1) - 1 for p = 5..61:", all(beta(p) / kappa(p) == 2 ** (p - 1) - 1 for p in range(5, 62, 2)))
P = [p for p in range(5, 400) if is_prime(p)]
for top in (31, 37, 41, 397):
    s = sum(kappa(p) for p in P if p <= top); pr = Fr(1)
    for p in P:
        if p <= top: pr *= 1 + kappa(p)
    print("primes 5 to", top, ": sum kappa =", dec(s, 16), " product (1 + kappa) =", dec(pr, 16))
# tail: primes above 397 are odd numbers n >= 399: kappa_n <= 4 * 4^-(n-1); sum over odd n >= 399 of 4*4^-(n-1) = 4*4^-398 /(1 - 1/16)
tail = Fr(4, 4 ** 398) * Fr(16, 15)
s = sum(kappa(p) for p in P); pr = Fr(1)
for p in P: pr *= 1 + kappa(p)
# product of (1 + x_i) <= exp(sum x_i) <= 1 + 2 sum x_i for small sums
up = pr * (1 + 2 * tail)
print("tail of the sum beyond 397 is at most", float(tail))
print("all primes >= 5: sum kappa between", dec(s, 16), "and", dec(s + tail, 16))
print("all primes >= 5: product between", dec(pr, 16), "and", dec(up, 16), "; below 1.0088356:", up < Fr(10088356, 10 ** 7))
print("product minus 1 minus sum:", float(pr - 1 - s))

# the comparison F(C, T) <= F(C + q, T - q), q the least prime of T, and F(C, T) <= prod(1 + kappa), all splittings
def E(T):
    a = Fr(1); b = Fr(1)
    for p in T: a *= 1 + beta(p); b *= 1 - beta(p)
    return (a + b) / 2
def O(T):
    a = Fr(1); b = Fr(1)
    for p in T: a *= 1 + beta(p); b *= 1 - beta(p)
    return (a - b) / 2
Q = [p for p in range(5, 48) if is_prime(p)]
nsets = 0; nsplit = 0; bad_step = 0; bad_final = 0; bad_anyq = 0; worst = Fr(0); worst_at = None
for m in range(1, 8):
    for S in itertools.combinations(Q, m):
        nsets += 1
        full = Fr(1)
        for p in S: full *= 1 + kappa(p)
        for mask in range(1 << m):
            T = [S[i] for i in range(m) if (mask >> i) & 1]; C = [S[i] for i in range(m) if not (mask >> i) & 1]
            nsplit += 1
            FC = Fr(1)
            for p in C: FC *= 1 + kappa(p)
            F = FC * E(T)
            if F > full: bad_final += 1
            if T:
                ratio = F / full
                if ratio > worst: worst = ratio; worst_at = (C, T)
                q = T[0]
                if F > FC * (1 + kappa(q)) * E(T[1:]): bad_step += 1
                for q2 in T:
                    T2 = [x for x in T if x != q2]
                    if F > FC * (1 + kappa(q2)) * E(T2): bad_anyq += 1
print("sets of at most 7 primes among", Q, ":", nsets, "; splittings:", nsplit)
print("  F(C,T) > prod(1+kappa):", bad_final, "; step with the least prime of T fails:", bad_step, "; step with ANY prime of T fails:", bad_anyq)
print("  largest F(C,T)/prod(1+kappa) with T not empty:", float(worst), "at", worst_at)
# the constants of the proof
for q in (5, 7, 11, 13):
    Tp = [p for p in P if p > q]
    s_true = sum(beta(p) for p in Tp)
    print("q =", q, ": s (all primes above q, to 397) =", float(s_true), "<= (4/3) 2^-q =", float(Fr(4, 3) / 2 ** q), s_true <= Fr(4, 3) / 2 ** q,
          "; beta_q O(T') =", float(beta(q) * O(Tp)), "< 5.4 4^-q =", 5.4 / 4 ** q, "< alpha_q =", float(kappa(q)))
print("sinh(1/24)/(1/24) =", math.sinh(1 / 24) * 24, "; 4 * 1.002 * 4/3 =", 4 * 1.002 * 4 / 3)
# the corner step: f at the three corners and at inner points of the triangles, for the primes 5, 7, 11 and 5, 7, 11, 13
def f(pairs):
    tot = Fr(0)
    for S in itertools.product((0, 1), repeat=len(pairs)):
        if sum(S) % 2 == 0:
            t = Fr(1)
            for s_, (a, b) in zip(S, pairs): t *= b if s_ else 1 + a
            tot += t
    return tot
for primes in ((5, 7), (5, 7, 11), (5, 7, 11, 13), (5, 11, 13), (7, 11, 13)):
    full = Fr(1)
    for p in primes: full *= 1 + kappa(p)
    grid = []
    for p in primes:
        pts = []
        for i in range(0, 5):
            for j in range(0, 5 - i):
                pts.append((kappa(p) * Fr(i, 4), beta(p) * Fr(j, 4)))
        grid.append(pts)
    n = 0; worst = Fr(0); nb = 0; neq = 0
    for combo in itertools.product(*grid):
        n += 1; v = f(combo)
        if v > full: nb += 1
        if v == full: neq += 1
        worst = max(worst, v)
    print("primes", primes, ": grid points of the triangles (quarters):", n, "; f > prod:", nb, "; f = prod:", neq, "; largest f/prod:", float(worst / full))
