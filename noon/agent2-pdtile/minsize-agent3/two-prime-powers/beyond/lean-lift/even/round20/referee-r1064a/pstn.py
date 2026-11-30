# referee, second look: the pair with FOUR sign patterns (primes 7, 11, 13, 17 beside 5): the set that the proof of Lemma A counts in case (C2a).
# X is congruent modulo 7, 11, 13, 17, so "X bad at d" is "X bad at the part of d made of 3 and 5"; Y is congruent modulo 5,
# so "Y bad at d" is "Y bad at d without its 5". Badness itself by rf.badtable (exact, from the definition).
import itertools, numpy as np
import rf
def crtl(rs, ms):
    x, M = 0, 1
    for r, m in zip(rs, ms):
        for t in range(m):
            if (x + M * t) % m == r % m: x += M * t; break
        M *= m
    return x
import sys
PR = [int(x) for x in sys.argv[1:]] or [7, 11, 13, 17]
Q = int(np.prod(PR)); n = 81 * 5 * Q
X3 = [0, 0, 27, 27, 54, 54, 9, 9, 18, 18]; X5 = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4]
Y3 = [1, 1, 4, 4, 7, 7]
pat = {7: [0, 1, 0, 1, 0, 1], 11: [0, 1, 0, 1, 1, 0], 13: [0, 1, 1, 0, 0, 1], 17: [1, 0, 0, 1, 0, 1]}
X = [crtl([a, r] + [0] * len(PR), [81, 5] + PR) for a, r in zip(X3, X5)]
Y = [crtl([a, 0] + [pat[p][i] for p in PR], [81, 5] + PR) for i, a in enumerate(Y3)]
assert all(x % Q == 0 for x in X) and all(y % 5 == 0 for y in Y)
nx = 405; ny = 81 * Q
BX = rf.badtable([x % nx for x in X], nx); BY = {}
for d in rf.divisors(ny): BY[d] = ~np.any(rf.values([y % d for y in Y], d), axis=1)
sX = rf.sums(10); sY = rf.sums(6)
def bx(d): return BX[np.gcd(d, nx)]
def by(d):
    while d % 5 == 0: d //= 5
    return BY[d]
# the facts of the classes
jx = rf.split3(X, n)[0]; jy = rf.split3(Y, n)[0]
anyX = np.zeros(1024, bool); NX = anyX.copy(); geX = anyX.copy(); anyY = np.zeros(64, bool); geY = anyY.copy(); vO = set()
for d in rf.divisors(n):
    v = rf.v3(d); anyX |= bx(d); anyY |= by(d)
    if v == 0: NX |= bx(d)
    if v >= jx: geX |= bx(d)
    if v >= jy: geY |= by(d)
OY = anyY & (sY != 0)
for d in rf.divisors(n):
    if (by(d) & OY).any(): vO.add(rf.v3(d))
Np = int((NX & (sX != 0)).sum()); Ostar = int((geX & anyX & (sX != 0)).sum()); Zge = int((geY & (sY == 0)).sum())
print('Z_%d; X = %s; Y = %s' % (n, X, Y))
print('split levels: X %d, Y %d; O(Y) %d at levels %s; |N\'(X)| %d, |O*(X)| %d, |Z>=(Y)| %d' % (jx, jy, int(OY.sum()), sorted(vO), Np, Ostar, Zge))
assert len(vO) == 1 and min(vO) <= jx      # case (C2a)
Pst = np.zeros((1024, 64), bool); Ppl = Pst.copy()
for d in rf.divisors(n):
    v = rf.v3(d)
    if v < 2: continue
    e = d // 3 ** v; both = np.outer(bx(d), by(d))
    if not both.any(): continue
    Pst |= both & ~np.outer(bx(e), by(e))
    blk = np.zeros_like(both)
    for e2 in rf.divisors(e): blk |= np.outer(bx(e2), by(e2))
    Ppl |= both & ~blk
nb0 = ~np.outer(sX == 0, sY == 0); Pst &= nb0; Ppl &= nb0
numA = 2 * (252 + Np) + Zge * (Ostar + Np); numAp = 2 * (252 + Np) + Zge * Ostar + 2 * Np
print('the set of the proof of Lemma A (P*): %d (the number of case (C2a) with these values: %d); the set of Lemma A+ (P+): %d (its number: %d)' % (Pst.sum(), numA, Ppl.sum(), numAp))
assert Pst.sum() <= numA <= 828 and Ppl.sum() <= numAp <= 824
# the partners of the two signings of N'(X) outside O*(X)
for i in np.nonzero(NX & (sX != 0))[0]: print('  signing of N\'(X) with sum %d: partners of sum 0 in P*: %d, in P+: %d' % (sX[i], int((Pst[i] & (sY == 0)).sum()), int((Ppl[i] & (sY == 0)).sum())))
