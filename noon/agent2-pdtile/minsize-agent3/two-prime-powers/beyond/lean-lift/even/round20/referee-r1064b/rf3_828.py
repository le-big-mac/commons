# Third look: the pair with four sign patterns on Z_6891885, counted by a routine of my own that is exact and needs no
# large table: sum_r c_r zeta_d^r = 0 is decided prime by prime (zeta_d = zeta_q * zeta_d', q = p^k || d: the sum vanishes
# iff in every class t modulo q/p the p partial sums A_(t + j q/p) in Z[zeta_d'] are equal; recursion on d').
import sys, time, itertools
import numpy as np
def factor(n):
    f = []; p = 2
    while p * p <= n:
        if n % p == 0:
            q = 1
            while n % p == 0: n //= p; q *= p
            f.append((p, q))
        p += 1
    if n > 1: f.append((n, n))
    return f
def divisors(n):
    ds = [1]
    for p, q in factor(n):
        k = 1; new = []
        while k <= q:
            new += [d * k for d in ds]; k *= p
        ds = new
    return sorted(ds)
def vanishes(c, d, pf):
    c = {r: v for r, v in c.items() if v}
    if not c: return True
    if d == 1: return sum(c.values()) == 0
    p, q = pf[0]; d2 = d // q; g = q // p
    A = {}
    for r, v in c.items():
        a = A.setdefault(r % q, {}); w = r % d2; a[w] = a.get(w, 0) + v
    for t in set(s % g for s in A):
        base = A.get(t, {})
        for j in range(1, p):
            diff = dict(A.get(t + j * g, {}))
            for w, v in base.items(): diff[w] = diff.get(w, 0) - v
            if not vanishes(diff, d2, pf[1:]): return False
    return True
def self_test():
    # against the direct test with complex numbers on small moduli (only as a check of the routine)
    import cmath, random
    rng = random.Random(1)
    for n in (15, 45, 105, 225, 315, 1155):
        for _ in range(300):
            B = [rng.randrange(n) for _ in range(rng.randint(2, 8))] if rng.random() < 0.5 else [rng.choice([0, n // 3, 2 * n // 3, n // 5, 2 * n // 5, 3 * n // 5, 4 * n // 5, 1, 1 + n // 3, 1 + 2 * n // 3]) % n for _ in range(rng.randint(2, 8))]
            sg = [rng.choice((1, -1)) for _ in B]
            for d in divisors(n):
                c = {}
                for b, s in zip(B, sg): c[b % d] = c.get(b % d, 0) + s
                z = sum(s * cmath.exp(2j * cmath.pi * (b % d) / d) for b, s in zip(B, sg))
                assert vanishes(c, d, factor(d)) == (abs(z) < 1e-9), (n, B, sg, d)
    print("self-test of the routine against complex numbers on small moduli: passed", flush=True)
self_test()
n = 6891885
X = [0, 0, 1837836, 1837836, 3675672, 3675672, 4747743, 4747743, 1225224, 1225224]
Y = [4959955, 1540540, 5432350, 2854930, 3024385, 157795]
assert n == 81 * 5 * 7 * 11 * 13 * 17
def v3(d):
    v = 0
    while d % 3 == 0: d //= 3; v += 1
    return v
def split_level(C):
    j = 1
    while len(set(b % 3 ** j for b in C)) == 1: j += 1
    return j, sorted([sum(1 for b in C if b % 3 ** j == r) for r in set(b % 3 ** j for b in C)], reverse=True)
j0 = split_level(X + Y)[0]
print("first split of X u Y at level", j0, "; X:", split_level(X), "; Y:", split_level(Y), "; X modulo 5:", sorted(x % 5 for x in X), "; Y modulo 5:", sorted(y % 5 for y in Y), "; X modulo 7, 11, 13, 17:", [sorted(set(x % p for x in X)) for p in (7, 11, 13, 17)])
t0 = time.time()
divs = divisors(n)
def bad_table(C):
    m = len(C); N = 1 << m; out = {}
    for d in divs:
        pf = factor(d); memo = {}; arr = np.zeros(N, dtype=bool)
        res = [b % d for b in C]
        for t in range(N):
            c = {}
            for i, r in enumerate(res): c[r] = c.get(r, 0) + (1 - 2 * ((t >> i) & 1))
            key = tuple(sorted((r, v) for r, v in c.items() if v))
            if key not in memo: memo[key] = vanishes(dict(key), d, pf)
            arr[t] = memo[key]
        out[d] = arr
    return out
bx = bad_table(X); by = bad_table(Y)
print("divisors:", len(divs), "; tables made in %.0f s" % (time.time() - t0), flush=True)
def sums(m):
    t = np.arange(1 << m); s = np.zeros(1 << m, dtype=np.int64)
    for i in range(m): s += 1 - 2 * ((t >> i) & 1)
    return s
sx = sums(10); sy = sums(6); nz = (sx[:, None] + sy[None, :]) != 0
A = np.zeros((1024, 64), dtype=bool); ALL = A.copy(); P3 = A.copy()
for d in divs:
    v = v3(d)
    if v > j0:
        e = d // 3 ** v
        both = np.outer(bx[d], by[d]); A |= both & ~np.outer(bx[e], by[e]); ALL |= both
    if v == 0: P3 |= np.outer(bx[d], by[d])
A &= nz
Pp = ALL & nz & ~P3
print("the set that the proof of Lemma A counts (one common d above the first split at which both parts are bad, sums not adding up to 0, not both bad at the part of d prime to 3):", int(A.sum()))
print("the set of Lemma A+ (the same, and no common divisor prime to 3 at which both parts are bad):", int(Pp.sum()))
# the signings of N'(X) and their partners of sum 0
NX = np.zeros(1024, dtype=bool)
for d in divs:
    if v3(d) == 0 and d > 1: NX |= bx[d]
NX &= sx != 0
for t in np.nonzero(NX)[0]:
    print("  signing of N'(X) with sum", int(sx[t]), ": partners of sum 0 in the first set:", int((A[t] & (sy == 0)).sum()), ", in the second:", int((Pp[t] & (sy == 0)).sum()), "; all partners in the first set:", int(A[t].sum()))
# by the type of the pair
print("in the first set: pairs with sum of kappa not 0:", int((A & (sy != 0)[None, :]).sum()), "; with sum of kappa 0:", int((A & (sy == 0)[None, :]).sum()), "; |N'(X)| =", int(NX.sum()))
# exact, sixteen elements: signings of X u Y bad at some d above the first split, sum not 0, bad at NO e > 1 prime to 3
# (jointly): with a class of four equal elements this number times 6 is |III°|
cand = np.argwhere(ALL & nz); keep = 0; t1 = time.time()
es = [d for d in divs if v3(d) == 0 and d > 1]
for tx, ty in cand:
    joint = False
    for e in es:
        c = {}
        for i, b in enumerate(X): c[b % e] = c.get(b % e, 0) + (1 - 2 * ((int(tx) >> i) & 1))
        for i, b in enumerate(Y): c[b % e] = c.get(b % e, 0) + (1 - 2 * ((int(ty) >> i) & 1))
        if vanishes(c, e, factor(e)): joint = True; break
    if not joint: keep += 1
print("signings of the sixteen elements X u Y bad at some d above the first split, sum not 0:", len(cand), "; of them bad at no e > 1 prime to 3 as signings of X u Y:", keep, "(times 6: %d)" % (6 * keep), "; %.0f s" % (time.time() - t1))
