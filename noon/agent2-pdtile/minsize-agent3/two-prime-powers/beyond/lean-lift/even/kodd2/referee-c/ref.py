# Referee's evaluator, from the definitions, exact integer arithmetic.
# Q_eps(zeta_d) = -v  iff  (c + v*delta_0) * prod_{p | d} (1 - X^(d/p)) == 0  mod X^d - 1,
# where c_j = sum of the signs of the elements = j mod d.  (prod_{p|d}(1 - X^(d/p)) vanishes at every root of
# unity of order a proper divisor of d and not at a primitive d-th root; Q[X]/(X^d-1) is the product of the Q(zeta_e).)
import numpy as np
from fractions import Fraction as Fr

def pf(n):
    out = []; p = 2
    while p*p <= n:
        if n % p == 0:
            out.append(p)
            while n % p == 0: n //= p
        p += 1
    if n > 1: out.append(n)
    return out

def divisors(n): return [d for d in range(1, n+1) if n % d == 0]

_SG = {}
def signings(r):
    if r not in _SG:
        idx = np.arange(1 << r, dtype=np.int64)
        _SG[r] = (1 - 2*((idx[:, None] >> np.arange(r)) & 1)).astype(np.int32)
    return _SG[r]

def op(M, d, axis):
    for p in pf(d):
        M = M - np.roll(M, d//p, axis=axis)
    return M

def values(D, L, E=None):
    """D list of residues, L odd; returns {d: (exists[N] bool, v[N] int)} over all signings (rows of E)."""
    r = len(D)
    if E is None: E = signings(r)
    N = E.shape[0]
    out = {}
    for d in divisors(L):
        C = np.zeros((N, d), dtype=np.int32)
        for i, b in enumerate(D):
            C[:, b % d] += E[:, i]
        M = op(C, d, 1)
        W = np.zeros(d, dtype=np.int32); W[0] = 1
        W = op(W, d, 0)
        assert W[0] == 1
        v = -M[:, 0]
        ok = np.all(M + v[:, None]*W[None, :] == 0, axis=1)
        out[d] = (ok, v.astype(np.int64))
    return out

BIG = 10**6
def count_distinct(vals_list, mask_list):
    """per signing: number of distinct values among those with mask true"""
    V = np.stack([np.where(m, v, BIG) for v, m in zip(vals_list, mask_list)], axis=1)
    V.sort(axis=1)
    distinct = 1 + (V[:, 1:] != V[:, :-1]).sum(axis=1)
    return distinct - (V[:, -1] == BIG)

def K(D, L, vals=None):
    """(K_same, K_other) exact, all signings"""
    r = len(D)
    if vals is None: vals = values(D, L)
    ds = sorted(vals)
    N = vals[1][0].shape[0]
    other = count_distinct([vals[d][1] for d in ds], [vals[d][0] & (((vals[d][1] - r) % 2) == 1) for d in ds])
    same = count_distinct([vals[d][1] for d in ds], [vals[d][0] & (((vals[d][1] - r) % 2) == 0) for d in ds])
    return Fr(int(same.sum()), N), Fr(int(other.sum()), N)

def new_at(vals, e):
    ok, v = vals[e]
    new = ok.copy()
    for p in pf(e):
        ok2, v2 = vals[e//p]
        new &= ~(ok2 & (v2 == v))
    return new

def f(p): return Fr(1, 2**(p-2))
def U(Q):
    X = Fr(1)
    for p in Q: X *= 1 + f(p)
    Q = list(Q)
    e2 = sum(f(p)*f(q) for i, p in enumerate(Q) for q in Q[i+1:])
    return Fr(1, 2) + X - 1 - Fr(e2)/2

if __name__ == '__main__':
    # self-check against values known from the text and by hand
    print("{1,2} on Z_3:", K([1, 2], 3))
    print("{3,5,6,9,10,12} on Z_15:", K([3, 5, 6, 9, 10, 12], 15))
    print("{1,2,3,9} on Z_15:", K([1, 2, 3, 9], 15))
    print("{1,2,3,7,9,11} on Z_15:", K([1, 2, 3, 7, 9, 11], 15))
    D105 = [35, 70] + [21*t for t in range(1, 5)] + [15*t for t in range(1, 7)]
    print("family on Z_105:", K(D105, 105))
    Dref = [70, 35, 78, 57, 36, 54, 69, 30, 39, 51, 15, 93, 84, 24, 72]
    print("referee A's strict example on Z_105:", K(Dref, 105))
    # cross-check the exact test against floating point on random decorations (several moduli, also non-squarefree)
    rng = np.random.default_rng(5)
    bad = 0; n = 0
    for L in (9, 15, 21, 27, 35, 45, 63, 75, 105, 165):
        for _ in range(12):
            r = int(rng.integers(2, 10))
            D = [int(x) for x in rng.integers(0, L, r)]
            vals = values(D, L)
            E = signings(r)
            for d in divisors(L):
                z = np.exp(2j*np.pi/d)
                q = (E * (z**np.array([b % d for b in D]))[None, :]).sum(axis=1)
                okf = (np.abs(q.imag) < 1e-9) & (np.abs(q.real - np.round(q.real)) < 1e-9)
                ok, v = vals[d]
                n += 1
                if not np.array_equal(ok, okf) or not np.array_equal(v[ok], -np.round(q.real[ok]).astype(np.int64)):
                    bad += 1
    print("exact test against floating point: pairs (decoration, divisor)", n, "disagreements", bad)
