"""R14a: a count of my own, sharing no code with lib18.py: the number of bad signings of a multiset B on Z_n from the definition.
For every divisor d of n: Phi_d(x) by exact division of x^d - 1 by the Phi_e, e | d, e < d (integer polynomials); the rows
x^j mod Phi_d(x), j < d, by the recurrence x^(j+1) = x * x^j reduced with the monic Phi_d; a signing is bad at d iff the signed sum
of the rows of its elements is the zero vector (the powers x^j, j < phi(d), are a basis of Z[zeta_d]).  All signings with first sign +,
in blocks; the matrix products are done in float64 on integers far below 2^53, so they are exact.
usage: recount_own.py n b1,b2,..."""
import sys
import numpy as np
n = int(sys.argv[1]); B = [int(x) for x in sys.argv[2].split(',')]; m = len(B)
def polydiv(num, den):
    num = list(num); out = [0] * (len(num) - len(den) + 1)
    for i in range(len(out) - 1, -1, -1):
        c = num[i + len(den) - 1] // den[-1]; out[i] = c
        for j, dj in enumerate(den): num[i + j] -= c * dj
    assert all(v == 0 for v in num), 'not divisible'
    return out
PHI = {}
def phi_poly(d):
    if d not in PHI:
        p = [-1] + [0] * (d - 1) + [1]
        for e in range(1, d):
            if d % e == 0: p = polydiv(p, phi_poly(e))
        PHI[d] = p
    return PHI[d]
def rows(d):
    ph = phi_poly(d); k = len(ph) - 1; R = np.zeros((d, k), dtype=np.int64); cur = np.zeros(k, dtype=np.int64); cur[0] = 1 if k > 0 else 0
    low = np.array(ph[:k], dtype=np.int64)
    for j in range(d):
        R[j] = cur; top = cur[k - 1]; nxt = np.zeros(k, dtype=np.int64); nxt[1:] = cur[:-1]; nxt -= top * low; cur = nxt
    return R
idx = np.arange(1 << (m - 1), dtype=np.int64)
A = np.ones((len(idx), m), dtype=np.float64); A[:, 1:] = 1 - 2 * ((idx[:, None] >> np.arange(m - 1)[None, :]) & 1)
bad = np.zeros(len(idx), dtype=bool); first = {}
for d in [d for d in range(1, n + 1) if n % d == 0]:
    if d == 1: here = A.sum(axis=1) == 0
    else:
        V = rows(d)[np.array(B) % d].astype(np.float64); assert np.abs(V).max() < 2 ** 20
        here = np.zeros(len(idx), dtype=bool)
        for s in range(0, len(idx), 16384): here[s:s + 16384] = ~np.any(A[s:s + 16384] @ V != 0, axis=1)
    first[d] = 2 * int((here & ~bad).sum()); bad |= here
tot = 2 * int(bad.sum()); zero = 2 * int((A.sum(axis=1) == 0).sum())
print('recount_own: Z_%d %s: %d bad signings of %d; %d of sum 0; %d outside sum 0; by the least divisor: %s' % (n, B, tot, 2 ** m, zero, tot - zero, {d: c for d, c in first.items() if c}))
