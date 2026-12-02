# Second look: |T| of Lemma F12 from the definition for the triples that Statement 4 names (rblib): the triples (eta, kappa,
# lambda) of signings of X, Y, Z for which some d = 3^v e, v >= 1, has all three bad at d and not all three bad at e,
# and which are not all three of sum 0.
import sys
import numpy as np
from rblib import *
def bad1(A, d):
    h = len(A) // 2
    return bad_at(A, d, h).reshape(-1)          # index i * 2^(m-h) + j
def sums1(m):
    h = m // 2
    return (sums(h)[:, None] + sums(m - h)[None, :]).reshape(-1)
def TT(n, X, Y, Z):
    T = np.zeros((4096, 64, 64), dtype=bool)
    for d in divisors(n):
        v = v3(d)
        if v == 0: continue
        e = d // 3**v
        bx, by, bz = bad1(X, d), bad1(Y, d), bad1(Z, d)
        ex, ey, ez = bad1(X, e), bad1(Y, e), bad1(Z, e)
        Td = bx[:, None, None] & by[None, :, None] & bz[None, None, :]
        Te = ex[:, None, None] & ey[None, :, None] & ez[None, None, :]
        T |= Td & ~Te
    z = (sums1(12) == 0)[:, None, None] & (sums1(6) == 0)[None, :, None] & (sums1(6) == 0)[None, None, :]
    T &= ~z
    sy = sums1(6)
    A = T & (sy != 0)[None, :, None]; B = T & (sy == 0)[None, :, None] & (sy != 0)[None, None, :]; C = T & (sy == 0)[None, :, None] & (sy == 0)[None, None, :]
    return int(T.sum()), int(A.sum()), int(B.sum()), int(C.sum())
CASES = [
 (405, [5, 5, 247, 247, 251, 251, 162, 162, 164, 164, 83, 83], [0, 0, 90, 90, 180, 180], [0, 0, 270, 270, 135, 135], "the first referee's triple, X (8,2,2): 63776 = 3840 + 1536 + 58400 by the text"),
 (81, [0, 0, 27, 27, 1, 1, 28, 28, 2, 2, 29, 29], [0, 0, 3, 3, 6, 6], [0, 0, 9, 9, 18, 18], "the built triple on Z_81: 64096 by the text"),
 (27, [0, 0, 0, 0, 1, 1, 1, 1, 2, 2, 2, 2], [0, 0, 9, 9, 18, 18], [0, 0, 3, 3, 6, 6], "the first referee's triple on Z_27: 64096 by its report"),
]
for n, X, Y, Z, label in CASES:
    t, a, b, c = TT(n, X, Y, Z)
    print("Z_%d, %s: |T| = %d = %d (T_A) + %d (T_B) + %d (T_C)" % (n, label, t, a, b, c))
