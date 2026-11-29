# Referee's evaluator, from the definitions.  Q_eps(zeta_d) as the remainder of sum eps_b X^(b mod d) modulo Phi_d,
# in exact integers, for all 2^r signings at once (signing number i gives element j the sign -1 iff bit j of i is set).
import numpy as np
from fractions import Fraction as Fr
from functools import lru_cache

def divisors(n): return [d for d in range(1, n+1) if n % d == 0]
def primes_of(n):
    out = []; p = 2
    while p*p <= n:
        if n % p == 0:
            out.append(p)
            while n % p == 0: n //= p
        p += 1
    if n > 1: out.append(n)
    return out
def rad(n):
    g = 1
    for p in primes_of(n): g *= p
    return g

def polydiv(a, b):
    a = list(a); q = [0]*(len(a)-len(b)+1)
    for i in range(len(a)-len(b), -1, -1):
        c = a[i+len(b)-1]
        assert c % b[-1] == 0
        c //= b[-1]; q[i] = c
        for j, bj in enumerate(b): a[i+j] -= c*bj
    assert all(x == 0 for x in a)
    return q

@lru_cache(None)
def cyclo(d):
    a = [-1] + [0]*(d-1) + [1]
    for e in divisors(d):
        if e < d: a = polydiv(a, cyclo(e))
    return tuple(a)

@lru_cache(None)
def powtable(d):
    phi = cyclo(d); n = len(phi)-1
    T = np.zeros((d, n), dtype=np.int32)
    cur = [0]*n; cur[0] = 1
    for k in range(d):
        T[k] = cur
        c = cur[n-1]
        cur = [0] + cur[:-1]
        if c:
            for j in range(n): cur[j] -= c*phi[j]
    return T

@lru_cache(None)
def signs(r):
    i = np.arange(1 << r, dtype=np.int64)[:, None]
    return (1 - 2*((i >> np.arange(r)) & 1)).astype(np.int32)

def value_at(D, d, S=None):
    """returns (exists, val): boolean and integer arrays over the signings; Q(zeta_d) = -val where exists."""
    r = len(D)
    if S is None: S = signs(r)
    if r == 0:
        return np.ones(1, dtype=bool), np.zeros(1, dtype=np.int64)
    T = powtable(d)[[b % d for b in D]]
    M = S @ T
    ex = (M[:, 1:] == 0).all(axis=1) if M.shape[1] > 1 else np.ones(M.shape[0], dtype=bool)
    return ex, -M[:, 0].astype(np.int64)

def all_values(D, L):
    return {d: value_at(D, d) for d in divisors(L)}

def new_at(vals, d):
    ex, v = vals[d]
    out = ex.copy()
    for p in primes_of(d):
        e2, v2 = vals[d//p]
        out &= ~(e2 & (v2 == v))
    return out

BIG = 10**6
def count_same(vals, r, par=None, ds=None):
    """per signing: number of distinct values v == par (mod 2) among the divisors in ds (default all)."""
    if par is None: par = r
    ds = list(vals) if ds is None else ds
    cols = []
    for d in ds:
        ex, v = vals[d]
        cols.append(np.where(ex & ((v - par) % 2 == 0), v, BIG))
    A = np.sort(np.stack(cols, axis=1), axis=1)
    cnt = (A[:, 0] != BIG).astype(np.int64)
    if A.shape[1] > 1:
        cnt += ((A[:, 1:] != A[:, :-1]) & (A[:, 1:] != BIG)).sum(axis=1)
    return cnt

def K_same(D, L):
    vals = all_values(D, L)
    c = count_same(vals, len(D))
    return Fr(int(c.sum()), len(c))

def frac(mask): return Fr(int(mask.sum()), len(mask))

def cells(D, d):
    """the cells of d for B = D with one 0: classes modulo d/rad(d)"""
    d0 = d // rad(d)
    return sorted(set([b % d0 for b in D] + [0]))

if __name__ == "__main__":
    # known values: fours on Z_3: 145/128; Proposition O for q = 5: 1 + 1/8 + 2/256 + 2/1024 = 581/512; {3,5,6,9,10,12} on Z_15: 17/16
    print(K_same([1,1,1,1,2,2,2,2], 3))
    D = [1,1,11,11] + [3,3,12,12,9,9]   # x1 = 1, x2 = 11 (class 1 mod 5); classes 2,3,4 mod 5 at multiples of 3: 12, 3, 9
    print(K_same(D, 15), Fr(581, 512))
    print(K_same([3,5,6,9,10,12], 15))
    print(K_same([1,1,2,2], 3), K_same([1,1,2,2,3,3,6,6], 9))
