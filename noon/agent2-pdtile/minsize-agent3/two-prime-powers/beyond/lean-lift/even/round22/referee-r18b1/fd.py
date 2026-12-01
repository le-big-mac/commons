# Referee: a positive probe of "two-to-one" (Proposition 1, Lemma D*, Lemma I22) in the row (18,2,2):
# multisets built on R16a's A_X (eighteen elements on Z_5005 with a signing of sum 6 bad at 55 and at 91 and at no
# other divisor): A = A_X with a pair of equal elements, P = two elements of A_X with opposite signs under that
# signing, P' laid by the Chinese remainder theorem (q = p1 mod 55, p2 mod 91; q' = p2 mod 55, p1 mod 91).
# usage: fd.py I1 I2 Z   (I1 < 12 <= I2: positions in A_X of p1, p2; Z: the element taken twice)
import sys
import numpy as np
from rl import *

AX = [1925, 3850, 2135, 420, 3710, 1995, 280, 3570, 1855, 140, 3430, 1715, 715, 1430, 3146, 4862, 1573, 3289]
i1, i2, z = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
p1, p2 = AX[i1], AX[i2]
print("p1, p2 =", p1, p2, "congruent modulo 55:", p1 % 55 == p2 % 55, "modulo 91:", p1 % 91 == p2 % 91)
C5 = [AX[j] for j in range(18) if j not in (i1, i2)] + [z, z]
q = crt([p1 % 55, p2 % 91], [55, 91]); q2 = crt([p2 % 55, p1 % 91], [55, 91])
n = 15015
B = [crt([0, c], [3, 5005]) for c in C5] + [crt([1, p1], [3, 5005]), crt([1, p2], [3, 5005])] + [crt([2, q], [3, 5005]), crt([2, q2], [3, 5005])]
print("B =", B, "on Z_%d" % n)
print("classes modulo 5:", sorted([sum(1 for b in B if b % 5 == t) for t in range(5)], reverse=True),
      " modulo 7:", sorted([sum(1 for b in B if b % 7 == t) for t in range(7)], reverse=True))
M = 22
sig = sums(M); F0 = sig == 0
sC = subsum(M, range(18)); sP = subsum(M, [18, 19]); sQ = subsum(M, [20, 21])
tot = np.zeros(1 << M, dtype=bool); Np = np.zeros(1 << M, dtype=bool); II = np.zeros(1 << M, dtype=bool)
bad3 = {}
for d in divisors(n):
    b = bad_at(B, d)
    tot |= b
    if d == 1: continue
    if d % 3 == 0:
        II |= b; bad3[d // 3] = b
    else: Np |= b
Np &= ~F0
eq = (sC == sP) & (sP == sQ)
T = II & ~F0 & eq; Sp = II & ~F0 & ~eq; S = Sp & ~Np
print("bad in all", int(tot.sum()), " |T| =", int(T.sum()), " |S'| =", int(Sp.sum()), " |S| =", int(S.sum()), " |N'(B)| =", int(Np.sum()))
assert int(T.sum()) == 87516
assert bool(np.all((tot & ~F0) <= (T | S | Np)))
ip = np.nonzero(Sp)[0]
assert bool(np.all((sP[ip] == sQ[ip]) & (sP[ip] != sC[ip])))

def count20(A):
    m = 20
    bad = bad_all(A, 5005)
    s = sums(m); f0 = s == 0
    ds = [d for d in bad if d > 1]
    NpA = np.zeros(1 << m, dtype=bool)
    for d in ds: NpA |= bad[d]
    NpA &= ~f0
    nmin = np.zeros(1 << m, dtype=np.int8)
    mins = {}
    for d in ds:
        mn = bad[d].copy()
        for d2 in ds:
            if d2 != d and d % d2 == 0: mn &= ~bad[d2]
        mn &= NpA; mins[d] = mn; nmin += mn
    return bad, NpA, NpA & (nmin >= 2), mins

A = B[:20]; A2 = B[:18] + B[20:]
badA, NpA, ExcA, minsA = count20([b % 5005 for b in A])
badA2, NpA2, ExcA2, minsA2 = count20([b % 5005 for b in A2])
eta = (ip & ((1 << 20) - 1)) ^ (3 << 18)
eta2 = ((ip & ((1 << 18) - 1)) | ((ip >> 20) << 18)) ^ (3 << 18)
assert bool(np.all(NpA[eta]) and np.all(NpA2[eta2])), "eta into N'"
for e in badA:
    w = bad3[e][ip]
    assert bool(np.all(badA[e][eta[w]]) and np.all(badA2[e][eta2[w]])), "bad at every e"
isx = np.nonzero(S)[0]
tau = sP[isx]
for nm, eS, Ex, NA, mins in (("eta", (isx & ((1 << 20) - 1)) ^ (3 << 18), ExcA, NpA, minsA),
                             ("eta'", ((isx & ((1 << 18) - 1)) | ((isx >> 20) << 18)) ^ (3 << 18), ExcA2, NpA2, minsA2)):
    u_, inv_, c_ = np.unique(eS, return_inverse=True, return_counts=True)
    mult = c_[inv_.reshape(-1)]
    assert int(mult.max()) <= 2 and bool(np.all(mult[tau != 0] == 1)), "two-to-one"
    assert bool(np.all(Ex[eS[mult == 2]])), "a doubly hit eta lies in Exc"
    assert len(isx) <= int(NA.sum()) + int(Ex.sum()), "I22"
    two = np.unique(eS[mult == 2])
    print(nm, ": |S| =", len(isx), " different images:", len(u_), " images with two preimages:", len(two),
          " |N'| =", int(NA.sum()), " |Exc| =", int(Ex.sum()))
    for h in two[:4]:
        ms = sorted(d for d in mins if mins[d][h])
        pb = [(h >> 18) & 1, (h >> 19) & 1]
        print("   an image with two preimages: minimal divisors", ms, " signs on the pair: ", "opposite" if pb[0] != pb[1] else "equal")
        assert pb[0] != pb[1], "Lemma D*: opposite signs on P"
print("asserted: |T| = 87516, the cover, tau, eta and eta' into N', bad at every e, two-to-one, one-to-one where tau != 0, a doubly hit image lies in Exc and has opposite signs on the pair, |S| <= |N'| + |Exc|")
