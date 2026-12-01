# Referee: the two named multisets of twenty elements (R16a's Remarks E20' and U20), by the referee's counter
import numpy as np
from rl import *
Z1001 = [0, 0, 924, 847, 133, 420, 707, 994, 280, 567, 854, 140, 427, 714, 715, 429, 143, 858, 572, 286]
Z455 = [0, 196, 392, 133, 329, 70, 266, 7, 203, 399, 140, 336, 77, 273, 169, 65, 416, 312, 208, 104]
for n, A in ((1001, Z1001), (455, Z455)):
    m = 20
    bad = bad_all(A, n)
    sig = sums(m); F0 = sig == 0
    ds = [d for d in bad if d > 1]
    Np = np.zeros(1 << m, dtype=bool); E = np.zeros(1 << m, dtype=bool)
    for d in ds:
        Np |= bad[d]
        if d % 5: E |= bad[d]
    Np &= ~F0; E &= ~F0
    nmin = np.zeros(1 << m, dtype=np.int8); mins = {}
    for d in ds:
        mn = bad[d].copy()
        for d2 in ds:
            if d2 != d and d % d2 == 0: mn &= ~bad[d2]
        mn &= Np; mins[d] = mn; nmin += mn
    Exc = Np & (nmin >= 2)
    print("Z_%d: |N'| = %d, |E| = %d, |Exc| = %d" % (n, int(Np.sum()), int(E.sum()), int(Exc.sum())))
    for d in ds:
        c = int((bad[d] & ~F0).sum())
        if c: print("   bad at %d outside sum 0: %d signings, sums %s, top levels live: %s, minimal for %d" % (d, c, sorted(set(int(x) for x in sig[bad[d] & ~F0])), toplive(A, d), int(mins[d].sum())))
    for idx in np.nonzero(Exc)[0]:
        print("   in Exc: sum", int(sig[idx]), "minimal divisors", sorted(d for d in ds if mins[d][idx]))
    print("   levels live: 5:", live(A, 5, 1) if n % 5 == 0 else None, " 7:", live(A, 7, 1), " 11:", live(A, 11, 1) if n % 11 == 0 else None, " 13:", live(A, 13, 1))
