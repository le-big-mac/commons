"""Lemma 3 by exhaustion on Z_3q (q = 5, 7): every decoration with exactly two elements = 1 and two = 2 (mod 3)
(and, with the flag 4, the layers (4,2)) and at most nmax elements = 0 (mod 3).   usage: test_l3_exh.py q nmax n1"""
import sys, itertools
import numpy as np
from fractions import Fraction as Fr
from tools import *
q = int(sys.argv[1]); nmax = int(sys.argv[2]); n1 = int(sys.argv[3]); L = 3 * q; d = L
c1 = [x for x in range(L) if x % 3 == 1]; c2 = [x for x in range(L) if x % 3 == 2]; c0 = [x for x in range(L) if x % 3 == 0]
cnt = pos = fail = 0; best = Fr(0); arg = None; hist = {}
bound = Fr(257, 131072) if q == 5 else Fr(1, 4**(q - 1))
Scache = {}
for n0 in range(nmax + 1):
    r = n1 + 2 + n0
    S = signs(r); Sf = S.copy(); Sf[:, :n1] *= -1
    for D1 in itertools.combinations_with_replacement(c1, n1):
        for D2 in itertools.combinations_with_replacement(c2, 2):
            for D0 in itertools.combinations_with_replacement(c0, n0):
                D = list(D1) + list(D2) + list(D0); cnt += 1
                i1 = list(range(n1)); i2 = [n1, n1 + 1]; i0 = list(range(n1 + 2, r))
                ex, v = value(S, D, list(range(r)), d)
                if not ex.any(): continue
                ex3, v3 = value(S, D, list(range(r)), q); exq, vq = value(S, D, list(range(r)), 3)
                new = ex & ~(ex3 & (v3 == v)) & ~(exq & (vq == v)) & ((v - r) % 2 == 0)
                # the event of Lemma 3
                R12 = remainder(S, list(D1), i1, q) - remainder(S, list(D2), i2, q)
                A12 = ~np.any(R12 != 0, axis=1); z0 = flat(S, list(D1), i1, q)
                Fi = i0 + i1; F = [D[i] for i in Fi]
                exF, vF = value(Sf, F, Fi, q); exF1, vF1 = value(Sf, F, Fi, 1)
                evF = A12 & ~z0 & exF & ~(exF1 & (vF1 == vF)) & ((vF - len(F)) % 2 == 0)
                if not np.array_equal(new, evF): fail += 1; print("FAIL identity", D)
                sh = Fr(int(new.sum()), 1 << r)
                if sh > 0:
                    pos += 1; hist[sh] = hist.get(sh, 0) + 1
                    if sh > best: best = sh; arg = D
                if sh > bound: fail += 1; print("FAIL bound", D, sh)
print(f"Z_{L}, layers ({n1},2), at most {nmax} elements = 0 mod 3: {cnt} decorations, positive share at d = {d} in {pos}, failures {fail}, largest share {best} (bound {bound}) at {arg}")
print("   shares met:", sorted(((str(k), n) for k, n in hist.items()), key=lambda t: -Fr(t[0]))[:8])
