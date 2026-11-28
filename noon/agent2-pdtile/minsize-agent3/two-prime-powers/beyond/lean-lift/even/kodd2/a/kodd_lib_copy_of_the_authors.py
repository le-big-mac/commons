"""Exact values of a decoration, from the definitions.  Q_eps(zeta_d) is the remainder of the signed mask modulo the
cyclotomic polynomial Phi_d (integer arithmetic carried in float64, exact: all numbers are small integers);
v_d exists iff the remainder is a constant, and then v_d = -constant.  All 2^r signings.  Nothing imported from other folders."""
import numpy as np, itertools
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
def rad(n):
    r = 1
    for p in prime_factors(n): r *= p
    return r
def polydiv_exact(a, b):
    a = list(a); q = [0] * (len(a) - len(b) + 1)
    for i in range(len(q) - 1, -1, -1):
        q[i] = a[i + len(b) - 1]
        for j, bj in enumerate(b): a[i + j] -= q[i] * bj
    assert not any(a)
    return q
@lru_cache(None)
def cyclo(d):
    num = [-1] + [0] * (d - 1) + [1]
    for e in range(1, d):
        if d % e == 0: num = polydiv_exact(num, cyclo(e))
    return tuple(num)
@lru_cache(None)
def redmat(d):
    phi = cyclo(d); m = len(phi) - 1
    R = np.zeros((m, d)); cur = [0] * m; cur[0] = 1
    for j in range(d):
        R[:, j] = cur
        top = cur[m - 1]; cur = [0] + cur[:m - 1]
        if top: cur = [c - top * phi[i] for i, c in enumerate(cur)]
    return R
@lru_cache(None)
def signs(r):
    return np.array(list(itertools.product((1.0, -1.0), repeat=r))).reshape(2**r, r)
def values(L, D, E=None):
    """dict d -> (exists, v) over the signings (rows of E; default all signings in itertools order)"""
    r = len(D)
    if E is None: E = signs(r)
    out = {}
    for d in divisors(L):
        M = np.zeros((r, d))
        for i, b in enumerate(D): M[i, b % d] = 1
        Rm = (E @ M) @ redmat(d).T
        ex = ~np.any(Rm[:, 1:] != 0, axis=1) if Rm.shape[1] > 1 else np.ones(len(E), bool)
        out[d] = (ex, np.rint(-Rm[:, 0]).astype(np.int64))
    return out
def count_distinct(cols, parity=None):
    """per signing: the number of distinct values among the columns (exists, v), of the given parity if one is given"""
    n = len(cols[0][0]); tot = np.zeros(n, dtype=np.int64)
    for i, (ex, v) in enumerate(cols):
        new = ex.copy()
        if parity is not None: new &= ((v - parity) % 2 == 0)
        for j in range(i):
            exj, vj = cols[j]; new &= ~(exj & (vj == v))
        tot += new
    return tot
def K_pair(L, D, vals=None):
    r = len(D)
    if vals is None: vals = values(L, D)
    cols = [vals[d] for d in sorted(vals)]
    n = len(cols[0][0])
    return Fr(int(count_distinct(cols, r % 2).sum()), n), Fr(int(count_distinct(cols, (r + 1) % 2).sum()), n)
def new_at(vals, d):
    ex, v = vals[d]; new = ex.copy()
    for p in prime_factors(d):
        exq, vq = vals[d // p]; new &= ~(exq & (vq == v))
    return new
def cells(L, D, d):
    d0 = d // rad(d)
    return len({b % d0 for b in list(D) + [0]})
if __name__ == '__main__':
    # known values: {1,2} on Z_3: (1, 1/2); fours on Z_3: 145/128; twelve elements on Z_105: K_other 337/512;
    # {3,5,6,9,10,12} on Z_15: K_same 17/16
    print(K_pair(3, [1, 2]), K_pair(3, [1, 1, 1, 1, 2, 2, 2, 2]), K_pair(15, [3, 5, 6, 9, 10, 12]))
    D105 = [35, 70] + [21 * i for i in range(1, 5)] + [15 * i for i in range(1, 7)]
    print(K_pair(105, D105))
    print(K_pair(15, [1, 2, 3, 7, 9, 11]), K_pair(9, [1, 1, 2, 2, 4, 4, 5, 5, 7, 7, 8, 8][:8]))
