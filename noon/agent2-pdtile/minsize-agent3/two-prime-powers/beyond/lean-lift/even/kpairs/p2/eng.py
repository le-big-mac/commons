"""Exact engine, written here from the definitions.  A decoration D is a list of residues modulo L (L odd).
For every signing eps (all 2^r) and every divisor d of L: Q_eps(X) = sum eps_b X^b is reduced modulo the cyclotomic
polynomial Phi_d; v_d exists iff the remainder is a constant c, and then v_d = -c.  Integers only."""
import numpy as np
from fractions import Fraction as Fr
from functools import lru_cache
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
def polydiv_exact(a, b):
    a = list(a); q = [0] * (len(a) - len(b) + 1)
    for i in range(len(q) - 1, -1, -1):
        q[i] = a[i + len(b) - 1] // b[-1]
        for j, bj in enumerate(b): a[i + j] -= q[i] * bj
    assert all(x == 0 for x in a); return q
@lru_cache(None)
def cyclo(n):
    # Phi_n = (X^n - 1) / prod_{d | n, d < n} Phi_d ; coefficients low to high
    a = [-1] + [0] * (n - 1) + [1]
    for d in divisors(n):
        if d < n: a = polydiv_exact(a, cyclo(d))
    return tuple(a)
@lru_cache(None)
def powers_mod(n, L):
    # rows: X^b mod Phi_n for b = 0..L-1, as integer vectors of length phi(n) (at least 1)
    phi = cyclo(n); deg = len(phi) - 1
    rows = []; cur = [0] * deg; cur[0] = 1
    if deg == 0: raise ValueError
    for b in range(L):
        rows.append(tuple(cur))
        top = cur[-1]; cur = [0] + cur[:-1]
        if top:
            for j in range(deg): cur[j] -= top * phi[j]
    return np.array(rows, dtype=np.int16)
_signs = {}
def signs(r):
    if r not in _signs:
        idx = np.arange(1 << r, dtype=np.int64)[:, None]
        _signs[r] = (1 - 2 * ((idx >> np.arange(r)) & 1)).astype(np.int16)
    return _signs[r]
def values(D, L, ds=None):
    """returns dict d -> (exists (bool array over signings), v (int array, meaningful where exists))"""
    r = len(D); S = signs(r); out = {}
    for d in (ds if ds is not None else divisors(L)):
        R = powers_mod(d, L)[[b % L for b in D], :] if r else np.zeros((0, len(cyclo(d)) - 1), dtype=np.int16)
        V = S @ R
        ex = np.all(V[:, 1:] == 0, axis=1) if V.shape[1] > 1 else np.ones(1 << r, dtype=bool)
        out[d] = (ex, -V[:, 0].astype(np.int32))
    return out
def k_same(D, L, vals=None):
    """exact K_same = E #{v in V_eps : v = r mod 2} as a Fraction, and K_other"""
    r = len(D); vals = vals or values(D, L); n = 1 << r
    BIG = 10**6; cols = []
    for d, (ex, v) in vals.items(): cols.append(np.where(ex, v, BIG))
    A = np.sort(np.stack(cols, axis=1), axis=1)
    new = np.ones_like(A, dtype=bool); new[:, 1:] = A[:, 1:] != A[:, :-1]
    good = new & (A != BIG)
    same = good & ((A - r) % 2 == 0); other = good & ((A - r) % 2 != 0)
    return Fr(int(same.sum()), n), Fr(int(other.sum()), n)
def new_event(vals, d, r):
    """N_d: v_d exists, has the parity of r, and differs from v_{d/p} for every prime p | d (not existing counts as different)"""
    ex, v = vals[d]; ev = ex & ((v - r) % 2 == 0)
    for p in prime_factors(d):
        e2, v2 = vals[d // p]; ev &= ~(e2 & (v2 == v))
    return ev
if __name__ == "__main__":
    # checks against values quoted in the texts
    print("Z_5 {1,2,3,4}:", k_same([1, 2, 3, 4], 5))
    D = [7, 14, 21, 28, 5, 10, 15, 20, 25, 30]; print("ten singles on Z_35:", k_same(D, 35), "(brief: 257/256)")
    C5 = [1, 1, 2, 2, 3, 3, 4, 4]; print("chain of pairs for 5, depth 1:", k_same(C5, 5), "(1 + 1/128 =", Fr(129, 128), ")")
    C25 = [1, 1, 2, 2, 3, 3, 4, 4] + [5, 5, 10, 10, 15, 15, 20, 20]; print("chain for 5, depth 2 on Z_25:", k_same(C25, 25), " formula 1 + (1/120)(1 - 2^-8) =", 1 + Fr(1, 120) * (1 - Fr(1, 256)))
    print("pairs at 0..2 mod 3 chain Z_3 {1,1,2,2}:", k_same([1, 1, 2, 2], 3), "(1 + 1/8)")
