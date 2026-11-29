"""agent3, 29 November 2026.  Exact counts for signings of a multiset on Z_L.
For a multiset D of r residues modulo L and a signing eps (r signs), Q(X) = sum eps_b X^b.  For each divisor d of L:
Q(zeta_d) is a rational integer iff Q mod Phi_d is a constant; then v_d := -Q(zeta_d).  V_eps = {v_d that exist}.
values(D, L) returns the dictionary v -> number of signings (of 2^r) with v in V_eps, by listing all signings.
All arithmetic is in integers (reduction modulo Phi_d by the integer vectors of X^j mod Phi_d)."""
import numpy as np
from fractions import Fraction as Fr
from math import comb
def divisors(n): return [d for d in range(1, n + 1) if n % d == 0]
def cyclo(n):
    """Phi_n as a list of integer coefficients, lowest first (by division of X^n - 1 by Phi_d, d | n, d < n)."""
    p = [-1] + [0] * (n - 1) + [1]
    for d in divisors(n):
        if d < n:
            q = cyclo(d); out = [0] * (len(p) - len(q) + 1); p = p[:]
            for i in range(len(out) - 1, -1, -1):
                c = p[i + len(q) - 1]; out[i] = c
                for j, qj in enumerate(q): p[i + j] -= c * qj
            assert all(x == 0 for x in p[:len(q) - 1]); p = out
    return p
_cache = {}
def redmat(d):
    """d x phi(d) integer matrix: row j = coefficients of X^j mod Phi_d."""
    if d in _cache: return _cache[d]
    phi = cyclo(d); k = len(phi) - 1; rows = []
    cur = [1] + [0] * (k - 1) if k > 0 else []
    for j in range(d):
        rows.append(cur[:])
        if k > 0:
            top = cur[-1]; cur = [0] + cur[:-1]
            if top:
                for i in range(k): cur[i] -= top * phi[i]
    _cache[d] = np.array(rows, dtype=np.int64).reshape(d, k); return _cache[d]
def values(D, L, chunk=1 << 16):
    D = list(D); r = len(D); divs = divisors(L); counts = {}
    mats = []
    for d in divs:
        B = np.zeros((r, d), dtype=np.int64)
        for i, b in enumerate(D): B[i, b % d] += 1
        mats.append(B @ redmat(d))          # r x phi(d): contribution of each element to Q mod Phi_d
    SENT = 10 ** 9
    for start in range(0, 1 << r, chunk):
        idx = np.arange(start, min(start + chunk, 1 << r), dtype=np.int64)
        A = 1 - 2 * ((idx[:, None] >> np.arange(r)[None, :]) & 1)      # signs
        vals = np.full((len(idx), len(divs)), SENT, dtype=np.int64)
        for k, M in enumerate(mats):
            rem = A @ M
            ok = np.all(rem[:, 1:] == 0, axis=1) if rem.shape[1] > 1 else np.ones(len(idx), dtype=bool)
            vals[ok, k] = -rem[ok, 0]
        vals.sort(axis=1)
        new = np.ones_like(vals, dtype=bool); new[:, 1:] = vals[:, 1:] != vals[:, :-1]
        sel = vals[new & (vals != SENT)]
        u, c = np.unique(sel, return_counts=True)
        for a, b in zip(u.tolist(), c.tolist()): counts[a] = counts.get(a, 0) + b
    return counts, r
def K(D, L):
    c, r = values(D, L)
    same = sum(n for v, n in c.items() if (v - r) % 2 == 0); other = sum(n for v, n in c.items() if (v - r) % 2)
    return Fr(same, 2 ** r), Fr(other, 2 ** r)
def P(k, v):
    """probability that k signs add up to v"""
    if k < 0 or abs(v) > k or (k + v) % 2: return Fr(0)
    return Fr(comb(k, (k + v) // 2), 2 ** k)
def share_bad(counts, r, m):
    """share of bad signings of: m - r copies of 0 together with D (whose counts are given)"""
    return sum(Fr(n, 2 ** r) * P(m - r, v) for v, n in counts.items())
if __name__ == '__main__':
    # known values
    print('Phi_15', cyclo(15))
    print('Prop O on Z_15 (581/512, K_other?):', K([1, 1, 11, 11, 12, 12, 3, 3, 9, 9], 15))
    print('pairs for 3 on Z_3 (9/8):', K([1, 1, 2, 2], 3))
    print('chain depth 2 on Z_9:', K([1, 1, 2, 2, 3, 3, 6, 6], 9))
    print('singles of 3 and 5 on Z_15:', K([5, 10, 3, 6, 9, 12], 15))
    for A, n, want in (([0, 0, 0, 1], 2, '3/4? (quarter attained: bad 3/4)'), ([0, 1, 2, 3, 9], 15, '8/32'), ([0, 0, 1, 1, 2, 2], 3, '22/64'), ([0, 1, 2], 3, '1/4')):
        c, r = values(A, n); print(A, 'on Z_%d' % n, 'bad share', Fr(c.get(0, 0), 2 ** r), 'want', want)
