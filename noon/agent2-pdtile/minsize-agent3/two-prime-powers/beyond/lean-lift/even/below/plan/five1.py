# the first level of 5 alone, for even m: the largest number of signings with five equal class sums other than 0,
# over the lists of five even sizes with sum m (one full group that is all of B), in units of C(m, m/2);
# and the same for three classes (the term E of the Rules).  Exact integers; printed as quotients.
import sys
from math import comb
from itertools import combinations_with_replacement
def E(sizes):
    lo = min(sizes); tot = 0
    for v in range(2, lo + 1, 2):
        p = 1
        for s in sizes: p *= comb(s, (s + v) // 2)
        tot += 2 * p
    return tot
def parts(m, k, lo=2):
    if k == 1:
        if m >= lo: yield (m,)
        return
    for a in range(lo, m // k + 1, 2):
        for rest in parts(m - a, k - 1, a): yield (a,) + rest
for m in [int(a) for a in sys.argv[1:]]:
    Z = comb(m, m // 2)
    best5 = max((E(s), s) for s in parts(m, 5))
    heavy5 = E((2, 2, 2, 2, m - 8))
    best3 = max((E(s), s) for s in parts(m, 3))
    print(f"m={m:4d}  five classes: largest {best5[0]/Z:.5f} at {best5[1]}, heavy (m-8,2,2,2,2) {heavy5/Z:.5f};  three classes: largest {best3[0]/Z:.5f} at {best3[1]}")
