"""Exact tools, written here from the definitions (nothing imported from other folders).
A decoration is a list of residues modulo L (L odd).  For every signing eps (all 2^r) and every divisor d of L,
Q_eps(zeta_d) is computed as the remainder of sum eps_b X^(b mod d) modulo the cyclotomic polynomial Phi_d
(integer arithmetic); v_d exists iff the remainder is a constant, which is then -v_d."""
import numpy as np
from fractions import Fraction as Fr

def divisors(n): return [d for d in range(1, n + 1) if n % d == 0]
def pdiv(num, den):          # exact division of integer polynomials (lists, low to high), den monic
    num = num[:]; q = [0] * (len(num) - len(den) + 1)
    for i in range(len(q) - 1, -1, -1):
        c = num[i + len(den) - 1]; q[i] = c
        if c:
            for j, dj in enumerate(den): num[i + j] -= c * dj
    assert not any(num), "division not exact"
    return q
_cy = {}
def cyclo(n):
    if n not in _cy:
        p = [-1] + [0] * (n - 1) + [1]
        for e in divisors(n):
            if e < n: p = pdiv(p, cyclo(e))
        _cy[n] = p
    return _cy[n]
_rm = {}
def redmat(d):               # row x: coefficients of X^x mod Phi_d, x = 0..d-1
    if d not in _rm:
        ph = cyclo(d); f = len(ph) - 1
        M = np.zeros((d, f), dtype=np.int64); cur = [0] * f; cur[0] = 1
        for x in range(d):
            M[x] = cur
            top = cur[-1]; cur = [0] + cur[:-1]
            if top:
                for j in range(f): cur[j] -= top * ph[j]
        _rm[d] = M
    return _rm[d]
def signs(r):
    idx = np.arange(1 << r, dtype=np.int64)[:, None]
    return (1 - 2 * ((idx >> np.arange(r)) & 1)).astype(np.int64)
def remainder(S, elems, cols, d):
    """S: all signings (2^r x r); elems: residues; cols: their sign columns; returns the remainders (2^r x phi(d))"""
    if not elems: return np.zeros((S.shape[0], len(cyclo(d)) - 1), dtype=np.int64)
    M = redmat(d)
    return S[:, cols] @ M[[b % d for b in elems]]
def value(S, elems, cols, d):
    R = remainder(S, elems, cols, d)
    ex = ~np.any(R[:, 1:] != 0, axis=1) if R.shape[1] > 1 else np.ones(S.shape[0], dtype=bool)
    return ex, -R[:, 0]
def flat(S, elems, cols, d):
    R = remainder(S, elems, cols, d)
    return ~np.any(R != 0, axis=1)
BIG = 10**9
def count_distinct(cols_list):
    """cols_list: list of (mask, values); number of distinct values over the entries with mask, per signing"""
    if not cols_list: return 0
    A = np.stack([np.where(m, v, BIG) for m, v in cols_list], axis=1)
    A.sort(axis=1)
    c = (A[:, 0] != BIG).astype(np.int64)
    for j in range(1, A.shape[1]):
        c += ((A[:, j] != BIG) & (A[:, j] != A[:, j - 1]))
    return c
def allvalues(S, D, L, cols=None):
    cols = list(range(len(D))) if cols is None else cols
    return {d: value(S, D, cols, d) for d in divisors(L)}
def ksame(D, L):
    r = len(D); S = signs(r); V = allvalues(S, D, L)
    c = count_distinct([(ex & ((v - r) % 2 == 0), v) for ex, v in V.values()])
    return Fr(int(c.sum()), 1 << r)
if __name__ == "__main__":
    # values quoted in the texts: fours on Z_3: 1 + 17/128; chain of pairs depth 2 on Z_9: 37/32; Proposition O for q = 5
    print(ksame([1] * 4 + [2] * 4, 3), ksame([1, 1, 2, 2, 3, 3, 6, 6], 9))
    q = 5; D = [10, 10, 5, 5] + [3, 3, 6, 6, 9, 9]   # pairs at x1 = 10 (1 mod 3, 0 mod 5)...
    D = [1, 1, 11, 11, 12, 12, 3, 3, 9, 9]           # A = 1: x1 = 1, x2 = 11; classes 2, 3, 4 mod 5 at 12, 3, 9
    print(ksame(D, 15), Fr(1) + Fr(1, 8) + 2 * Fr(1, 4**4) + 2 * Fr(1, 4**5))
    print(ksame([3, 5, 6, 9, 10, 12], 15))
