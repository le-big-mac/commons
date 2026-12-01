"""Role T23, after the reports: the third referee's multiset of twenty-two elements on Z_385 (from its ta_summary.out):
the exact number of signings that do not have sum 0 and are bad at some divisor > 1 of 385 (lib23).  ASSERTED: 8206."""
import numpy as np
import lib23
D = [0, 330, 155, 100, 255, 90, 256, 91, 136, 136, 357, 137, 17, 237, 348, 128, 63, 173, 64, 64, 219, 219]; n = 385
A = lib23.signs(22); v = np.zeros(A.shape[0], bool); by = {}
for d in lib23.divisors(n):
    if d == 1: continue
    ix = lib23.bad_at(D, d, A); ix = ix[A[ix].sum(axis=1, dtype=np.int16) != 0]; new = ix[~v[ix]]; v[ix] = True
    if len(new): by[d] = 2 * len(new)
c = 2 * int(v.sum()); assert len(D) == 22 and c == 8206
print('twenty-two elements on Z_385, classes modulo 5, 7, 11: %s, %s, %s: signings not of sum 0 bad at a divisor prime to 3: %d (ASSERTED: 8206); by the least divisor: %s' % (lib23.sizes(D, 5), lib23.sizes(D, 7), lib23.sizes(D, 11), c, by))
