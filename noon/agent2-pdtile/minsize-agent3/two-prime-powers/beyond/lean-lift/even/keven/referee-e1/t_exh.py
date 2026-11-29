# Referee: Lemma 3 (i), (ii) at d = 15, exhaustively on Z_15 for layers (4,4) and at most 4 elements = 0 mod 3
# (the author's exhaustive runs have layers (2,2) and (4,2)).   usage: t_exh.py n1 n2 max0
import sys, itertools, time
import numpy as np
from fractions import Fraction as Fr
from ev import *
n1, n2, max0 = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
R0 = [0, 3, 6, 9, 12]; R1 = [1, 4, 7, 10, 13]; R2 = [2, 5, 8, 11, 14]
T = {d: powtable(d) for d in (1, 3, 5, 15)}
def share_new(D, d, r_par):
    r = len(D); S = signs(r)
    out = {}
    for dd in (d, d // 3, d // 5) if d == 15 else (d, 1):
        M = S @ T[dd][[b % dd for b in D]]
        ex = (M[:, 1:] == 0).all(axis=1) if M.shape[1] > 1 else np.ones(1 << r, dtype=bool)
        out[dd] = (ex, -M[:, 0])
    ex, v = out[d]; new = ex & ((v - r_par) % 2 == 0)
    for dd in out:
        if dd != d: new &= ~(out[dd][0] & (out[dd][1] == v))
    return int(new.sum()), 1 << r
cacheF = {}
t0 = time.time(); n = 0; pos = 0; shares = {}; fail = 0; best = None
for s0 in range(max0 + 1):
    for D0 in itertools.combinations_with_replacement(R0, s0):
        for D1 in itertools.combinations_with_replacement(R1, n1):
            F = list(D0) + list(D1)
            a, b = share_new(F, 5, len(F)); pF = Fr(a, b)
            for D2 in itertools.combinations_with_replacement(R2, n2):
                D = F + list(D2); n += 1
                a, b = share_new(D, 15, len(D)); lhs = Fr(a, b)
                if lhs > Fr(1, 4)*pF or lhs > Fr(257, 131072):
                    fail += 1; print("FAILURE", D, lhs, pF, flush=True)
                if a:
                    pos += 1; shares[str(lhs)] = shares.get(str(lhs), 0) + 1
                    if best is None or lhs > best[0]: best = (lhs, D)
print("Z_15, layers (%d,%d), at most %d elements = 0 mod 3: %d decorations, positive share at 15 in %d, failures of (i) or (ii): %d; shares met: %s; largest at %s  (%.0f s)" % (n1, n2, max0, n, pos, fail, shares, best, time.time()-t0))
