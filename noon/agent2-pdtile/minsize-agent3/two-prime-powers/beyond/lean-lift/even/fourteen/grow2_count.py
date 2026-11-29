"""agent3, 29 November 2026.  The exact counter of grow2.py alone (the signings taken in pieces)."""
import numpy as np
import eng
from count14 import red
def count_big(B, n, piece=1 << 15):
    r = len(B); mats = []
    for d in eng.divisors(n):
        M = np.zeros((r, d), dtype=np.float64)
        for i, b in enumerate(B): M[i, b % d] += 1
        mats.append(M @ red(d))
    tot = 0; sh = np.arange(r - 1)[None, :]
    for s in range(0, 1 << (r - 1), piece):
        idx = np.arange(s, min(s + piece, 1 << (r - 1)), dtype=np.int64)
        A = np.ones((len(idx), r), dtype=np.float64); A[:, 1:] = 1 - 2 * ((idx[:, None] >> sh) & 1)
        bad = np.zeros(len(idx), dtype=bool)
        for M in mats: bad |= ~np.any((A @ M) != 0, axis=1)
        tot += int(bad.sum())
    return 2 * tot
