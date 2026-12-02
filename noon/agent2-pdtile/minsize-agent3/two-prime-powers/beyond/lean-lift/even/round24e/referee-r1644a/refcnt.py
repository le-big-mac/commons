# Referee's exact counter (mine, from the definition).  A signing eps of a multiset on Z_n is bad at d | n
# iff sum_b eps_b zeta^b = 0 for a primitive d-th root zeta.  Exact test: Z[zeta_d] is the tensor product of the
# Z[zeta_q], q the prime powers of d; in Z[zeta_(p^e)] the powers y^(a*p^(e-1)+s), a <= p-2, are a Z-basis and
# y^((p-1)p^(e-1)+s) = - sum_(a<=p-2) y^(a p^(e-1)+s).  So every element b has an integer coordinate vector, and
# the signing is bad at d iff the signed sum of the vectors is the zero vector.  Two halves are met in the middle;
# the whole integer vectors are compared (labels by exact unique rows), no hash, no prime, no floating point.
import numpy as np
from itertools import product

def factor(n):
    f = {}; p = 2
    while p * p <= n:
        while n % p == 0: f[p] = f.get(p, 0) + 1; n //= p
        p += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f

def divisors(n):
    ds = [1]
    for p, e in factor(n).items():
        ds = [d * p ** k for d in ds for k in range(e + 1)]
    return sorted(ds)

def v_p(d, p):
    k = 0
    while d % p == 0: d //= p; k += 1
    return k

def coords(b, d):
    """dict key -> coefficient of zeta_d^b in the tensor basis"""
    terms = [((), 1)]
    for p, e in sorted(factor(d).items()):
        q = p ** e; r = b % q; pe1 = p ** (e - 1)
        a, s = divmod(r, pe1)
        if a <= p - 2: loc = [((a, s), 1)]
        else: loc = [((a2, s), -1) for a2 in range(p - 1)]
        terms = [(k + (kk,), c * cc) for (k, c) in terms for (kk, cc) in loc]
    out = {}
    for k, c in terms: out[k] = out.get(k, 0) + c
    return out

def rowmat(elems, d):
    cs = [coords(b, d) for b in elems]
    keys = {}
    for c in cs:
        for k in c:
            if k not in keys: keys[k] = len(keys)
    R = np.zeros((len(elems), len(keys)), dtype=np.int16)
    for i, c in enumerate(cs):
        for k, v in c.items(): R[i, keys[k]] = v
    return R

_SG = {}
def signs(h):
    if h not in _SG:
        c = np.arange(1 << h)
        _SG[h] = (((c[:, None] >> np.arange(h)[None, :]) & 1) * 2 - 1).astype(np.int16)
    return _SG[h]

def labels(M):
    M = np.ascontiguousarray(M.astype(np.int8))
    v = M.view(np.dtype((np.void, M.shape[1])))[:, 0] if M.shape[1] > 0 else None
    if v is None: return np.zeros(M.shape[0], dtype=np.int64)
    u, inv = np.unique(v, return_inverse=True)
    return inv.reshape(-1)

def bad_table(elems, d, h1):
    """bool array [code of first h1 elements, code of the rest]: bad at d.  bit j of a code = 1 means sign +1."""
    m = len(elems); h2 = m - h1
    R = rowmat(elems, d)
    H1 = signs(h1) @ R[:h1]
    H2 = -(signs(h2) @ R[h1:])
    assert np.abs(H1).max(initial=0) < 127 and np.abs(H2).max(initial=0) < 127
    lab = labels(np.vstack([H1, H2]))
    l1 = lab[:1 << h1]; l2 = lab[1 << h1:]
    return l1[:, None] == l2[None, :]

def bad_direct(elems, d):
    """the same for a small multiset, all signings in one array (for tests of the counter)"""
    R = rowmat(elems, d)
    H = signs(len(elems)).astype(np.int64) @ R.astype(np.int64)
    return ~H.any(axis=1)

def sums_table(positions, m, h1):
    """sigma over the given positions, as an int array [code1, code2] built from two vectors"""
    h2 = m - h1
    p1 = [p for p in positions if p < h1]; p2 = [p - h1 for p in positions if p >= h1]
    s1 = signs(h1)[:, p1].sum(axis=1) if p1 else np.zeros(1 << h1, dtype=np.int64)
    s2 = signs(h2)[:, p2].sum(axis=1) if p2 else np.zeros(1 << h2, dtype=np.int64)
    return s1.astype(np.int16), s2.astype(np.int16)

def split3(elems, n):
    """split level j0 at 3 and the classes (lists of positions) modulo 3^j0; None if in one class modulo every power"""
    k = v_p(n, 3)
    for j in range(1, k + 1):
        cl = {}
        for i, b in enumerate(elems): cl.setdefault(b % 3 ** j, []).append(i)
        if len(cl) > 1: return j, cl
    return None, None

def level5(elems, n):
    """the first level i of 5 at which the multiset is not in one class, with the classes; None if none"""
    k = v_p(n, 5)
    for i in range(1, k + 1):
        cl = {}
        for idx, b in enumerate(elems): cl.setdefault(b % 5 ** i, []).append(idx)
        if len(cl) > 1: return i, cl
    return None, None

def crt(res, mods):
    n = 1
    for m in mods: n *= m
    x = 0
    for r, m in zip(res, mods):
        M = n // m
        x += r * M * pow(M, -1, m)
    return x % n
