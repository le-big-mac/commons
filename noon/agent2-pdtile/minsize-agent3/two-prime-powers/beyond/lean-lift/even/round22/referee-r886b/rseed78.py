# Referee: the built multiset of sixteen elements with N_5 empty and 78 signings in N', by least divisor.
import random
import numpy as np
import rlib
from runion import info, check16

A = [5, 140, 385, 1001, 1005, 1715, 1855, 2002, 2005, 3003, 3005, 3430, 3465, 4004, 4005, 4010]
n = 5005
idx, n5, lv = info(A, n)
print("on Z_5005:", A, "|N'| =", len(idx), "|N_5| =", len(n5), "live levels of 5:", lv)
for q in (5, 7, 11, 13):
    print("  classes modulo", q, ":", sorted((len(v) for v in rlib.classes(A, q).values()), reverse=True))
Np, bm = rlib.nprime(A, n)
seen = np.zeros(1 << 16, dtype=bool)
first = {}
for d in sorted(bm):
    new = bm[d] & Np & ~seen
    if new.sum():
        first[d] = int(new.sum())
    seen |= bm[d]
print("  N' by least divisor:", first)
check16(A, n, random.Random(1), True)
print("  check16 passed (U16 (i), Remark N16')")
