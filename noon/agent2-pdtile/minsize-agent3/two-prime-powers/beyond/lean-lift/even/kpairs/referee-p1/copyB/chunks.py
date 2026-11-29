# Copy B of the referee.  The same computation as vals.all_values, chunk by chunk (memory-light).
import numpy as np
from vals import divisors, remtable, BIG

def value_chunks(D, L, chunk=1 << 15):
    r = len(D); divs = divisors(L); N = 1 << r
    mats = [remtable(d)[[b % d for b in D]].astype(np.float64) for d in divs]
    ar = np.arange(r)
    for s in range(0, N, chunk):
        idx = np.arange(s, min(N, s + chunk))
        S = (((idx[:, None] >> ar) & 1) * 2 - 1).astype(np.float64)
        EX = np.ones((len(idx), len(divs)), dtype=bool); VV = np.zeros((len(idx), len(divs)), dtype=np.int32)
        for k, M in enumerate(mats):
            R = S @ M
            if M.shape[1] > 1:
                EX[:, k] = ~np.any(R[:, 1:] != 0, axis=1)
            VV[:, k] = np.rint(-R[:, 0]).astype(np.int32)
        yield idx, divs, EX, VV

def distinct_count(EX, VV, mask):
    """per row: number of distinct values VV[row, k] over the columns k with EX and mask (mask: same shape, bool)"""
    A = np.where(EX & mask, VV, BIG); A = np.sort(A, axis=1)
    new = np.ones(A.shape, dtype=bool); new[:, 1:] = A[:, 1:] != A[:, :-1]
    return (new & (A != BIG)).sum(1)
