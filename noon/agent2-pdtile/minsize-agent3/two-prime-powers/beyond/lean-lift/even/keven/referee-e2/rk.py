# Referee's exact evaluator, from the definition: for every divisor d of L and every signing,
# Q_eps(zeta_d) as the remainder of the signed polynomial modulo Phi_d (integer vectors).
# A random integer projection of the non-constant coordinates is used only as a filter (no false negatives);
# every candidate is then checked on all coordinates exactly.
import numpy as np
from fractions import Fraction as F
from functools import lru_cache
import random
def divisors(n): return [d for d in range(1, n+1) if n % d == 0]
@lru_cache(maxsize=None)
def cyclo(n):
    # integer coefficient list (low to high) of Phi_n
    num = [-1] + [0]*(n-1) + [1]
    for d in divisors(n):
        if d < n:
            den = cyclo(d); num = pdiv(num, list(den))
    return tuple(num)
def pdiv(a, b):
    a = a[:]; q = [0]*(len(a)-len(b)+1)
    for i in range(len(a)-len(b), -1, -1):
        q[i] = a[i+len(b)-1] // b[-1]
        for j, bj in enumerate(b): a[i+j] -= q[i]*bj
    assert all(x == 0 for x in a)
    return q
@lru_cache(maxsize=None)
def powtable(d):
    # rows: x^b mod Phi_d for b = 0..d-1, as integer vectors of length phi(d)
    ph = cyclo(d); m = len(ph)-1
    T = np.zeros((d, max(m,1)), dtype=np.int64)
    cur = [0]*m
    if m == 0: return T
    cur[0] = 1
    if d == 1: cur = [1]  # x = 1
    for b in range(d):
        if d == 1: T[b, 0] = 1; continue
        T[b, :] = cur
        # multiply by x
        top = cur[-1]; cur = [0] + cur[:-1]
        if top:
            for j in range(m): cur[j] -= top*ph[j]
    return T
def signmat(r, half=True):
    # all signings with first sign +1 (half=True): array (2^(r-1), r) of +-1 -- only for small r
    n = 1 << (r-1 if half else r)
    idx = np.arange(n, dtype=np.int64)
    S = np.ones((n, r), dtype=np.int64)
    off = 1 if half else 0
    for k in range(off, r):
        S[:, k] = 1 - 2*((idx >> (k-off)) & 1)
    return S
def allsums(vals):
    # vals: int64 array length r; returns sums over signings with first sign +1, index bits as in signmat
    out = np.array([vals[0]], dtype=np.int64)
    for k in range(1, len(vals)):
        out = np.concatenate([out + vals[k], out - vals[k]])
    return out
_rng = np.random.default_rng(12345)
def values_by_divisor(D, L, divs=None):
    """D: list of residues mod L. Returns dict d -> (exists bool array, value int array) over the 2^(r-1) signings
    with first sign +1 (the others are their negatives: values change sign, parities stay)."""
    r = len(D); res = {}
    if divs is None: divs = divisors(L)
    for d in divs:
        T = powtable(d); rows = T[[b % d for b in D], :]
        const = allsums(rows[:, 0].copy())
        if T.shape[1] <= 1:
            res[d] = (np.ones(len(const), dtype=bool), -const); continue
        w = _rng.integers(1, 1 << 20, size=T.shape[1]-1)
        h = allsums(rows[:, 1:] @ w)
        cand = np.nonzero(h == 0)[0]
        ex = np.zeros(len(const), dtype=bool)
        if len(cand):
            # exact check of candidates
            signs = np.ones((len(cand), r), dtype=np.int64)
            for k in range(1, r):
                signs[:, k] = 1 - 2*((cand >> (k-1)) & 1)
            full = signs @ rows[:, 1:]
            ok = ~full.any(axis=1)
            ex[cand[ok]] = True
        res[d] = (ex, -const)
    return res
def masks(D, L, divs=None):
    r = len(D); vb = values_by_divisor(D, L, divs)
    n = 1 << (r-1)
    m = np.zeros(n, dtype=np.uint64)
    for d, (ex, v) in vb.items():
        bits = np.left_shift(np.uint64(1), (v[ex] + r).astype(np.uint64))
        m[ex] |= bits
    return m
def popcount(a):
    a = a.copy(); c = np.zeros(len(a), dtype=np.int64)
    while a.any():
        c += (a & np.uint64(1)).astype(np.int64); a >>= np.uint64(1)
    return c
def K(D, L):
    """returns (K_same, K_other) as exact fractions"""
    r = len(D)
    if r == 0: return F(1), F(0)
    m = masks(D, L)
    same = np.uint64(0); other = np.uint64(0)
    for v in range(-r, r+1):
        if (v - r) % 2 == 0: same |= np.uint64(1) << np.uint64(v + r)
        else: other |= np.uint64(1) << np.uint64(v + r)
    n = 1 << (r-1)
    return F(int(popcount(m & same).sum()), n), F(int(popcount(m & other).sum()), n)
def normal_form(D, L):
    D = [b % L for b in D]
    while L % 3 == 0 and all(b % 3 == 0 for b in D):
        D = [b // 3 for b in D]; L //= 3
    return D, L
def dtype_of(D, L):
    D, L = normal_form(D, L)
    if L % 3: return "no3", D, L
    n1 = sum(1 for b in D if b % 3 == 1); n2 = sum(1 for b in D if b % 3 == 2)
    if n1 == 0 or n2 == 0: return "beta", D, L
    if n1 % 2 and n2 % 2: return "OO", D, L
    if n1 % 2 == 0 and n2 % 2 == 0: return "EE", D, L
    return "mixed", D, L
if __name__ == "__main__":
    # known values from the texts
    print("fours on Z_3 {1,1,1,1,2,2,2,2}:", K([1]*4+[2]*4, 3))
    print("{3,5,6,9,10,12} on Z_15:", K([3,5,6,9,10,12], 15))
    print("{1,2} on Z_3:", K([1,2], 3))
    print("chain depth 2 on Z_9 {1,1,2,2,3,3,6,6}:", K([1,1,2,2,3,3,6,6], 9))
    print("{1,3,4,6,7} on Z_9:", K([1,3,4,6,7], 9))
    print("{10,25,40,9,18,27,36} on Z_45:", K([10,25,40,9,18,27,36], 45))
    print("{1,4,7,2,5,8} on Z_9:", K([1,4,7,2,5,8], 9))
    print("{10,40,25,20,11,2,38,29} on Z_45:", K([10,40,25,20,11,2,38,29], 45))
    # twelve elements on Z_105: one element in each nonzero class mod 3, 5, 7
    from math import gcd
    def crt(a3, a5, a7):
        for x in range(105):
            if x % 3 == a3 and x % 5 == a5 and x % 7 == a7: return x
    D = [crt(1,0,0), crt(2,0,0)] + [crt(0,a,0) for a in range(1,5)] + [crt(0,0,a) for a in range(1,7)]
    print("twelve on Z_105:", D, K(D, 105))
