# One designed multiset of twenty-two elements on Z_15 with first split (10,10,2), built so that signings of II with
# three different class sums exist (rule D is not exercised by the random test).  Exact count over all 2^22 signings.
import numpy as np
from math import comb
res = lambda i, t: (10 * i + 6 * t) % 15            # i modulo 3, t modulo 5
X = [res(0, t) for t in (0, 1, 2, 3, 4) for _ in range(2)]
Y = [res(1, 0)] * 2
Z = [res(2, t) for t in (0, 1, 2, 3, 4) for _ in range(2)]
B = X + Y + Z; m = len(B); arrB = np.array(B)
ix = np.arange(0, 10); iy = np.arange(10, 12); iz = np.arange(12, 22)
tot = {k: 0 for k in ("II", "II three different sums", "II, not all equal, outside sum 0", "equal sums not 0", "N' of B", "all bad", "III outside sum 0")}
CH = 1 << 18
for start in range(0, 1 << m, CH):
    S = (((np.arange(start, start + CH)[:, None] >> np.arange(m)) & 1) * 2 - 1).astype(np.int8)
    Sf = S.astype(np.float64)
    hit = {d: np.abs(Sf @ np.exp(2j * np.pi * arrB / d)) < 1e-7 for d in (1, 3, 5, 15)}
    sx = S[:, ix].sum(axis=1); sy = S[:, iy].sum(axis=1); sz = S[:, iz].sum(axis=1)
    F0 = hit[1]; II = hit[3] | hit[15]; N = hit[1] | hit[5]
    dif = (sx != sy) & (sy != sz) & (sx != sz); eq = (sx == sy) & (sy == sz)
    tot["II"] += int(II.sum()); tot["II three different sums"] += int((II & dif).sum())
    tot["II, not all equal, outside sum 0"] += int((II & ~eq & ~F0).sum()); tot["equal sums not 0"] += int((eq & ~F0).sum())
    tot["N' of B"] += int((N & ~F0).sum()); tot["all bad"] += int((F0 | II | N).sum())
NP = {12: 8, 20: 2178, 22: 8206}
print("multiset on Z_15:", sorted(B)); print("classes modulo 3:", len(X), len(Y), len(Z))
for k, v in tot.items(): print(f"  {k}: {v}")
print("rule D for the sizes (10,10,2): min(NP(20)*2^2, NP(12)*2^10) =", min(NP[20] * 4, NP[12] * 1024),
      "; (R4)'s t: NP(12)*NP(20)/2 =", NP[12] * NP[20] // 2, ", NP(12)*NP(12)/2 =", NP[12] * NP[12] // 2)
print("E by the formula:", 2 * sum(comb(10, 5 + s // 2) ** 2 * comb(2, 1 + s // 2) for s in (2,)))
