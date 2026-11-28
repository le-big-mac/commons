"""Referee's instrument, from the definition: for a decoration D (list of residues, with multiplicity) on Z_L, a divisor d of L and a
signing eps, v_d exists and equals v iff sum eps_b X^(b mod d) + v is divisible by the cyclotomic polynomial Phi_d.
Everything in integers (stored in float32/float64 arrays; all entries are small integers, so the arithmetic is exact)."""
import numpy as np, itertools
from math import gcd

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
        c = a[i + len(b) - 1] // b[-1]; q[i] = c
        for j, bj in enumerate(b): a[i + j] -= c * bj
    assert not any(a), "inexact division"
    return q
_phi = {}
def cyclo(n):
    """Phi_n as a list of integer coefficients, low degree first: (X^n - 1) divided by Phi_d for the proper divisors d."""
    if n in _phi: return _phi[n]
    a = [-1] + [0] * (n - 1) + [1]
    for d in divisors(n):
        if d < n: a = polydiv_exact(a, cyclo(d))
    _phi[n] = a; return a
_red = {}
def redmat(d):
    """rows k = 0..d-1: coefficients of X^k mod Phi_d (length deg Phi_d)."""
    if d in _red: return _red[d]
    ph = cyclo(d); m = len(ph) - 1
    rows = np.zeros((d, m), dtype=np.int64)
    cur = np.zeros(m, dtype=np.int64); cur[0] = 1
    if m == 0: raise ValueError
    phl = np.array(ph[:-1], dtype=np.int64)
    for k in range(d):
        rows[k] = cur
        top = cur[-1]; cur = np.roll(cur, 1); cur[0] = 0
        cur = cur - top * phl
    _red[d] = rows; return rows
def signings(r, lo=0, hi=None):
    """rows: all sign vectors number lo..hi-1 (bit i of the number set -> sign -1 on element i)."""
    hi = (1 << r) if hi is None else hi
    idx = np.arange(lo, hi, dtype=np.int64)[:, None]
    return (1 - 2 * ((idx >> np.arange(r)) & 1)).astype(np.float32)
def values_at(D, d, S):
    """for the signings S (rows): (exists, v) at the divisor d, straight from the definition."""
    M = redmat(d)[[b % d for b in D]].astype(np.float32)        # r x phi(d)
    P = S @ M
    ex = ~(P[:, 1:] != 0).any(axis=1) if P.shape[1] > 1 else np.ones(len(S), dtype=bool)
    return ex, (-P[:, 0]).astype(np.int64)
def k_other(D, L):
    """(numerator, 2^r): sum over all signings of the number of v in V_eps(D) with v !== r (mod 2)."""
    r = len(D); S = signings(r); tot = 0
    vals = []
    for d in divisors(L):
        ex, v = values_at(D, d, S)
        vals.append(np.where(ex & (((v - r) % 2) != 0), v, 10 ** 6))
    A = np.sort(np.stack(vals, axis=1), axis=1)
    cnt = (A[:, 0] != 10 ** 6).astype(np.int64) + ((A[:, 1:] != A[:, :-1]) & (A[:, 1:] != 10 ** 6)).sum(axis=1)
    return int(cnt.sum()), 1 << r
def crt(res, mods):
    x, m = 0, 1
    for r_, m_ in zip(res, mods):
        inv = pow(m, -1, m_); x = x + m * ((r_ - x) * inv % m_); m *= m_
    return x % m
if __name__ == "__main__":
    from fractions import Fraction as Fr
    assert cyclo(15) == [1, -1, 0, 1, -1, 1, 0, -1, 1] and cyclo(9) == [1, 0, 0, 1, 0, 0, 1]
    for D, L in [([1, 2], 3), ([3, 5, 6, 9, 10, 12], 15), ([1, 2, 3, 7, 9, 11], 15), ([1, 2, 3, 9], 15), ([0, 3, 3, 3, 25, 27, 50, 51, 54], 75)]:
        a, b = k_other(D, L); print(D, "on Z_%d" % L, ": K_other =", Fr(a, b))
    # the family's member on Z_105 (one element in each nonzero class modulo 3, 5, 7)
    D = [crt((t, 0, 0), (3, 5, 7)) for t in (1, 2)] + [crt((0, t, 0), (3, 5, 7)) for t in range(1, 5)] + [crt((0, 0, t), (3, 5, 7)) for t in range(1, 7)]
    a, b = k_other(D, 105); print("family on Z_105:", Fr(a, b), "(337/512 expected)")
