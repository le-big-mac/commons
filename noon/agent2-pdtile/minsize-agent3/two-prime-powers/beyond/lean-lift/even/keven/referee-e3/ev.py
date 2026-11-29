# Referee's evaluator, written from the definition:
#   V_eps(D) = { v in Z : Q_eps(zeta) = -v for some L-th root of unity zeta }.
# Method (not the author's Delta-criterion): for each d | L reduce Q(X) modulo the cyclotomic polynomial Phi_d(X)
# over Z; Q(zeta_d) is the rational integer -v iff the remainder is the constant -v.
# A decoration is a list of groups (x, n): n elements at the residue x.  V depends on a signing only through the
# sums of the groups, so the states are the vectors of group sums with binomial weights (each state stands for
# prod C(n, (n+s)/2) signings).
import numpy as np, itertools, math
from fractions import Fraction
from functools import lru_cache

def divisors(L):
    return [d for d in range(1, L + 1) if L % d == 0]

def primes_of(n):
    ps = []; p = 2
    while p * p <= n:
        if n % p == 0:
            ps.append(p)
            while n % p == 0: n //= p
        p += 1
    if n > 1: ps.append(n)
    return ps

def polydiv_exact(a, b):
    # a, b integer coefficient lists (lowest degree first), b monic; returns a / b (exact)
    a = list(a); q = [0] * (len(a) - len(b) + 1)
    for i in range(len(q) - 1, -1, -1):
        c = a[i + len(b) - 1]
        q[i] = c
        if c:
            for j, bj in enumerate(b):
                a[i + j] -= c * bj
    assert not any(a), "inexact division"
    return q

@lru_cache(maxsize=None)
def cyclo(n):
    a = [-1] + [0] * (n - 1) + [1]
    for e in range(1, n):
        if n % e == 0:
            a = polydiv_exact(a, list(cyclo(e)))
    return tuple(a)

@lru_cache(maxsize=None)
def rem_table(d):
    # row x: coefficients of X^x mod Phi_d, x = 0..d-1 ; shape (d, phi(d))
    phi = cyclo(d); m = len(phi) - 1
    low = np.array(phi[:m], dtype=np.int64)
    T = np.zeros((d, m), dtype=np.int64)
    cur = np.zeros(m, dtype=np.int64); cur[0] = 1
    for x in range(d):
        T[x] = cur
        top = cur[m - 1]
        nxt = np.zeros(m, dtype=np.int64)
        nxt[1:] = cur[:-1]
        nxt -= top * low
        cur = nxt
    return T

def col_basis(R):
    # R: integer matrix (ng, m).  Returns a matrix whose columns are a maximal Q-independent subset of the distinct
    # nonzero columns of R (exact elimination with Fractions).
    if R.shape[1] == 0:
        return R
    cols = np.unique(R, axis=1)
    cols = cols[:, np.any(cols != 0, axis=0)]
    basis = []; red = []   # red: reduced vectors with pivots
    for j in range(cols.shape[1]):
        v = [Fraction(int(t)) for t in cols[:, j]]
        for (piv, w) in red:
            if v[piv] != 0:
                f = v[piv] / w[piv]
                v = [a - f * b for a, b in zip(v, w)]
        nz = [i for i, t in enumerate(v) if t != 0]
        if nz:
            red.append((nz[0], v)); basis.append(j)
            if len(basis) == R.shape[0]:
                break
    return cols[:, basis]

