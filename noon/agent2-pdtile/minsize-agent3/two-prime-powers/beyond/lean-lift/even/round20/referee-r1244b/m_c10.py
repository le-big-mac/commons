# Referee (main copy): three single multisets of sixteen elements, counted from the definition:
# (1) the text's c10 multiset (vector (4,3,3,3,3) at 5, (4,4,4,1,1,1,1) at 7): N' should be the 2 signings of Lemma H44 (c);
# (2) the text's W = 584 multiset on Z_35; (3) my hand-built multiset on Z_5005 with N_5 empty.
import itertools
import numpy as np
from f8_t import bad_at, divisors, live5, signs
S8 = signs(8)
TOT = S8.sum(1)[:, None] + S8.sum(1)[None, :]
WT = {0: 6, 2: 4, -2: 4, 4: 1, -4: 1}
for name, n, A in [("text c10", 35, [0, 15, 30, 10, 11, 26, 6, 32, 12, 27, 18, 33, 13, 4, 19, 34]),
                   ("text W = 584", 35, [0, 0, 0, 0, 15, 15, 16, 16, 31, 31, 32, 32, 33, 33, 34, 34]),
                   ("referee, N_5 empty", 5005, [2640, 275, 4280, 3280, 2280, 1280, 280, 3570, 1855, 140, 3430, 1715, 1001, 2002, 3003, 4004])]:
    by = {}
    acc = np.zeros((256, 256), dtype=bool)
    for e in divisors(n):
        if e > 1:
            b = bad_at(A, e, 8) & (TOT != 0)
            if b.any(): by[e] = int(b.sum())
            acc |= b
    i1, fulls, rest = live5(A, n)
    n5 = int((bad_at(A, 5 ** i1, 8) & (TOT != 0)).sum()) if i1 else 0
    ii, jj = np.nonzero(acc)
    R = np.hstack([S8[ii], S8[jj]])
    sums = sorted(set(int(x) for x in R.sum(1)))
    best = (0, None)
    for Y in itertools.combinations(range(16), 4):
        W = sum(WT[int(t)] for t in -R[:, list(Y)].sum(1))
        if W > best[0]: best = (W, [A[y] for y in Y])
    print(name, "Z_%d" % n, A, ": |N'| =", int(acc.sum()), "; |N_5| =", n5, "; level of 5:", (i1, fulls, rest),
          "; sums of the signings of N':", sums, "; bad outside F_0 by divisor:", by, "; largest W over all Y:", best)
