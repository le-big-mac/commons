"""Referee r20hb, second look: two named multisets, counted again with what the report says of them.
K1 (Z_8925, list (10,4,4,4,2), P u P' a class of four, A with a signing of U22's kind 17 that is also bad at 25):
   the signings of S with tau = 0, the divisors prime to 3 at which their eta is bad, the minimal ones.
T1 (Z_105, list (12,4,4,2,2), the structure of Fact T'' at 7): |S|, and the signings of S whose eta is one of the 8 of Fact T''.
usage: k1.py"""
import numpy as np
import cntref, cnt2
from cntref import badset, divisors, v3, split

def exc_of_tau0(n, Cl, P, P2):
    B = Cl + P + P2; j0, cl = split(B, n); k = 12
    F0 = badset(B, 1, k); Nall = np.zeros_like(F0); II = np.zeros_like(F0)
    for d in divisors(n):
        if d == 1: continue
        j, e = v3(d)
        if j == 0: Nall |= badset(B, d, k)
        elif j == j0: II |= badset(B, d, k)
    idx = np.arange(1 << 12)
    def part(bits):
        s = np.zeros(1 << 12, dtype=np.int16)
        for jj in bits: s += 1 - 2 * ((idx >> jj) & 1).astype(np.int16)
        return s
    sC = part(range(12))[:, None] + part(range(8))[None, :]; sP = part([8, 9])[None, :]; sP2 = part([10, 11])[None, :]
    S = II & ~F0 & ~((sC == sP) & (sP == sP2)) & ~(Nall & ~F0)
    Is, Js = np.nonzero(S); tau = sP[0, Js]
    A = Cl + P; out = []
    for i0, j0_ in zip(Is[tau == 0], Js[tau == 0]):
        ja = (j0_ & 1023) ^ 0x300
        D = [d for d in divisors(n) if d > 1 and d % 3 and badset(A, d, 12)[i0, ja]]
        M = [d for d in D if not any(d != e and d % e == 0 for e in D)]
        # where is the signing itself bad (the divisors 3^(j_0) e)
        E = [d for d in divisors(n) if d % 3 == 0 and badset(B, d, k)[i0, j0_]]
        out.append((int(i0), int(j0_), D, M, E))
    return int(S.sum()), out

Cl = [4200, 8400, 105, 4305, 4935, 210, 840, 5040, 5670, 945, 5202, 6477, 5502, 777, 5253, 6528, 2478, 6678, 5304, 8379]; P = [2176, 8176]; P2 = [4556, 6986]
nS, out = exc_of_tau0(8925, Cl, P, P2)
print('K1 on Z_8925: |S| = %d; signings of S with tau = 0: %d' % (nS, len(out)))
etas = set()
for i0, j0_, D, M, E in out:
    print('   eta is bad at the divisors prime to 3: %s; minimal: %s; the signing is bad at: %s' % (D, M, E)); etas.add((i0, (j0_ & 1023) ^ 0x300))
    assert sorted(M) == [25, 119], M
assert len(etas) == len(out) == 2
print('   each of them has an eta with the two minimal divisors 25 and 119 (asserted), and the two have different eta (asserted)')
cnt2.analyse('K1 again', 8925, Cl, P, P2)

Cl = [15, 15, 30, 30, 45, 45, 60, 60, 75, 75, 90, 90, 42, 42, 42, 42, 63, 63, 84, 84]; P = [91, 91]; P2 = [56, 56]
nS, bound, fails, res = cnt2.analyse('T1', 105, Cl, P, P2)
assert not fails and nS == 6540 and res['A']['T2'] == 8 and res['A']['T2out'] == 8 and res['A']['viaT2'] == 8 and res['A']['AA'] == 420
print('T1 on Z_105: |S| = 6540; A(A) has 420 signings; the set of Fact T\'\' has 8, none of them in A(A), and all 8 are values of eta on S (asserted)')
