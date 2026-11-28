"""K_same and K_other of one decoration with up to about 26 elements, exactly, in chunks of signings
(the first sign is fixed: V(-e) = -V(e), so the counts are the same for both halves).
usage: kbig.py N b1,b2,...   [CHUNK_BITS]"""
import sys
from fractions import Fraction
import numpy as np
sys.path.insert(0, '/home/agent3/lean/lift-check/even/shares')
from minshare import red_matrix
n = int(sys.argv[1]); D = [int(x) for x in sys.argv[2].split(',')]; r = len(D)
CB = int(sys.argv[3]) if len(sys.argv) > 3 else 14
R, blocks = red_matrix(n); RD = R[:, D].astype(np.int32)
n2 = 1 << (r - 1); chunk = 1 << min(CB, r - 1)
SENT = 10**6
same = 0; other = 0
per = {d: [0, 0] for (_, _, d) in blocks}
order = sorted(range(len(blocks)), key=lambda i: blocks[i][2])
for c0 in range(0, n2, chunk):
    j = np.arange(c0, c0 + chunk, dtype=np.int64)
    E = np.ones((r, chunk), dtype=np.int32)
    for i in range(1, r): E[i] = 1 - 2 * ((j >> (i - 1)) & 1)
    V = RD @ E
    M = np.full((len(blocks), chunk), SENT, dtype=np.int32)
    for row, bi in enumerate(order):
        st, k, d = blocks[bi]
        blk = V[st:st + k]
        isint = ~np.any(blk[1:] != 0, axis=0) if k > 1 else np.ones(chunk, dtype=bool)
        M[row, isint] = blk[0][isint]
    # new values, by the divisor (in increasing order) at which they are first met
    for row, bi in enumerate(order):
        d = blocks[bi][2]; v = M[row]; new = v != SENT
        for q in range(row): new &= (M[q] != v)
        par = (v - r) % 2 == 0
        a = int((new & par).sum()); b = int((new & ~par).sum())
        per[d][0] += a; per[d][1] += b; same += a; other += b
print(f"Z_{n}  r = {r}  D = {D}")
print(f"K_same = {Fraction(same, n2)} = {same / n2:.8f}   K_other = {Fraction(other, n2)} = {other / n2:.8f}")
print("new values first met at: " + "; ".join(f"d={d}: same {Fraction(a, n2)}, other {Fraction(b, n2)}" for d, (a, b) in sorted(per.items()) if a or b))
