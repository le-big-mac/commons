"""R20h: the map's set S_5 (the signings of S bad at some 3^(j_0) e with 5^i | e) against S_1 (eta in Pure_i(A)) and
against Q(s, a), on built multisets with both pairs inside one class.  ASSERTED: if the list of A is one of the six
lists (no class of ten or more), S_5 lies in S_1 (U22's Statement 3 (III) (a)), so |S_5| <= Q(s, a).  Printed, not
asserted: |S_5| and Q(s, a) when A has a class of ten or more that is (2,2,2,2,2) one level up (Z_525).
usage: s5check.py SEED"""
import sys
import numpy as np
import cnt24
from sptest import build, v3, PC, lvl5, heavy_list
from lib20h import *
def sets(C, P, Pp, n):
    B = C + P + Pp; bs = cnt24.bad_sets(B, n); F0 = bs[1]; i = lvl5(B, n)
    Np = np.zeros_like(F0); II = np.zeros_like(F0); S5 = np.zeros_like(F0)
    for d in bs:
        if d == 1: continue
        if d % 3: Np |= bs[d]
        elif v3(d) == 1:
            II |= bs[d]
            if (d // 3) % 5 ** i == 0: S5 |= bs[d]
    Np &= ~F0
    I = np.arange(2048); J = np.arange(4096)
    sC = (12 - 2 * PC[I])[:, None] + (8 - 2 * PC[J & 0xFF])[None, :]; sP = 2 - 2 * PC[(J >> 8) & 3]; sPp = 2 - 2 * PC[(J >> 10) & 3]
    eq = (sC == sP[None, :]) & (sP == sPp)[None, :]
    S = II & ~F0 & ~eq & ~Np; S5 &= S
    n3 = n // 3
    bsA = cnt24.bad_sets(C + P, n3, [5 ** i]); Is, Js = np.nonzero(S)
    IA = Is & 0x3FF; JA = ((Is >> 10) & 1) | (((Js & 0x3FF) ^ 0x300) << 1)
    in1 = bsA[5 ** i][IA, JA]; in5 = S5[Is, Js]
    return 2 * len(Is), 2 * int(in5.sum()), 2 * int(in1.sum()), 2 * int((in5 & ~in1).sum()), 2 * int((in1 & ~in5).sum())
seed = int(sys.argv[1]); rng = np.random.default_rng(seed); k6 = 0; k10 = 0; over = 0
for l in HEAVY24:
    for sa in sorted(set(l), reverse=True):
        if sa < 4: continue
        la = less(l, l.index(sa), 2); q = Q(l, l.index(sa))
        for rep in range(3):
            if la in SIX22:
                C, P, Pp = build(rng, 105, l, 'in', sa=sa, seven=('full', 'eq', 'pairs')[rep]); n = 105
            else:
                C, P, Pp = build(rng, 525, l, 'in', sa=sa, seven='full', sub25='ten', three='eqpairs'); n = 525
            s, s5, s1, d51, d15 = sets(C, P, Pp, n)
            assert heavy_list(C + P + Pp, n)[0] == l and s1 <= q
            if la in SIX22:
                assert d51 == 0 and s5 <= q, (l, sa); k6 += 1
            else:
                k10 += 1; over += s5 > q
            print('%s, both pairs inside a class of %d, A %s, Z_%d: |S| = %d, |S_5| = %d, |S_1| = %d, Q = %d, in S_5 not in S_1: %d, in S_1 not in S_5: %d%s; C = %s, P = %s, P\' = %s' % (
                str(l).replace(' ', ''), sa, str(la).replace(' ', ''), n, s, s5, s1, q, d51, d15, '  |S_5| > Q' if s5 > q else '', C, P, Pp), flush=True)
print('A with one of the six lists: %d multisets, S_5 inside S_1 and |S_5| <= Q on each (asserted); A with a class of ten or more: %d multisets, of them with |S_5| > Q(s, a): %d' % (k6, k10, over))
