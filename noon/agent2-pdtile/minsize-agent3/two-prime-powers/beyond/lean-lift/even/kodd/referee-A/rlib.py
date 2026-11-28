# Referee A: values of a decoration from the definitions.  Exact integers.  All signings.
# Q_eps(X) mod Phi_d(X) is linear in the signs; v_d exists iff the remainder is a constant, and then v_d = -constant.
import numpy as np, math
from fractions import Fraction as Fr
from functools import lru_cache

@lru_cache(None)
def divisors(n): return tuple(d for d in range(1, n + 1) if n % d == 0)
@lru_cache(None)
def primes_of(n):
    out = []; p = 2; m = n
    while p * p <= m:
        if m % p == 0:
            out.append(p)
            while m % p == 0: m //= p
        p += 1
    if m > 1: out.append(m)
    return tuple(out)
def vp(n, p):
    k = 0
    while n % p == 0: n //= p; k += 1
    return k
def rad(n):
    x = 1
    for p in primes_of(n): x *= p
    return x
def polydiv(num, den):   # exact division of integer polynomials, low -> high coefficients, den monic
    num = list(num); q = [0] * (len(num) - len(den) + 1)
    for i in range(len(q) - 1, -1, -1):
        c = num[i + len(den) - 1]; q[i] = c
        if c:
            for j, dj in enumerate(den): num[i + j] -= c * dj
    assert not any(num), "inexact division"
    return q
@lru_cache(None)
def cyclo(n):
    num = [-1] + [0] * (n - 1) + [1]
    for d in divisors(n):
        if d < n: num = polydiv(num, cyclo(d))
    return tuple(num)
@lru_cache(None)
def redmat(d):          # row b: coefficients of X^b mod Phi_d, b = 0..d-1
    phi = cyclo(d); m = len(phi) - 1
    cur = [1] + [0] * (m - 1); rows = []
    for b in range(d):
        rows.append(cur)
        top = cur[-1]; nxt = [0] + cur[:-1]
        if top: nxt = [nxt[i] - top * phi[i] for i in range(m)]
        cur = nxt
    return np.array(rows, dtype=np.int32)
@lru_cache(None)
def signmat(r):         # 2^r x r, entries +-1
    k = np.arange(1 << r, dtype=np.int64)[:, None]
    return (1 - 2 * ((k >> np.arange(r)[None, :]) & 1)).astype(np.int32)
NOV = 10**6             # sentinel "no value"
def values(L, D, S=None, divs=None):
    """for each d | L: array over signings of v_d, NOV where there is none.  D: list of residues; S: sign matrix"""
    r = len(D)
    if S is None: S = signmat(r)
    if divs is None: divs = divisors(L)
    out = {}
    for d in divs:
        M = redmat(d)[[b % d for b in D], :] if r else np.zeros((0, len(cyclo(d)) - 1), dtype=np.int32)
        R = S @ M
        ex = ~R[:, 1:].any(axis=1) if R.shape[1] > 1 else np.ones(R.shape[0], dtype=bool)
        out[d] = np.where(ex, -R[:, 0], NOV)
    return out
def counts(vals, r, mask=None):
    """(K_same, K_other) as Fractions; values counted once (distinct), per signing"""
    ds = sorted(vals); n = len(vals[ds[0]])
    same = np.zeros(n, dtype=np.int64); other = np.zeros(n, dtype=np.int64)
    for i, d in enumerate(ds):
        v = vals[d]; fresh = v != NOV
        for j in range(i): fresh &= vals[ds[j]] != v
        par = ((v - r) % 2 == 0)
        same += fresh & par; other += fresh & ~par
    if mask is not None: return Fr(int(same[mask].sum()), int(mask.sum())), Fr(int(other[mask].sum()), int(mask.sum()))
    return Fr(int(same.sum()), n), Fr(int(other.sum()), n)
def new_at(vals, d):
    v = vals[d]; m = v != NOV
    for p in primes_of(d): m &= vals[d // p] != v
    return m
def K(L, D):
    return counts(values(L, D), len(D))
# ---- cells, live levels, ranks, patterns (for B = D with one element 0), from the definitions of the texts ----
def cells(L, D, d):
    d0 = d // rad(d); return len(set([b % d0 for b in D] + [0]))
def fully_live(L, D, d):
    B = list(D) + [0]; d0 = d // rad(d)
    for p in primes_of(d):
        ok = False; cl = {}
        for b in B: cl.setdefault(b % d0, set()).add(((b % d) - (b % d0)) // d0 % p)
        if not any(len(s) == p for s in cl.values()): return False
    return True
def live_levels(L, D, p):
    B = list(D) + [0]; out = []
    for i in range(1, vp(L, p) + 1):
        cl = {}
        for b in B: cl.setdefault(b % p**(i - 1), set()).add(b % p**i)
        if any(len(s) == p for s in cl.values()): out.append(i)
    return out
def pattern(L, D, d):
    """tuple of (p, rank) for a fully live d; None if a level is not live"""
    pat = []
    for p in primes_of(d):
        ll = live_levels(L, D, p); i = vp(d, p)
        if i not in ll: return None
        pat.append((p, ll.index(i) + 1))
    return tuple(pat)
def G_of(pat): return max(1 + (j - 1) * (p - 1) for p, j in pat)
def f(p): return Fr(1, 2**(p - 2))
def h(p): return Fr(1, 2) * Fr(1, 4**(p - 2)) / (2**(p - 1) - 1)
if __name__ == '__main__':
    print("{1,2} on Z_3:", K(3, [1, 2]))
    print("{1,1,1,1,2,2,2,2} on Z_3:", K(3, [1] * 4 + [2] * 4))
    print("{3,5,6,9,10,12} on Z_15:", K(15, [3, 5, 6, 9, 10, 12]))
    D105 = [35, 70] + [21 * t for t in range(1, 5)] + [15 * t for t in range(1, 7)]
    print("twelve on Z_105:", K(105, D105))
    print("{1,2,3,7,9,11} on Z_15:", K(15, [1, 2, 3, 7, 9, 11]))
    print("Phi_15:", cyclo(15), " Phi_105 degree", len(cyclo(105)) - 1)
