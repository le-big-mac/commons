# Referee A: the 22 elements on Z_1155 (Proposition B, second row) from the definitions, without Proposition P:
# all 2^22 signings, remainders modulo Phi_d for the 16 divisors d (float32 products of small integers are exact).
import numpy as np, time
from fractions import Fraction as Fr
from rlib import *
L = 1155; D = [385, 770] + [231 * t for t in range(1, 5)] + [165 * t for t in range(1, 7)] + [105 * t for t in range(1, 11)]
r = len(D); divs = divisors(L); t0 = time.time()
Ms = {d: redmat(d)[[b % d for b in D], :].astype(np.float32) for d in divs}
print("largest |coefficient| of a remainder:", max(float(np.abs(M).max()) for M in Ms.values()))
lo = 16; base = signmat(lo).astype(np.float32); same = 0; other = 0
for hi in range(1 << (r - lo)):
    S = np.empty((1 << lo, r), dtype=np.float32); S[:, :lo] = base
    for j in range(r - lo): S[:, lo + j] = 1 - 2 * ((hi >> j) & 1)
    vals = {}
    for d in divs:
        R = S @ Ms[d]
        ex = ~(R[:, 1:] != 0).any(axis=1) if R.shape[1] > 1 else np.ones(R.shape[0], dtype=bool)
        vals[d] = np.where(ex, -np.rint(R[:, 0]).astype(np.int64), NOV)
    for i, d in enumerate(divs):
        v = vals[d]; fresh = v != NOV
        for j in range(i): fresh &= vals[divs[j]] != v
        par = ((v - r) % 2 == 0)
        same += int((fresh & par).sum()); other += int((fresh & ~par).sum())
print(f"Z_1155, the 22 elements, all 2^22 signings: K_same = {Fr(same, 2**r)}, K_other = {Fr(other, 2**r)} = {other / 2**r:.10f}; time {time.time()-t0:.0f} s")
print("Proposition B's second row: 86549/131072; equal:", Fr(other, 2**r) == Fr(86549, 131072))
