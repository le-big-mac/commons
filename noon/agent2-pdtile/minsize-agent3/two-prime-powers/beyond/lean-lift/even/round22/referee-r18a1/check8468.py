# The class of eighteen with |Z(C)| = 8468 once more, in floating point from the definition (no code shared with the
# exact criterion beyond the list of divisors): the sums  sum_b eps_b z^b  for every signing and every divisor.
import numpy as np
import reflib as L
n = 1215
C = [71, 137, 176, 218, 260, 260, 320, 320, 368, 464, 557, 662, 704, 785, 785, 854, 866, 1193]
m = len(C)
tab = {}
for d in L.divisors(n):
    a = np.zeros(1 << m, dtype=bool)
    a[L.float_bad(C, n, d)] = True
    tab[d] = a
    ex = np.zeros(1 << m, dtype=bool)
    ex[L.bad_at(C, d)] = True
    assert np.array_equal(a, ex), d
es = [d for d in tab if d % 3]
Z = np.zeros(1 << m, dtype=bool)
for e in es:
    up = np.zeros(1 << m, dtype=bool)
    for d in tab:
        if d % 3 == 0 and d // 3 ** L.v3(d) == e:
            up |= tab[d]
    low = np.zeros(1 << m, dtype=bool)
    for g in es:
        if e % g == 0:
            low |= tab[g]
    Z |= up & ~low
bad = np.zeros(1 << m, dtype=bool)
for d in tab:
    bad |= tab[d]
print("Z_%d %s: |Z(C)| = %d by floating point, the bad sets equal to the exact ones at every divisor; bad signings outside sum 0: %d; 3-split %s; classes modulo 5: %s" % (
    n, C, int(Z.sum()), int((bad & ~tab[1]).sum()), [len(c) for c in L.split3(C)[1]], sorted([sum(1 for x in C if x % 5 == r) for r in range(5)], reverse=True)))
assert int(Z.sum()) == 8468