def states_of(groups, chunk=None):
    # all vectors of group sums, with weights; returns (S int8 array (ns, ng), W python-int list or int64 array)
    opts = []; wts = []
    for (x, n) in groups:
        o = list(range(-n, n + 1, 2)); opts.append(o)
        wts.append([math.comb(n, (n + s) // 2) for s in o])
    ng = len(groups)
    sizes = [len(o) for o in opts]
    ns = 1
    for s in sizes: ns *= s
    S = np.zeros((ns, ng), dtype=np.int8); W = np.ones(ns, dtype=np.int64)
    rep = ns
    for g in range(ng):
        rep //= sizes[g]
        blk = np.repeat(np.array(opts[g], dtype=np.int8), rep)
        S[:, g] = np.tile(blk, ns // (rep * sizes[g]))
        wb = np.repeat(np.array(wts[g], dtype=np.int64), rep)
        W *= np.tile(wb, ns // (rep * sizes[g]))
    return S, W

def values(L, groups, S, ds=None, mask=None, sign=None):
    # for every state (row of S) and every d in ds: does Q(zeta_d) = -v with v an integer, and v.
    # mask: boolean over groups (sub-decoration); sign: +-1 per group (multiplies the group's sum)
    if ds is None: ds = divisors(L)
    ng = len(groups)
    idx = np.arange(ng) if mask is None else np.nonzero(mask)[0]
    ex = np.zeros((S.shape[0], len(ds)), dtype=bool); val = np.zeros((S.shape[0], len(ds)), dtype=np.int64)
    Sf = S[:, idx].astype(np.float64)
    if sign is not None:
        Sf = Sf * np.array(sign, dtype=np.float64)[idx][None, :]
    for k, d in enumerate(ds):
        T = rem_table(d)
        R = T[[groups[i][0] % d for i in idx]] if len(idx) else np.zeros((0, T.shape[1]), dtype=np.int64)
        if len(idx) == 0:
            ex[:, k] = True; val[:, k] = 0; continue
        c0 = R[:, 0].astype(np.float64)
        B = col_basis(R[:, 1:]).astype(np.float64)
        v = -(Sf @ c0)
        if B.shape[1]:
            P = Sf @ B
            ex[:, k] = ~np.any(P != 0, axis=1)
        else:
            ex[:, k] = True
        val[:, k] = np.rint(v).astype(np.int64)
    return ex, val

BIG = 10**9
def count_distinct(ex, val, parity=None):
    # per row: number of distinct existing values (of the given parity, if any)
    m = ex.copy()
    if parity is not None:
        m &= ((val - parity) % 2 == 0)
    A = np.where(m, val, BIG)
    A.sort(axis=1)
    cnt = (A[:, 0] != BIG).astype(np.int64)
    if A.shape[1] > 1:
        cnt += np.sum((A[:, 1:] != A[:, :-1]) & (A[:, 1:] != BIG), axis=1)
    return cnt

def canon(ex, val):
    # canonical sorted-set rows (duplicates and absent values replaced by BIG, sorted)
    A = np.where(ex, val, BIG)
    A.sort(axis=1)
    if A.shape[1] > 1:
        dup = np.zeros_like(A, dtype=bool)
        dup[:, 1:] = (A[:, 1:] == A[:, :-1])
        A[dup] = BIG
        A.sort(axis=1)
    return A

def same_sets(ex1, val1, ex2, val2):
    A = canon(ex1, val1); B = canon(ex2, val2)
    w = max(A.shape[1], B.shape[1])
    if A.shape[1] < w: A = np.hstack([A, np.full((A.shape[0], w - A.shape[1]), BIG, dtype=A.dtype)])
    if B.shape[1] < w: B = np.hstack([B, np.full((B.shape[0], w - B.shape[1]), BIG, dtype=B.dtype)])
    return np.all(A == B, axis=1)

def K(L, groups, ds=None, chunk=2_000_000):
    # (K_same, K_other) exactly
    r = sum(n for _, n in groups)
    S, W = states_of(groups)
    tot_same = 0; tot_other = 0
    for a in range(0, S.shape[0], chunk):
        ex, val = values(L, groups, S[a:a + chunk], ds)
        cs = count_distinct(ex, val, r % 2); co = count_distinct(ex, val, (r + 1) % 2)
        w = W[a:a + chunk]
        tot_same += int(np.dot(cs, w)); tot_other += int(np.dot(co, w))
    return Fraction(tot_same, 2 ** r), Fraction(tot_other, 2 ** r)

def crt(res_mod):
    # res_mod: list of (residue, modulus) pairwise coprime -> residue modulo the product
    x = 0; M = 1
    for (a, m) in res_mod:
        # solve x + M t = a mod m
        t = ((a - x) * pow(M, -1, m)) % m
        x += M * t; M *= m
    return x % M

if __name__ == "__main__":
    # known values from the texts, as a check of the evaluator itself
    print("fours on Z_3:", K(3, [(1, 4), (2, 4)]))                       # 145/128
    print("{3,5,6,9,10,12} on Z_15:", K(15, [(3,1),(5,1),(6,1),(9,1),(10,1),(12,1)]))   # 17/16, 5/8
    print("chain depth 3 on Z_27:", K(27, [(1,2),(2,2),(3,2),(6,2),(9,2),(18,2)]))      # 149/128
