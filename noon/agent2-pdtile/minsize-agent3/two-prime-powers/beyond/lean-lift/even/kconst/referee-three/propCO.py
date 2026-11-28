"""Referee: Proposition C, Proposition O and Corollary 2 of the text against kk.K (the definition, exact).
usage: propCO.py seed count"""
import sys, random
from fractions import Fraction as F
from math import comb, gcd
from kk import K, factorize

rng = random.Random(int(sys.argv[1])); cnt = int(sys.argv[2])
def Pn(n, w): return F(comb(n, (n + w) // 2), 2 ** n) if (n + w) % 2 == 0 and abs(w) <= n else F(0)

# Proposition C: the formula for chains, random class sizes, and the pairs
def formula(p, sizes):                                   # sizes[j][t-1] = n_(j+1, t)
    val = F(0)
    for row in reversed(sizes):
        e = F(0)
        for w in range(-max(row), max(row) + 1):
            if w != 0 and w % 2 == 0:
                x = F(1)
                for n in row: x *= Pn(n, w)
                e += x
        z = F(1)
        for n in row: z *= Pn(n, 0)
        val = e + z * val
    return 1 + val
nC = 0; badC = 0
for p, kmax, nmax in ((3, 5, 4), (5, 2, 4), (7, 2, 2), (3, 3, 6), (5, 3, 2)):
    for _ in range(cnt):
        k = rng.randrange(1, kmax + 1)
        sizes = [[rng.randrange(0, nmax + 1) for _ in range(p - 1)] for _ in range(k)]
        if rng.random() < 0.5: sizes = [[2 * (n // 2) for n in row] for row in sizes]           # even sizes: the case that adds to K_same
        st = 1
        for row in sizes:
            for n in row: st *= n + 1
        if st > 1_500_000: continue
        D = [t * p ** j for j, row in enumerate(sizes) for t, n in zip(range(1, p), row) for _ in range(n)]
        if rng.random() < 0.3: D += [0] * rng.randrange(1, 3)
        s, o, _ = K(p ** k, D); nC += 1
        if s != formula(p, sizes): badC += 1; print("PROP C DIFFERS", p, sizes, s, formula(p, sizes))
print(f"Proposition C: {nC} chains with random class sizes (p = 3 to depth 5, p = 5 to depth 3, p = 7 to depth 2, some with copies of 0): {badC} differ from the formula")
for p, kmax in ((3, 7), (5, 3), (7, 2)):
    kap = F(2, 4 ** (p - 1)) / (1 - F(1, 2 ** (p - 1)))
    for k in range(1, kmax + 1):
        D = [t * p ** j for j in range(k) for t in range(1, p) for _ in range(2)]
        s, o, _ = K(p ** k, D); claim = 1 + kap * (1 - F(1, 2 ** ((p - 1) * k)))
        print(f"   pairs, p = {p}, depth {k}: K_same = {s}, K_other = {o}; 1 + kappa_p (1 - 2^(-(p-1)k)) = {claim}: {'AGREES' if s == claim else 'DIFFERS'}")

# Proposition O
for q in (5, 7, 11, 13):
    L = 3 * q; A = 1
    def crt(m3, mq): return next(x for x in range(L) if x % 3 == m3 and x % q == mq)
    D = [crt(1, A)] * 2 + [crt(2, A)] * 2 + [crt(0, B) for B in range(2, q) for _ in range(2)]
    s, o, per = K(L, D); claim = 1 + F(1, 8) + F(2, 4 ** (q - 1)) + F(2, 4 ** q)
    print(f"Proposition O, q = {q}: Z_{L}, {len(D)} elements, K_same = {s} (claimed {claim}: {'AGREES' if s == claim else 'DIFFERS'}), K_other = {o}; "
          + "; ".join(f"{d}: {x}" for d, (x, y) in per.items()) + f"; 2*4^(-q) = {F(2, 4**q)}")
    # the product of the two structures, for comparison (the pairs that serve 3 at 0 modulo q)
    D2 = [crt(1, 0)] * 2 + [crt(2, 0)] * 2 + [crt(0, B) for B in range(1, q) for _ in range(2)]
    if q <= 11:
        s2, o2, per2 = K(L, D2)
        print(f"     product: {len(D2)} elements, K_same = {s2}; at {L}: {per2.get(L, (0, 0))[0]} (4^(-q) = {F(1, 4**q)})")

# Corollary 2: what the divisors 3^i add (values credited to the smallest divisor) against K_same(D mod 3^a) - 1 < 1/6
n2 = 0; bad2 = 0; big = F(0)
for _ in range(cnt):
    L = rng.choice([15, 45, 105, 135, 315, 21, 63, 75, 225])
    r = rng.randrange(2, 13); kind = rng.randrange(3)
    if kind == 0: D = [rng.randrange(L) for _ in range(r)]
    elif kind == 1: D = [x for _ in range(r // 2) for x in [rng.randrange(L)] * 2]
    else:
        pool = [rng.randrange(L) for _ in range(4)]; D = [rng.choice(pool) for _ in range(r)]
    s, o, per = K(L, D)
    a3 = [k for pp, k in factorize(L) if pp == 3][0]
    t = sum(x for d, (x, y) in per.items() if d > 1 and 3 ** a3 % d == 0)
    s3, o3, _ = K(3 ** a3, [b % 3 ** a3 for b in D]); n2 += 1; big = max(big, t)
    if not (t <= s3 - 1 < F(1, 6)): bad2 += 1; print("COR 2 FAILURE", L, D, t, s3)
print(f"Corollary 2: {n2} random decorations of 2 to 12 elements on Z_15, 21, 45, 63, 75, 105, 135, 225, 315: failures {bad2}; the most that the divisors 3^i add: {big}")
kap = 1.0
for p in (3, 5, 7, 11, 13, 17, 19, 23): kap *= 1 + (2 / 4 ** (p - 1)) / (1 - 2 ** (-(p - 1)))
print(f"prod over p <= 23 of (1 + kappa_p) = {kap:.9f}")
