"""Sanity of the histogram count of P(G), P(Z) in t_pairs.py: direct count over all pairs of signings, from the definition
(some d with 3 | d at which both are flat; not both sums 0 / both sums 0)."""
import numpy as np, random
from dlib import *
random.seed(11); n_cmp = 0
for M in (9, 45, 135, 225):
    mod = Mod(M); G, Z = gmats(mod)
    for (n1, n2) in ((4, 6), (6, 6), (6, 8), (2, 10), (8, 8)):
        def gen(n):
            S = random.sample(range(M), random.choice([2, 3, 4])) if random.random() < .7 else list(range(0, M, 3))
            return [random.choice(S) for _ in range(n)]
        A = np.array([gen(n1) for _ in range(30)]); B = np.array([gen(n2) for _ in range(30)])
        oa = analyse(A, mod, want_hist=True); ob = analyse(B, mod, want_hist=True)
        PG = oa['hist'] @ G @ ob['hist'].T; PZ = oa['hist'] @ Z @ ob['hist'].T
        fa = np.stack([oa['flat'][d] for d in mod.d3], 2); fb = np.stack([ob['flat'][d] for d in mod.d3], 2)   # K x 2^n x nd3
        for i in range(30):
            for j in range(0, 30, 3):
                common = (fa[i][:, None, :] & fb[j][None, :, :]).any(2)
                both0 = oa['s0'][:, None] & ob['s0'][None, :]
                assert (common & ~both0).sum() == PG[i, j] and (common & both0).sum() == PZ[i, j]
                n_cmp += 1
print('pairs compared (histogram count against the direct count over both signings):', n_cmp, 'no difference')
