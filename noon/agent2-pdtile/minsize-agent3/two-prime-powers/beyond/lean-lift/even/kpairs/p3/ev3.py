"""Exact evaluator, written here from the definitions (role P3).  Q_eps(zeta_d) as the remainder of
sum eps_b X^b modulo the cyclotomic polynomial Phi_d, in exact integers, for all 2^r signings at once."""
import numpy as np
from math import gcd
NONE = 10**6          # marks "v_d does not exist"
def divisors(n): return [d for d in range(1, n + 1) if n % d == 0]
def prime_factors(n):
    out = []; p = 2
    while p * p <= n:
        if n % p == 0:
            out.append(p)
            while n % p == 0: n //= p
        p += 1
    if n > 1: out.append(n)
    return out
_PHI = {}
def pdiv(a, b):
    """exact quotient of integer polynomials (lists, low degree first), b monic"""
    a = a[:]; q = [0] * (len(a) - len(b) + 1)
    for i in range(len(a) - len(b), -1, -1):
        c = a[i + len(b) - 1]; q[i] = c
        for j, bj in enumerate(b): a[i + j] -= c * bj
    assert all(x == 0 for x in a)
    return q
def cyclo(d):
    if d not in _PHI:
        num = [-1] + [0] * (d - 1) + [1]
        for e in divisors(d):
            if e < d: num = pdiv(num, cyclo(e))
        _PHI[d] = num
    return _PHI[d]
_RED = {}
def redmat(d):
    """matrix (d x phi(d)): row b = coefficients of X^b mod Phi_d"""
    if d not in _RED:
        phi = cyclo(d); n = len(phi) - 1
        rows = []; cur = [1] + [0] * (n - 1) if n > 0 else []
        for b in range(d):
            rows.append(cur[:])
            top = cur[-1]; cur = [0] + cur[:-1]          # multiply by X
            for j in range(n): cur[j] -= top * phi[j]    # subtract top * (Phi - X^n)
        _RED[d] = np.array(rows, dtype=np.int64)
    return _RED[d]
def signings(r):
    idx = np.arange(2**r, dtype=np.int64)[:, None]
    return (1 - 2 * ((idx >> np.arange(r)) & 1)).astype(np.int64)
def coeffs(S, cols, elems, d):
    """S: all signings (2^r x r); cols: the columns used; elems: their residues.  Returns the coefficient array of
    sum eps_b X^b mod Phi_d, shape (2^r, phi(d))"""
    R = redmat(d)
    if len(cols) == 0: return np.zeros((S.shape[0], R.shape[1]), dtype=np.int64)
    return S[:, cols] @ R[[e % d for e in elems], :]
def value(S, cols, elems, d):
    """v_d for every signing (NONE where it does not exist)"""
    C = coeffs(S, cols, elems, d)
    ok = (C[:, 1:] == 0).all(axis=1)
    return np.where(ok, -C[:, 0], NONE)
def flat(S, cols, elems, d):
    return (coeffs(S, cols, elems, d) == 0).all(axis=1)
def count_distinct(vals, mask):
    """vals, mask: (n_signings, k).  number of distinct vals[i, j] with mask[i, j], per row"""
    if vals.shape[1] == 0: return np.zeros(vals.shape[0], dtype=np.int64)
    a = np.where(mask, vals, NONE); a = np.sort(a, axis=1)
    cnt = (a[:, 0] != NONE).astype(np.int64)
    if a.shape[1] > 1: cnt += ((a[:, 1:] != a[:, :-1]) & (a[:, 1:] != NONE)).sum(axis=1)
    return cnt
def isin_rows(x, vals, mask):
    """x: (n,), vals/mask: (n, k): is x[i] among the masked vals[i, :]"""
    if vals.shape[1] == 0: return np.zeros(x.shape[0], dtype=bool)
    return ((vals == x[:, None]) & mask).any(axis=1)
if __name__ == '__main__':
    from fractions import Fraction as Fr
    def K_same(D, L):
        r = len(D); S = signings(r); ds = divisors(L)
        V = np.stack([value(S, list(range(r)), D, d) for d in ds], axis=1)
        m = (V != NONE) & ((V - r) % 2 == 0)
        return Fr(int(count_distinct(V, m).sum()), 2**r)
    # known values (E1's text, its section 3): the fours on Z_3: 145/128; {3,5,6,9,10,12} on Z_15: 17/16; ten single elements on Z_35: 257/256
    print('fours on Z_3:', K_same([1, 1, 1, 1, 2, 2, 2, 2], 3), ' expected 145/128')
    print('{3,5,6,9,10,12} on Z_15:', K_same([3, 5, 6, 9, 10, 12], 15), ' expected 17/16')
    print('ten single elements on the axes of Z_35:', K_same([7, 14, 21, 28, 5, 10, 15, 20, 25, 30], 35), ' expected 257/256')
    print('two pairs on Z_3:', K_same([1, 1, 2, 2], 3), ' (1 + 1/8)')
    D = [1, 1, 2, 2] + [3 * x for x in [1, 1, 2, 2, 3, 3, 4, 4]]
    print('Proposition O for q = 5 on Z_15 (pairs at 1, 2 mod 3 in the class 0 mod 5?):', K_same([10, 10, 5, 5, 3, 3, 6, 6, 9, 9, 12, 12], 15), ' expected 581/512')
