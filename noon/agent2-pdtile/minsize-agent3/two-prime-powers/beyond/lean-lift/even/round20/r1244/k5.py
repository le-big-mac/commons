"""R1244, for the second row (8,8,4): Lemma K by enumeration (no multiset is counted here).
A = sixteen elements in five classes with sizes s = (4,4,4,2,2), (6,4,2,2,2) or (8,2,2,2,2); N_5 = the signings with five
equal sums 2u (u = +-1).  For every set X of eight of the sixteen positions (12870) and X' its complement:
K5(X) = the largest number of signings of N_5 with one and the same restriction to X.
ASSERTED: K5(X) + K5(X') <= 20, 32, 57;  printed: the largest K5(X), the largest sum, and where."""
import itertools
import numpy as np
BOUND = {(4, 4, 4, 2, 2): 20, (6, 4, 2, 2, 2): 32, (8, 2, 2, 2, 2): 57}   # the first version asserted 36, 60, 57 (k5.v1.py, k5.v1.out)
idx = np.arange(1 << 16, dtype=np.int64); A = 1 - 2 * ((idx[:, None] >> np.arange(16)[None, :]) & 1)
for sizes, bound in BOUND.items():
    pos = []; k = 0
    for r in sizes: pos.append(list(range(k, k + r))); k += r
    sums = np.array([A[:, c].sum(axis=1) for c in pos]); ok = (np.abs(sums[0]) == 2) & (sums == sums[0][None, :]).all(axis=0)
    R = (1 - A[ok]) // 2                                        # bits, n5 x 16
    cls = [t for t, c in enumerate(pos) for _ in c]; best1 = (0, None); best2 = (0, None)
    def K5(X):
        codes = (R[:, X] << np.arange(8)[None, :]).sum(axis=1)
        return int(np.unique(codes, return_counts=True)[1].max())
    for X in itertools.combinations(range(16), 8):
        if 0 not in X: continue                                 # each split {X, X'} once
        Xc = [p for p in range(16) if p not in X]; X = list(X); a, b = K5(X), K5(Xc)
        assert a + b <= bound, (sizes, X, a, b)
        for v, S in ((a, X), (b, Xc)):
            if v > best1[0]: best1 = (v, tuple(sum(1 for p in S if cls[p] == t) for t in range(5)))
        if a + b > best2[0]: best2 = (a + b, (a, b, tuple(sum(1 for p in X if cls[p] == t) for t in range(5))))
    print('sizes %s: |N_5| = %d; the largest K5(X) = %d (X has %s elements in the classes); the largest K5(X) + K5(X\') = %d (asserted <= %d) at K5 = %d and %d, X with %s elements in the classes'
          % (sizes, len(R), best1[0], best1[1], best2[0], bound, best2[1][0], best2[1][1], best2[1][2]))
