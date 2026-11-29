"""Exact tools, written here from the definitions.  Q_eps(zeta_d) is the remainder of sum eps_b X^(b mod d) modulo
the cyclotomic polynomial Phi_d (monic, integer coefficients); the value v_d exists iff the remainder is a constant
c, and then v_d = -c.  All signings at once, exact integers (numpy int64; the entries stay below 2^20)."""
import numpy as np
from fractions import Fraction as Fr
from functools import lru_cache
def divisors(n): return [d for d in range(1, n + 1) if n % d == 0]
def pdiv(a, b):               # exact division of integer polynomials (lists, low degree first), b monic
    a = a[:]; q = [0] * (len(a) - len(b) + 1)
    for i in range(len(a) - len(b), -1, -1):
        c = a[i + len(b) - 1]; q[i] = c
        if c:
            for j, bj in enumerate(b): a[i + j] -= c * bj
    assert not any(a), "not divisible"
    return q
@lru_cache(None)
def phi_poly(d):
    p = [-1] + [0] * (d - 1) + [1]
    for e in divisors(d):
        if e < d: p = pdiv(p, list(phi_poly(e)))
    return tuple(p)
@lru_cache(None)
def rem_table(d):             # row b: X^b mod Phi_d, as a vector of length deg Phi_d
    ph = list(phi_poly(d)); n = len(ph) - 1
    R = np.zeros((d, max(n, 1)), dtype=np.int64)
    if d == 1:
        R[0, 0] = 1; return R
    cur = [1] + [0] * (n - 1)
    for b in range(d):
        R[b, :] = cur
        top = cur[-1]; cur = [0] + cur[:-1]
        if top:
            for j in range(n): cur[j] -= top * ph[j]
    return R
def signs(r): return (((np.arange(1 << r)[:, None] >> np.arange(r)) & 1) * 2 - 1).astype(np.int64)
def ev(S, res, d, idx=None):  # the matrix of remainders of the signed sum over the elements idx, at d
    res = np.asarray(res, dtype=np.int64)
    if idx is None: idx = np.arange(len(res))
    idx = np.asarray(idx, dtype=np.int64)
    if len(idx) == 0: return np.zeros((S.shape[0], rem_table(d).shape[1]), dtype=np.int64)
    return S[:, idx] @ rem_table(d)[res[idx] % d]
def value(M):                 # (exists, v) from a remainder matrix
    ex = ~np.any(M[:, 1:] != 0, axis=1) if M.shape[1] > 1 else np.ones(M.shape[0], dtype=bool)
    return ex, -M[:, 0]
def vanishes(M): return ~np.any(M != 0, axis=1)
BIG = 1 << 40
def count_distinct(vals, exs, parity=None, exclude=None):
    """vals, exs: lists of arrays (one per divisor).  Number of distinct values per signing, among those that exist,
    optionally only those of a parity (0/1) and different from the array exclude."""
    A = np.stack(vals, axis=1).copy(); E = np.stack(exs, axis=1).copy()
    if parity is not None: E &= ((A - parity) % 2 == 0)
    if exclude is not None: E &= (A != exclude[:, None])
    A[~E] = BIG; A.sort(axis=1)
    new = np.ones_like(A, dtype=bool); new[:, 1:] = A[:, 1:] != A[:, :-1]
    return np.sum(new & (A != BIG), axis=1)
def all_values(D, L, S=None):
    if S is None: S = signs(len(D))
    out = {}
    for d in divisors(L): out[d] = value(ev(S, D, d))
    return out
def K_same(D, L, S=None):
    r = len(D)
    if S is None: S = signs(r)
    av = all_values(D, L, S)
    c = count_distinct([av[d][1] for d in av], [av[d][0] for d in av], parity=r % 2)
    return Fr(int(c.sum()), 1 << r)
def K_other(D, L, S=None):
    r = len(D)
    if S is None: S = signs(r)
    av = all_values(D, L, S)
    c = count_distinct([av[d][1] for d in av], [av[d][0] for d in av], parity=(r + 1) % 2)
    return Fr(int(c.sum()), 1 << r)
if __name__ == "__main__":
    # values known from the texts
    print("fours on Z_3 {1,1,1,1,2,2,2,2}:", K_same([1]*4 + [2]*4, 3), "(145/128)")
    print("{3,5,6,9,10,12} on Z_15:", K_same([3,5,6,9,10,12], 15), "(17/16)")
    print("{1,2} on Z_3, K_other:", K_other([1,2], 3), "(1/2)")
    print("chain of pairs depth 2 on Z_9:", K_same([1,1,2,2,3,3,6,6], 9), "(37/32)")
    D = [6,6,18,18,27,27,164,164,244,244,246,246,297,297,333,333]
    print("third text, Z_405, 16 elements:", K_same(D, 405), "(38529/32768)")
    print("{1,3,4,6,7} on Z_9:", K_same([1,3,4,6,7], 9), "(9/8 claimed here)")
    q = 5; D = [1,1,2,2] ; 
    print("Prop O q=5 (pairs at 6,6? built):", K_same([6,6,11,11,3,3,9,9,12,12][:10], 15))
