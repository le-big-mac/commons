# The sum of Lemma S1086 (a) for S_X on referee r1086a's built multiset (its second report: 6944 = 6720 + 8*28), recounted:
# X = [51, 51, 66, 66, 102, 102, 33, 33, 69, 69], Z = [35, 35, 35, 35, 50, 50] on Z_105 (Y is eight times 70 and plays no part).
# N'(X u Z) over all signings of the sixteen elements, at the divisors 5, 7, 35 (exact, integer forms); weight p(8, sigma on Z).
import numpy as np
from lib86 import *
M = 35
X = [51, 51, 66, 66, 102, 102, 33, 33, 69, 69]; Z = [35, 35, 35, 35, 50, 50]
assert all(x % 3 == 0 for x in X) and all(z % 3 == 2 for z in Z)
A = [a % M for a in X + Z]
bt = badtable(A, M, [5, 7, 35]); S = signs(16); sm = S.sum(axis=1)
bad = bt[5] | bt[7] | bt[35]
N = np.flatnonzero(bad & (sm != 0))
sz = S[:, 10:].sum(axis=1)
tot = sum(p(8, int(sz[i])) for i in N)
n5 = int((bt[5] & (sm != 0)).sum())
w5 = sum(p(8, int(sz[i])) for i in np.flatnonzero(bt[5] & (sm != 0)))
print("X u Z of referee r1086a's built multiset on Z_105: |N'| = %d (bad at 5: %d); the sum of (a) for S_X = %d = %d (the signings bad at 5) + %d (the others)" % (len(N), n5, tot, w5, tot - w5))
assert tot == 6944 and w5 == 6720 and len(N) - n5 == 8 and tot - w5 == 8 * 28 and tot <= 7280
print("ASSERTED: 6944 = 6720 + 8*28, at most 7280")
