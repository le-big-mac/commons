"""Referee's own program: K_same and K_other of a decoration, from the definition.

Q_eps(zeta) for zeta of order d is written in the basis of Q(zeta_d) that is the tensor product of the power
bases 1, xi, ..., xi^(phi(p^k)-1) of the prime-power parts (zeta^b = prod_j xi_j^(b mod p_j^k_j)); the basis
element with all exponents 0 is 1, so Q_eps(zeta) is an integer iff every other coordinate is 0, and then the
integer is the coordinate at 1.  Signings are grouped by the sums of the copies of each distinct residue
(a residue with multiplicity k has sum -k, -k+2, ..., k with binomial weights); everything is exact integers.

usage: kk.py L b1,b2,...  [L b1,b2,... ]...
"""
import sys, math
from fractions import Fraction
from collections import Counter
import numpy as np


def factorize(n):
    f = []; p = 2
    while p * p <= n:
        if n % p == 0:
            k = 0
            while n % p == 0: n //= p; k += 1
            f.append((p, k))
        p += 1
    if n > 1: f.append((n, 1))
    return f


def divisors(n):
    ds = [1]
    for p, k in factorize(n):
        ds = [d * p ** j for d in ds for j in range(k + 1)]
    return sorted(ds)


def pp_vec(p, k, x):
    """coordinates of xi^x (xi of order p^k) in the basis xi^t, 0 <= t < (p-1)p^(k-1)"""
    q = p ** k; phi = (p - 1) * p ** (k - 1); x %= q
    v = np.zeros(phi, dtype=np.int64)
    if x < phi:
        v[x] = 1
    else:
        c = x - phi
        for t in range(p - 1): v[c + t * p ** (k - 1)] -= 1
    return v


def vec(d, b):
    v = np.ones(1, dtype=np.int64)
    for p, k in factorize(d):
        v = np.kron(v, pp_vec(p, k, b % (p ** k)))
    return v


def K(L, D, want_per=True):
    """returns K_same, K_other (Fractions) and {d: (same, other)} of the new values credited to the smallest d"""
    cnt = Counter(b % L for b in D); res = sorted(cnt); mult = [cnt[b] for b in res]; r = sum(mult); n = len(res)
    # the states: one sum for each distinct residue
    grids = [np.arange(-k, k + 1, 2, dtype=np.int64) for k in mult]
    wts = [np.array([math.comb(k, j) for j in range(k + 1)], dtype=np.int64) for k in mult]
    ns = 1
    for g in grids: ns *= len(g)
    C = np.zeros((ns, n), dtype=np.int16); W = np.ones(ns, dtype=np.int64)       # built column by column (memory)
    rep = ns
    for j in range(n):
        m = len(grids[j]); rep //= m
        C[:, j] = np.tile(np.repeat(grids[j].astype(np.int16), rep), ns // (rep * m))
        W *= np.tile(np.repeat(wts[j], rep), ns // (rep * m))
    assert int(W.sum()) == 2 ** r
    ds = divisors(L)
    vals = []; ok = []
    for d in ds:
        if d == 1:
            vals.append(-C.sum(axis=1, dtype=np.int16)); ok.append(np.ones(C.shape[0], dtype=bool)); continue
        A = np.stack([vec(d, b) for b in res], axis=1) if n else np.zeros((1, 0), dtype=np.int64)
        a0 = A[0]; N = A[1:]
        if N.shape[0] > 0:
            N = np.unique(N, axis=0)
            N = N[np.any(N != 0, axis=1)]
        good = np.ones(C.shape[0], dtype=bool)
        for row in N:
            good &= (C @ row.astype(np.int16) == 0)
        vals.append(-(C @ a0.astype(np.int16))); ok.append(good)
    same = 0; other = 0; per = {}
    for i, d in enumerate(ds):
        new = ok[i].copy()
        for j in range(i):
            new &= ~(ok[j] & (vals[j] == vals[i]))
        par = ((vals[i].astype(np.int64) - r) % 2 == 0)
        s = int(W[new & par].sum()); o = int(W[new & ~par].sum())
        same += s; other += o
        if s or o: per[d] = (Fraction(s, 2 ** r), Fraction(o, 2 ** r))
    return Fraction(same, 2 ** r), Fraction(other, 2 ** r), per


def show(L, D):
    s, o, per = K(L, D)
    print(f"Z_{L} r={len(D)} D={sorted(D)}: K_same = {s} = {float(s):.6f}, K_other = {o} = {float(o):.6f}; "
          + "; ".join(f"d={d}: same {a}, other {b}" for d, (a, b) in per.items()), flush=True)
    return s, o, per


if __name__ == '__main__':
    a = sys.argv[1:]
    for i in range(0, len(a), 2):
        show(int(a[i]), [int(x) for x in a[i + 1].split(',')])
