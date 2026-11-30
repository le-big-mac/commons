# referee's own library: exact badness of signings at every divisor, from the definition.
# A signing eps of a multiset C of Z_n is bad at d | n iff sum eps_b z^b = 0 for z of order d.
# Exact test: Q(z_d) is the tensor product of the Q(z_{p^k}); z_{p^k}^r is written in the basis 1..x^(phi-1) modulo Phi_{p^k}.
import numpy as np, math, itertools
def factor(n):
    f = []; p = 2
    while p * p <= n:
        k = 0
        while n % p == 0: n //= p; k += 1
        if k: f.append((p, k))
        p += 1
    if n > 1: f.append((n, 1))
    return f
def divisors(n):
    ds = [1]
    for p, k in factor(n): ds = [d * p ** i for d in ds for i in range(k + 1)]
    return sorted(ds)
def v3(d):
    v = 0
    while d % 3 == 0: d //= 3; v += 1
    return v
def vec_pk(r, p, k):
    q = p ** (k - 1); phi = (p - 1) * q; r %= p ** k
    v = np.zeros(phi, dtype=np.int32)
    if r < phi: v[r] = 1
    else:
        s = r - phi
        for i in range(p - 1): v[s + i * q] = -1
    return v
def vec(b, d):
    v = np.ones(1, dtype=np.int32)
    for p, k in factor(d): v = np.kron(v, vec_pk(b % (p ** k), p, k))
    return v
_S = {}
def signs(k):
    if k not in _S:
        idx = np.arange(1 << k)
        _S[k] = (1 - 2 * ((idx[:, None] >> np.arange(k)[None, :]) & 1)).astype(np.int32)
    return _S[k]
def values(C, d):
    V = np.array([vec(b, d) for b in C], dtype=np.int32)       # len(C) x phi(d)
    return signs(len(C)) @ V                                      # 2^k x phi(d)
def badtable(C, n, ds=None):
    # dict d -> boolean array over the 2^k signings (bit i set = sign -1 on element i)
    if ds is None: ds = divisors(n)
    return {d: ~np.any(values(C, d), axis=1) for d in ds}
def sums(k): return signs(k).sum(axis=1)
def split3(C, n):
    # (split level j or None, list of classes as index lists, sizes sorted desc)
    K = v3(n); 
    for j in range(1, K + 1):
        cl = {}
        for i, b in enumerate(C): cl.setdefault(b % 3 ** j, []).append(i)
        if len(cl) > 1:
            parts = sorted(cl.values(), key=lambda t: -len(t))
            return j, parts, tuple(len(t) for t in parts)
    return None, [list(range(len(C)))], (len(C),)
def crt(r3, q3, rm, m):
    for t in range(m):
        x = r3 + q3 * t
        if x % m == rm % m: return x
