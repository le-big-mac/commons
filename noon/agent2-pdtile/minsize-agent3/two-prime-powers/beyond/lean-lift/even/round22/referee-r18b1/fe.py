# Referee: the brief's eleven pairs on Z_93555 by the referee's own counter: the total, the pieces T, S, W, N'(B),
# and Proposition 1, Lemma I22, Lemma S22 (I) on it.
import sys
import numpy as np
from rl import *
from consts import pure, Q

pairs = [19483, 38207, 44540, 60401, 65930, 67814, 70931, 73805, 82098, 91979, 93047]
n = 93555
els = [x for x in pairs for _ in range(2)]
by3 = {}
for x in els: by3.setdefault(x % 3, []).append(x)
sizes3 = sorted((len(v) for v in by3.values()), reverse=True)
print("classes modulo 3:", sizes3)
assert sizes3 == [18, 2, 2]
C = [v for v in by3.values() if len(v) == 18][0]
rest = [v for v in by3.values() if len(v) == 2]
B = C + rest[0] + rest[1]
print("P =", rest[0], "P' =", rest[1])
s5 = [sum(1 for b in B if b % 5 == t) for t in range(5)]
print("classes modulo 5:", s5, " of P u P':", [b % 5 for b in B[18:]], " modulo 7:", [sum(1 for b in B if b % 7 == t) for t in range(7)], " of P u P':", [b % 7 for b in B[18:]])
M = 22
sig = sums(M); F0 = sig == 0
sC = subsum(M, range(18)); sP = subsum(M, [18, 19]); sQ = subsum(M, [20, 21])
tot = np.zeros(1 << M, dtype=bool); Np = np.zeros(1 << M, dtype=bool); EB = np.zeros(1 << M, dtype=bool)
II = np.zeros(1 << M, dtype=bool); III = np.zeros(1 << M, dtype=bool)
bad3 = {}; PureB = None
for d in divisors(n):
    b = bad_at(B, d)
    tot |= b
    if d == 1: continue
    if d % 9 == 0: III |= b
    elif d % 3 == 0:
        II |= b; bad3[d // 3] = b
    else:
        Np |= b
        if d % 5: EB |= b
        if d == 5: PureB = b
Np &= ~F0; EB &= ~F0
print("bad signings in all:", int(tot.sum()), " outside sum 0:", int((tot & ~F0).sum()))
eq = (sC == sP) & (sP == sQ)
T = II & ~F0 & eq; Sp = II & ~F0 & ~eq; S = Sp & ~Np
W = III & ~F0 & ~Np
iw = np.nonzero(W)[0]
XW = len(np.unique(iw & ((1 << 18) - 1)))
print("|T| =", int(T.sum()), " |S'| =", int(Sp.sum()), " |S| =", int(S.sum()), " |W| =", int(W.sum()), " X_W =", XW,
      " |N'(B)| =", int(Np.sum()), " |E(B)| =", int(EB.sum()), " |Pure minus F_0| =", int((PureB & ~F0).sum()))
cover = T | S | W | Np
assert bool(np.all((tot & ~F0) <= cover)), "cover"
print("|T u S u W u N'(B)| =", int(cover.sum()), "; T, S, W, N' pairwise disjoint:", int(T.sum()) + int(S.sum()) + int(W.sum()) + int(Np.sum()) == int(cover.sum()))
assert int(T.sum()) == 87516
assert bool(np.all(Np == ((PureB & ~F0) | EB))) and int((PureB & ~F0).sum()) == pure(s5)
ip = np.nonzero(Sp)[0]
assert bool(np.all((sP[ip] == sQ[ip]) & (sP[ip] != sC[ip])))

def count20(A):
    m = 20
    bad = bad_all(A, 385)
    s = sums(m); f0 = s == 0
    ds = [d for d in bad if d > 1]
    NpA = np.zeros(1 << m, dtype=bool); EA = np.zeros(1 << m, dtype=bool)
    for d in ds:
        NpA |= bad[d]
        if d % 5: EA |= bad[d]
    NpA &= ~f0; EA &= ~f0
    nmin = np.zeros(1 << m, dtype=np.int8)
    for d in ds:
        mn = bad[d].copy()
        for d2 in ds:
            if d2 != d and d % d2 == 0: mn &= ~bad[d2]
        nmin += mn & NpA
    return bad, NpA, EA, bad[5], NpA & (nmin >= 2), f0

A = [b % 385 for b in B[:20]]; A2 = [b % 385 for b in B[:18] + B[20:]]
badA, NpA, EA, PureA, ExcA, F0A = count20(A)
badA2, NpA2, EA2, PureA2, ExcA2, _ = count20(A2)
print("|N'(A)| =", int(NpA.sum()), " |E(A)| =", int(EA.sum()), " |Pure(A) minus F_0| =", int((PureA & ~F0A).sum()), " |Exc(A)| =", int(ExcA.sum()),
      "; |N'(A')| =", int(NpA2.sum()), " |E(A')| =", int(EA2.sum()), " |Exc(A')| =", int(ExcA2.sum()))
eta = (ip & ((1 << 20) - 1)) ^ (3 << 18)
eta2 = ((ip & ((1 << 18) - 1)) | ((ip >> 20) << 18)) ^ (3 << 18)
assert bool(np.all(NpA[eta]) and np.all(NpA2[eta2]))
for e in badA:
    w = bad3[e][ip]
    assert bool(np.all(badA[e][eta[w]]) and np.all(badA2[e][eta2[w]]))
isx = np.nonzero(S)[0]
etaS = (isx & ((1 << 20) - 1)) ^ (3 << 18)
etaS2 = ((isx & ((1 << 18) - 1)) | ((isx >> 20) << 18)) ^ (3 << 18)
tau = sP[isx]
S1 = PureA[etaS]
a = B[18] % 5
assert all(b % 5 == a for b in B[18:]), "P u P' in one class of 5"
q = Q(s5, a)
assert len(np.unique(etaS)) == len(etaS) and len(np.unique(etaS2)) == len(etaS2), "eta, eta' injective on S"
assert not np.any(tau[S1] == 0) and int(S1.sum()) <= q and len(isx) <= q + 128
assert int((~S1).sum()) <= int((EA & ~PureA).sum()) <= 128
print("S_1:", int(S1.sum()), "of Q =", q, "; S minus S_1:", int((~S1).sum()), "of |E(A) minus Pure(A)| =", int((EA & ~PureA).sum()))
print("asserted: the cover, |T| = 87516, (F.3) for B, tau, eta and eta' into N' and bad at every e, eta and eta' injective on S, no tau = 0 in S_1, |S_1| <= Q, |S| <= Q + 128, |S minus S_1| <= |E(A) minus Pure(A)| <= 128")
