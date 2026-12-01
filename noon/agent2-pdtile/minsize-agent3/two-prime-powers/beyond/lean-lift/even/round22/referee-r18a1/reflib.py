# Referee's own counter, from the definition.
# A signing eps of a multiset B of Z_n is bad at d (d | n) if  sum_b eps_b z^b = 0  for a primitive d-th root z.
# Exact criterion used (integers only): with f(a) = sum of eps_b over b = a mod d (a function on Z_d), the sum is 0 in
# Z[z_d] exactly if  prod_{p | d} (p - S_p) f = 0,  where S_p f(a) = sum_{t<p} f(a + t d/p)
# (Q[Z_d] is the tensor product of the Q[Z_{p^k}], and the kernel of Q[Z_{p^k}] -> Q(z_{p^k}) is the functions
#  invariant under the shift by p^(k-1)).  The criterion is cross-checked against floating point in selftest.py.
# All signings: index x in [0, 2^m); eps_b = +1 if bit b of x is 0, else -1.
import numpy as np
from math import gcd
from itertools import product
import random

def factor(n):
    f = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f

def divisors(n):
    ds = [1]
    for p, k in factor(n).items():
        ds = [d * p**i for d in ds for i in range(k + 1)]
    return sorted(ds)

def wmatrix(B, d):
    """integer matrix (m x L): row b is the vector prod_p (p - S_p) delta_(b mod d), columns made primitive, unique"""
    m = len(B)
    ps = sorted(factor(d).keys())
    cols = {}
    for i, b in enumerate(B):
        a0 = b % d
        for ts in product(*[range(p) for p in ps]):
            a = a0
            v = 1
            for p, t in zip(ps, ts):
                a += t * (d // p)
                v *= (p - 1) if t == 0 else -1
            a %= d
            c = cols.get(a)
            if c is None:
                c = [0] * m
                cols[a] = c
            c[i] += v
    uniq = set()
    for c in cols.values():
        g = 0
        for v in c:
            g = gcd(g, v)
        if g == 0:
            continue
        s = 1
        for v in c:
            if v != 0:
                s = 1 if v > 0 else -1
                break
        uniq.add(tuple(s * v // g for v in c))
    if not uniq:
        return np.zeros((m, 0), dtype=np.int64)
    return np.array(sorted(uniq), dtype=np.int64).T.copy()

_rng = random.Random(20261201)

def bad_at(B, d):
    """sorted array of the indices of the signings of B that are bad at d (exact)"""
    m = len(B)
    W = wmatrix(B, d)
    L = W.shape[1]
    if L == 0:
        return np.arange(1 << m, dtype=np.int64)
    r = [_rng.randrange(1, 1 << 20) for _ in range(L)]
    h = [sum(int(W[b, j]) * r[j] for j in range(L)) for b in range(m)]
    assert sum(abs(x) for x in h) < (1 << 62)
    s = np.zeros(1, dtype=np.int64)
    for b in range(m):
        s = np.concatenate([s + h[b], s - h[b]])
    cand = np.flatnonzero(s == 0)
    del s
    if len(cand) == 0:
        return cand
    # exact check of every candidate on every column
    keep = np.ones(len(cand), dtype=bool)
    step = max(1, (1 << 22) // max(1, L))
    bits = np.arange(m, dtype=np.int64)
    for i in range(0, len(cand), step):
        x = cand[i:i + step]
        E = 1 - 2 * ((x[:, None] >> bits[None, :]) & 1)
        keep[i:i + step] = ~np.any(E @ W, axis=1)
    return cand[keep]

def bad_table(B, n):
    """dict d -> boolean array over the signings (bad at d), for every divisor d of n"""
    m = len(B)
    out = {}
    for d in divisors(n):
        a = np.zeros(1 << m, dtype=bool)
        a[bad_at(B, d)] = True
        out[d] = a
    return out

def v3(d):
    k = 0
    while d % 3 == 0:
        d //= 3
        k += 1
    return k

def split3(B):
    """(j0, classes) : the split level and the list of index lists of the classes modulo 3^j0, largest first;
    (None, [all]) if B never splits (all elements equal modulo every power of 3 that matters)"""
    m = len(B)
    j = 1
    while j < 40:
        cl = {}
        for i, b in enumerate(B):
            cl.setdefault(b % 3**j, []).append(i)
        if len(cl) > 1:
            cls = sorted(cl.values(), key=lambda c: (-len(c), c))
            return j, cls
        j += 1
    return None, [list(range(m))]

def sigma(m, idxs):
    """array over all signings of the sum of the signs on the index list idxs"""
    x = np.arange(1 << m, dtype=np.int64)
    s = np.zeros(1 << m, dtype=np.int16)
    for i in idxs:
        s += (1 - 2 * ((x >> i) & 1)).astype(np.int16)
    return s

def restrict(m, idxs):
    """array over all signings x of B of the index of the signing x restricted to idxs (as a signing of the sub-multiset)"""
    x = np.arange(1 << m, dtype=np.int64)
    r = np.zeros(1 << m, dtype=np.int64)
    for k, i in enumerate(idxs):
        r |= ((x >> i) & 1) << k
    return r

def pieces(B, n, tab=None):
    """the sets of Lemma T for B as boolean arrays: F0, N (bad at some e prime to 3), II, III, and Z(B); with j0, classes"""
    m = len(B)
    if tab is None:
        tab = bad_table(B, n)
    j0, cls = split3(B)
    F0 = tab[1]
    N = np.zeros(1 << m, dtype=bool)
    II = np.zeros(1 << m, dtype=bool)
    III = np.zeros(1 << m, dtype=bool)
    Z = np.zeros(1 << m, dtype=bool)
    es = [d for d in tab if d % 3 != 0]
    for d, a in tab.items():
        j = v3(d)
        if j == 0:
            N |= a
        elif j0 is not None and j == j0:
            II |= a
        elif j0 is not None and j > j0:
            III |= a
    for e in es:
        up = np.zeros(1 << m, dtype=bool)
        for d, a in tab.items():
            if v3(d) >= 1 and d // 3**v3(d) == e:
                up |= a
        low = np.zeros(1 << m, dtype=bool)
        for g in es:
            if e % g == 0:
                low |= tab[g]
        Z |= up & ~low
    return dict(F0=F0, N=N, II=II, III=III, Z=Z, j0=j0, cls=cls, tab=tab)

def float_bad(B, n, d):
    """from the definition, in floating point: indices of the signings with |sum| < 1e-7 at exp(2 pi i / d)"""
    m = len(B)
    z = np.exp(2j * np.pi * (np.array(B) % d) / d)
    s = np.zeros(1, dtype=np.complex128)
    for b in range(m):
        s = np.concatenate([s + z[b], s - z[b]])
    return np.flatnonzero(np.abs(s) < 1e-7)
