# Referee's count, for one triple (X of twelve, Y, Z of six) on Z_n, of two sets of triples of signings:
#  TT    : the set of Lemma F12 (some d = 3^v e, v >= 1, all three bad at d, not all three bad at e; not all three of sum 0);
#  PLAIN : all three bad at one common divisor d (any divisor), not all three of sum 0 (the planner's wording of the lemma).
# usage: plain.py N x1 .. x12 y1 .. y6 z1 .. z6
import sys
import numpy as np
from reflib import An, v3

n = int(sys.argv[1])
v = [int(t) % n for t in sys.argv[2:]]
assert len(v) == 24
X, Y, Z = v[:12], v[12:18], v[18:]
aX, aY, aZ = An(X, n), An(Y, n), An(Z, n)
tt = np.zeros((1 << 12, 64, 64), dtype=bool)
pl = np.zeros((1 << 12, 64, 64), dtype=bool)
pl3 = np.zeros((1 << 12, 64, 64), dtype=bool)
for d in aX.divs:
    allbad = aX.bad[d][:, None, None] & aY.bad[d][None, :, None] & aZ.bad[d][None, None, :]
    pl |= allbad
    w = v3(d)
    if w >= 1:
        pl3 |= allbad
        e = d // 3 ** w
        alle = aX.bad[e][:, None, None] & aY.bad[e][None, :, None] & aZ.bad[e][None, None, :]
        tt |= allbad & ~alle
all0 = (aX.sums == 0)[:, None, None] & (aY.sums == 0)[None, :, None] & (aZ.sums == 0)[None, None, :]
tt &= ~all0; pl &= ~all0; pl3 &= ~all0
print("Z_%d: X = %s (3-split %s, n' = %d), Y = %s, Z = %s" % (n, X, aX.split, int(aX.Nprime.sum()), Y, Z))
print("   |TT| = %d; all three bad at one common divisor d with 3 | d, not all of sum 0: %d; the same with any common divisor: %d" % (
    int(tt.sum()), int(pl3.sum()), int(pl.sum())))
