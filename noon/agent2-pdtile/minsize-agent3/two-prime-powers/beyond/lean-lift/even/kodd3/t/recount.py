# recount.py (after the referee's report): the referee's record decorations, recounted by a plain listing of ALL signings
# (in blocks; no matching of halves), with tl.py's tables.  Shares in units of prod f.
import sys
from fractions import Fraction
import numpy as np
from tl import *
cases = [
 (15, [4, 6, 8, 12, 13, 14]),
 (15, [1, 2, 3, 7, 9, 11]),
 (21, [7, 14, 1, 8, 9, 3, 18, 12, 6]),
 (105, [70, 35, 91, 56, 42, 63, 84, 15, 30, 45, 60, 75, 90]),
 (35, [21, 7, 28, 14, 1, 22, 8, 29, 30, 10, 25, 5, 20]),
 (55, [11, 22, 33, 44, 1, 12, 23, 34, 35, 25, 15, 5, 50, 40, 30, 20, 10]),
 (385, [231, 77, 308, 154, 176, 22, 253, 99, 275, 220, 165, 110, 55, 210, 35, 245, 70, 280, 105, 315, 140, 350, 175]),
]
for g, D in cases:
    S = sorted(set(factor(g))); n = len(S); r = len(D)
    Dn = np.array(D, dtype=np.int64)
    rows = redtable(g)[Dn % g].astype(np.int32)
    rd = {p: redtable(g // p)[Dn % (g // p)].astype(np.int32) for p in S}
    new_same = new_other = exist = 0
    B = 1 << 16
    for start in range(0, 1 << r, B):
        idx = np.arange(start, min(start + B, 1 << r), dtype=np.int64)
        E = (((idx[:, None] >> np.arange(r)) & 1) * 2 - 1).astype(np.int32)
        Q = E @ rows
        ok = (Q[:, 1:] == 0).all(axis=1)
        if not ok.any(): continue
        v = -Q[ok, 0].astype(np.int64); Es = E[ok]; exist += len(v)
        new = np.ones(len(v), dtype=bool)
        for p in S:
            Qd = Es @ rd[p]
            ex = (Qd[:, 1:] == 0).all(axis=1) if Qd.shape[1] > 1 else np.ones(len(v), dtype=bool)
            new &= ~(ex & (-Qd[:, 0] == v))
        other = ((v - r) % 2 == 1)
        new_same += int((new & ~other).sum()); new_other += int((new & other).sum())
    prodf = Fraction(1)
    for p in S: prodf /= 2 ** (p - 2)
    wrong = new_other if n % 2 == 0 else new_same
    print('Z_%d %s, r = %d: of %d signings, %d have v_g new at g, %d of them with v_g ≢ r + n (mod 2); P(new) = %s prod f, P(new, v ≢ r + n) = %s prod f' % (g, D, r, 1 << r, new_same + new_other, wrong, Fraction(new_same + new_other, 1 << r) / prodf, Fraction(wrong, 1 << r) / prodf), flush=True)
