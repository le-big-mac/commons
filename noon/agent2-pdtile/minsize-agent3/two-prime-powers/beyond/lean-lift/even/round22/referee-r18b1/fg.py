# Referee, second look: a positive case for Lemma S22+ (II+) ("at most 2", "28"): B of the row on Z_1365, one full group
# (6,4,4,4,4) at 5, P in a class of four, P' in the class of six, P' congruent to P modulo 91, and A = C u P laid at
# 13 and 7 so that its signing with twenty equal signs is bad at 91 (the kind 13, sum 20).  usage: fg.py SEED NUMBER
import sys, random
import numpy as np
from rl import *

seed = int(sys.argv[1]); num = int(sys.argv[2])
rng = random.Random(seed)
n = 1365
M = 22
sig = sums(M); F0 = sig == 0
sC = subsum(M, range(18)); sP = subsum(M, [18, 19]); sQ = subsum(M, [20, 21])

def count20(A):
    m = 20
    bad = bad_all(A, 455)
    s = sums(m); f0 = s == 0
    NpA = np.zeros(1 << m, dtype=bool); EA = np.zeros(1 << m, dtype=bool)
    for d in bad:
        if d == 1: continue
        NpA |= bad[d]
        if d % 5: EA |= bad[d]
    return NpA & ~f0, EA & ~f0, bad[5]

pos = 0
for it in range(num):
    # A at 13 and 7: twelve single classes of 13 with residue 0 modulo 7, and a class of eight: residues 0,0,1,...,6
    a91 = [(j, 0) for j in range(1, 13)] + [(0, 0), (0, 0)] + [(0, x) for x in range(1, 7)]
    ip = rng.sample(range(20), 2)                       # the two elements of A that are P
    rest = [j for j in range(20) if j not in ip]
    ca, cb = rng.sample(range(5), 2)                    # P in the class ca (four in B), P' in the class cb (six in B)
    r5 = {}
    for j in ip: r5[j] = ca
    others = [ca] * 2 + [t for t in range(5) if t != ca for _ in range(4)]
    rng.shuffle(others)
    for j, t in zip(rest, others): r5[j] = t
    if rng.random() < 0.3 and it > 0:                   # a perturbed copy: one element of C moved modulo 13
        k = rng.choice(rest); a91[k] = (rng.randrange(13), a91[k][1])
    C = [crt([0, r5[j], a91[j][1], a91[j][0]], [3, 5, 7, 13]) for j in rest]
    P = [crt([1, ca, a91[j][1], a91[j][0]], [3, 5, 7, 13]) for j in ip]
    Pp = [crt([2, cb, a91[j][1], a91[j][0]], [3, 5, 7, 13]) for j in ip]
    B = C + P + Pp
    s5 = sorted([sum(1 for b in B if b % 5 == t) for t in range(5)], reverse=True)
    assert s5 == [6, 4, 4, 4, 4]
    tot = np.zeros(1 << M, dtype=bool); Np = np.zeros(1 << M, dtype=bool); II = np.zeros(1 << M, dtype=bool)
    for d in divisors(n):
        b = bad_at(B, d)
        tot |= b
        if d == 1: continue
        if d % 3 == 0: II |= b
        else: Np |= b
    Np &= ~F0
    eq = (sC == sP) & (sP == sQ)
    S = II & ~F0 & ~eq & ~Np
    isx = np.nonzero(S)[0]
    NpA, EA, PureA = count20([b % 455 for b in B[:20]])
    NpA2, EA2, PureA2 = count20([b % 455 for b in B[:18] + B[20:]])
    etaS = (isx & ((1 << 20) - 1)) ^ (3 << 18)
    etaS2 = ((isx & ((1 << 18) - 1)) | ((isx >> 20) << 18)) ^ (3 << 18)
    assert bool(np.all(NpA[etaS])) and bool(np.all(NpA2[etaS2]))
    assert len(np.unique(etaS)) == len(etaS) and len(np.unique(etaS2)) == len(etaS2), "(0+): eta, eta' injective on S"
    n1 = int(PureA[etaS].sum()); n2 = int(PureA2[etaS2].sum())
    assert n1 <= 2 and n2 <= 2, "(II+): at most 2"
    assert len(isx) <= 128, "(II+): 128"
    if n1 or n2:
        pos += 1
        assert len(isx) <= 28, "(II+): 28"
        eq20 = int((np.abs(sig[isx][PureA[etaS]] - 2 * 0) >= 0).sum())
    print("multiset %d: |S| = %d, signings of S with eta in Pure(A): %d, with eta' in Pure(A'): %d, |E(A)| = %d, |E(A')| = %d, |N'(A)| = %d, bad in all %d"
          % (it, len(isx), n1, n2, int(EA.sum()), int(EA2.sum()), int(NpA.sum()), int(tot.sum())), flush=True)
print("multisets", num, "; with a signing of S whose eta lies in Pure(A) or whose eta' lies in Pure(A'):", pos, "; asserted on each: eta and eta' injective on S, at most 2 of either kind, |S| <= 128, and |S| <= 28 where there is one")
