# least.py -- T18's multiset of Theorem R: the bad signings by the least divisor at which each is bad (rc.py).
import numpy as np
from rc import *
n = 2835
B = [244, 244, 252, 252, 651, 651, 1215, 1215, 1647, 1647, 1755, 1755, 1784, 1784, 2598, 2598, 2691, 2691]
tab = bad_table(B, n)
first = np.zeros(1 << 18, dtype=np.int64)
for d in divisors(n):
    first[tab[d] & (first == 0)] = d
vals, cnts = np.unique(first[first > 0], return_counts=True)
print('Z_%d %s: %d bad signings of %d; by the least divisor: %s' % (n, B, int((first > 0).sum()), 1 << 18, dict(zip(vals.tolist(), cnts.tolist()))))
# a second count of the same multiset that uses no tensor basis: Phi_d by exact division, x^r mod Phi_d by recurrence
def polydiv(a, b):
    a = a[:]
    q = [0] * (len(a) - len(b) + 1)
    for i in range(len(a) - len(b), -1, -1):
        q[i] = a[i + len(b) - 1] // b[-1]
        for j, c in enumerate(b):
            a[i + j] -= q[i] * c
    assert not any(a)
    return q
phi = {}
for d in divisors(n):
    p = [-1] + [0] * (d - 1) + [1]
    for e in divisors(d):
        if e < d:
            p = polydiv(p, phi[e])
    phi[d] = p
total = np.zeros(1 << 18, dtype=bool)
ar = np.arange(18)
idx = np.arange(1 << 18)
signs = (((idx[:, None] >> ar) & 1) * 2 - 1).astype(np.int32)
for d in divisors(n):
    P = np.array(phi[d][:-1], dtype=np.int64)
    deg = len(P)
    need = {b % d for b in B}
    rows = {}
    v = np.zeros(deg, dtype=np.int64)
    v[0] = 1
    for r in range(d):
        if r in need:
            rows[r] = v.copy()
        top = v[-1]
        v = np.roll(v, 1)
        v[0] = 0
        v -= top * P
    V = np.stack([rows[b % d] for b in B]).astype(np.int32)
    bad = np.ones(1 << 18, dtype=bool)
    for col in range(deg):
        if not bad.any():
            break
        sub = np.nonzero(bad)[0]
        bad[sub[(signs[sub] @ V[:, col]) != 0]] = False
    assert (bad == tab[d]).all(), d
    total |= bad
print('second count (cyclotomic polynomials, no tensor basis, no screen): %d bad signings; the two counts agree at every divisor' % int(total.sum()))
