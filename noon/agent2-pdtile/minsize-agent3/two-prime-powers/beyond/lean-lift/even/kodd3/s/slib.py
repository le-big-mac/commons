"""Own code, from the definitions.  A decoration D on Z_L is a list of residues (a multiset).  For a signing eps and a
divisor d of L, Q_eps(zeta_d) = sum_b eps_b zeta_d^b; the value v_d exists and equals v iff Q = -v, an integer.  Decided
exactly: the remainder of sum_b eps_b X^(b mod d) modulo the cyclotomic polynomial Phi_d is the constant -v.
All signings are listed (2^r rows); small integers are carried exactly in float64."""
import numpy as np
from functools import lru_cache

def divisors(n): return [d for d in range(1, n + 1) if n % d == 0]
def factor(n):
    out = {}; p = 2
    while p * p <= n:
        while n % p == 0: out[p] = out.get(p, 0) + 1; n //= p
        p += 1
    if n > 1: out[n] = out.get(n, 0) + 1
    return out
def polydiv_exact(a, b):
    a = list(a); q = [0] * (len(a) - len(b) + 1)
    for i in range(len(q) - 1, -1, -1):
        q[i] = a[i + len(b) - 1]
        for j, bj in enumerate(b): a[i + j] -= q[i] * bj
    assert not any(a)
    return q
@lru_cache(None)
def cyclo(d):
    num = [-1] + [0] * (d - 1) + [1]          # X^d - 1
    for e in divisors(d)[:-1]: num = polydiv_exact(num, cyclo(e))
    return tuple(num)
@lru_cache(None)
def redmat(d):
    """d x phi(d) integer matrix: row k = coefficients of X^k mod Phi_d"""
    phi = cyclo(d); m = len(phi) - 1
    R = np.zeros((d, m)); cur = [0] * m; cur[0] = 1
    for k in range(d):
        R[k, :] = cur
        top = cur[m - 1]; cur = [0] + cur[:m - 1]
        if top: cur = [c - top * phi[i] for i, c in enumerate(cur)]
    assert np.abs(R).max() < 2**30
    return R
@lru_cache(None)
def signings(r):
    idx = np.arange(1 << r, dtype=np.int64)
    S = np.empty((1 << r, r))
    for j in range(r): S[:, j] = 1 - 2 * ((idx >> j) & 1)
    return S
def reduce_all(D, d, extra=None):
    """rows: signings; returns the matrix of remainders (2^r x phi(d)) of sum eps_b X^(b mod d) modulo Phi_d"""
    r = len(D); R = redmat(d)
    P = np.stack([R[b % d] for b in D])        # r x phi(d)
    return signings(r) @ P
def values(D, d):
    """(exists, v) for every signing"""
    M = reduce_all(D, d)
    ex = ~np.any(M[:, 1:] != 0, axis=1) if M.shape[1] > 1 else np.ones(M.shape[0], dtype=bool)
    return ex, np.rint(-M[:, 0]).astype(np.int64)
def crt(res_mod):
    """res_mod: list of (residue, modulus), moduli pairwise coprime"""
    x, m = 0, 1
    for a, n in res_mod:
        t = ((a - x) * pow(m, -1, n)) % n
        x += m * t; m *= n
    return x % m
if __name__ == "__main__":
    from fractions import Fraction as Fr
    def K(D, L):
        r = len(D); cnt_o = np.zeros(1 << r); cnt_s = np.zeros(1 << r); seen = []
        vals = [values(D, d) for d in divisors(L)]
        # distinct values per signing
        V = np.stack([np.where(ex, v, 10**9) for ex, v in vals], axis=1)
        V.sort(axis=1)
        first = np.ones_like(V, dtype=bool); first[:, 1:] = V[:, 1:] != V[:, :-1]
        ok = first & (V < 10**9)
        other = ok & (((V - r) % 2) != 0); same = ok & (((V - r) % 2) == 0)
        return Fr(int(same.sum()), 1 << r), Fr(int(other.sum()), 1 << r)
    print(K([1, 2], 3), "expected 1, 1/2")
    print(K([3, 5, 6, 9, 10, 12], 15), "expected 17/16, 5/8")
    print(K([1, 2, 3, 7, 9, 11], 15)[1], "expected 1/32")
    fam = [35 * t for t in (1, 2)] + [21 * t for t in (1, 2, 3, 4)] + [15 * t for t in range(1, 7)]
    print(K(fam, 105), "expected 277/256, 337/512")
    print(K([1, 2, 3, 9], 15)[1], "expected 5/8")
