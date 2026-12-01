# Fact Q3 of the referee (sums of at most three roots of unity of an order e prime to 6 are different for different multisets),
# asserted exactly for every multiset of at most three residues modulo e, e in a list.
import itertools, sys
import numpy as np
from rf_lib import *
for e in (5, 7, 11, 13, 25, 35, 49, 55, 65, 77, 85, 91, 119):
    V = vmatrix(list(range(e)), e)
    seen = {}; n = 0; clash = 0
    for k in range(4):
        for ms in itertools.combinations_with_replacement(range(e), k):
            s = np.zeros(V.shape[1], dtype=np.int64)
            for r in ms: s += V[r]
            key = s.tobytes(); n += 1
            if key in seen: clash += 1; print("CLASH", e, ms, seen[key])
            else: seen[key] = ms
    print("e = %d: %d multisets of at most three residues, %d equal sums of different multisets" % (e, n, clash), flush=True)
