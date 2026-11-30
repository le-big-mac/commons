# Second look: W+(A) for the seven "other" structures of N_5 of fourteen elements (Lemma B (2): at most 14 + 420), every choice of Z.
import itertools
from math import comb
import numpy as np
import rfcount as rc
def el(g, t): return g + 5 * t          # group g (class modulo 5), subclass t, on Z_25; level 2 of 5 is the first live level
structs = {
 "(5,1,1,1,1) and (1,1,1,1,1)": [el(0, 0)] * 5 + [el(0, t) for t in range(1, 5)] + [el(1, t) for t in range(5)],
 "(3,1,1,1,1) twice": [el(0, 0)] * 3 + [el(0, t) for t in range(1, 5)] + [el(1, 0)] * 3 + [el(1, t) for t in range(1, 5)],
 "(3,3,1,1,1) and (1,1,1,1,1)": [el(0, 0)] * 3 + [el(0, 1)] * 3 + [el(0, t) for t in range(2, 5)] + [el(1, t) for t in range(5)],
 "(4,2,2,2,2) and two further": [el(0, 0)] * 4 + [el(0, t) for t in range(1, 5) for _ in (0, 1)] + [el(1, 0)] * 2,
 "(3,1,1,1,1), (1,1,1,1,1) and two further": [el(0, 0)] * 3 + [el(0, t) for t in range(1, 5)] + [el(1, t) for t in range(5)] + [el(2, 0)] * 2,
 "(2,2,2,2,2) and four further (one subclass)": [el(0, t) for t in range(5) for _ in (0, 1)] + [el(1, 0)] * 4,
 "(2,2,2,2,2) and four further (two subclasses)": [el(0, t) for t in range(5) for _ in (0, 1)] + [el(1, 0)] * 2 + [el(1, 1)] * 2,
 "(1,1,1,1,1) twice and four further": [el(0, t) for t in range(5)] + [el(1, t) for t in range(5)] + [el(2, 0)] * 4,
}
for name, A in structs.items():
    assert len(A) == 14
    NA, bs, s = rc.nprime(A, 25)
    tA = np.nonzero(NA)[0]
    n5 = int((bs[25] & (s != 0)).sum())
    best = (0, None)
    for Z in itertools.combinations(range(14), 4):
        tau = -sum(1 - 2 * ((tA >> k) & 1) for k in Z)
        wp = int(sum(comb(6, (6 + int(x)) // 2) + 1 for x in tau))
        if wp > best[0]: best = (wp, Z)
    print(name, ": |N'(A)| =", len(tA), ", bad at 25 outside F_0:", n5, ", largest W+ over the 1001 choices of Z:", best[0], "(the case bound without fourteen equal signs: 420)")
