# Referee: the single terms of (R6) on the exact set II of a multiset with one even and two odd classes (each >= 3):
# the signings of II give at most NU(x+y) parts on X u Y, and each such part has at most
# min(NU(x+z)/2, M(z) + NP(y+z)/2, 2^z) parts on Z; for both orders of (Y, Z).
import numpy as np
from math import comb
from fractions import Fraction as Fr

def check_r6(B, r, TT):
    """r: result of mycount.pieces(..., want_sets=True); returns list of failures and (groups, largest group) per order"""
    m = len(B); full = (1 << m) - 1
    cls = r['classes']
    X = [c for c in cls if len(c) % 2 == 0][0]
    odd = [c for c in cls if len(c) % 2 == 1]
    half = np.nonzero(r['sets']['II'])[0].astype(np.int64) << 1
    codes = np.concatenate([half, full ^ half])     # both signs of element 0
    fails = []; info = []
    def mask(c):
        v = 0
        for i in c: v |= (1 << i)
        return v
    for (Y, Z) in ((odd[0], odd[1]), (odd[1], odd[0])):
        x, y, z = len(X), len(Y), len(Z)
        key = codes & (mask(X) | mask(Y))
        if len(key) == 0:
            info.append((0, 0)); continue
        u, cnt = np.unique(key, return_counts=True)
        ng = len(u); mx = int(cnt.max())
        cap = min(Fr(TT.NU(x + z), 2), comb(z, z // 2) + Fr(TT.NP(y + z), 2), 2 ** z)
        if ng > TT.NU(x + y): fails.append(('parts on X u Y', ng, TT.NU(x + y)))
        if mx > cap: fails.append(('parts on Z for one part on X u Y', mx, cap))
        info.append((ng, mx))
    return fails, info
