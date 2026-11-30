# referee's own library: exact counts from the definition.
# bad at d  <=>  sum eps_b zeta^b = 0 for a primitive d-th root zeta.
# Z[zeta_d] = tensor of Z[zeta_{p^a}]; basis zeta^k, 0<=k<phi(p^a); zeta^(r+(p-1)p^(a-1)) = -sum_{j<p-1} zeta^(r+j p^(a-1))
import numpy as np
from itertools import product

def factor(n):
    f = {}; p = 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1; n //= p
        p += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f

def divisors(n):
    ds = [1]
    for p, a in factor(n).items():
        ds = [d * p**k for d in ds for k in range(a + 1)]
    return sorted(ds)

def ppvec(b, p, a):
    q = p**a; b %= q
    ph = q - q // p
    v = np.zeros(ph, dtype=np.int16)
    if b < ph:
        v[b] = 1
    else:
        r = b - ph
        for j in range(p - 1):
            v[r + j * (q // p)] = -1
    return v

def vec(b, d):
    v = np.ones(1, dtype=np.int16)
    for p, a in sorted(factor(d).items()):
        v = np.kron(v, ppvec(b, p, a))
    return v

def halfsums(vs):
    # vs: list of vectors; returns (2^k, dim) array; bit i of index set <=> eps_i = -1
    S = np.zeros((1, len(vs[0]) if len(vs) else 1), dtype=np.int16)
    for v in vs:
        S = np.vstack([S + v, S - v])
    return S

def labels(rows):
    rows = np.ascontiguousarray(rows)
    vw = rows.view(np.dtype((np.void, rows.dtype.itemsize * rows.shape[1]))).ravel()
    _, inv = np.unique(vw, return_inverse=True)
    return inv

def bad_at(B, d, lo=None):
    """boolean array [hi_index, lo_index]: signing bad at d (exact)."""
    m = len(B)
    if lo is None: lo = m // 2
    vs = [vec(b, d) for b in B]
    SA = halfsums(vs[:lo]); SB = halfsums(vs[lo:])
    inv = labels(np.vstack([SA, -SB]))
    la = inv[:len(SA)]; lb = inv[len(SA):]
    return lb[:, None] == la[None, :]

def signsum(B, idx, lo=None):
    """sigma over the positions idx, as int array [hi, lo]."""
    m = len(B)
    if lo is None: lo = m // 2
    a = np.zeros(1 << lo, dtype=np.int16); b = np.zeros(1 << (m - lo), dtype=np.int16)
    for i in idx:
        if i < lo:
            a += 1 - 2 * ((np.arange(1 << lo) >> i) & 1).astype(np.int16)
        else:
            b += 1 - 2 * ((np.arange(1 << (m - lo)) >> (i - lo)) & 1).astype(np.int16)
    return b[:, None] + a[None, :]

def split3(B, n):
    """(j0, classes as lists of positions sorted by size desc) ; j0=None if never splits."""
    a3 = factor(n).get(3, 0)
    for j in range(1, a3 + 1):
        cl = {}
        for i, b in enumerate(B):
            cl.setdefault(b % 3**j, []).append(i)
        if len(cl) > 1:
            return j, sorted(cl.values(), key=lambda c: -len(c))
    return None, [list(range(len(B)))]

def v3(d):
    k = 0
    while d % 3 == 0: d //= 3; k += 1
    return k

def pieces(B, n, want=False):
    """exact pieces of a multiset B of twenty elements with 3 classes at its split level."""
    j0, cls = split3(B, n)
    sizes = tuple(len(c) for c in cls)
    tot = signsum(B, range(len(B)))
    F0 = tot == 0
    N = np.zeros_like(F0); II = np.zeros_like(F0); III = np.zeros_like(F0); low = np.zeros_like(F0)
    bydiv = {}
    anyb = F0.copy()
    for d in divisors(n):
        bd = bad_at(B, d)
        c = int((bd & ~anyb).sum())
        if c: bydiv[d] = c
        anyb |= bd
        k = v3(d)
        if k == 0: N |= bd
        elif j0 is not None and k == j0: II |= bd
        elif j0 is not None and k > j0: III |= bd
        else: low |= bd
    res = dict(n=n, split=sizes, j0=j0, total=int(anyb.sum()), out=int((anyb & ~F0).sum()),
               Np=int((N & ~F0).sum()), III=int((III & ~F0).sum()), low=int((low & ~F0 & ~N).sum()), bydiv=bydiv)
    if len(cls) == 3:
        s = [signsum(B, c) for c in cls]
        eq = (s[0] == s[1]) & (s[1] == s[2])
        Eset = eq & (s[0] != 0)
        Sp = II & ~F0 & ~eq
        res.update(E=int(Eset.sum()), EinII=int((Eset & II).sum()), S=int(Sp.sum()),
                   SuN=int((Sp | (N & ~F0)).sum()),
                   IIout=int((II & ~F0).sum()),
                   Sx=int((Sp & (s[1] == s[2])).sum()), Sy=int((Sp & (s[0] == s[2])).sum()),
                   Sz=int((Sp & (s[0] == s[1])).sum()),
                   Sall=int((Sp & (s[0] != s[1]) & (s[1] != s[2]) & (s[0] != s[2])).sum()),
                   cover=int(((anyb & ~F0) & ~(Eset | Sp | (N & ~F0) | (III & ~F0))).sum()))
        if want:
            res['_sets'] = dict(F0=F0, N=N, II=II, III=III, S=Sp, E=Eset, sums=s, cls=cls)
    return res
