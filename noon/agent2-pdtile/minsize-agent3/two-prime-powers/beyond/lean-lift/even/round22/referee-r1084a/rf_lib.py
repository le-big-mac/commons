# Referee's own library (role r1084a). Exact, from the definition.
# Badness at d: sum_b eps_b zeta^b = 0 for a primitive d-th root zeta.  Criterion used here (mine, not the author's):
# Z[zeta_d] is the tensor product of the Z[zeta_q], q the prime powers of d; for q = p^a the powers zeta_q^(s + t p^(a-1)),
# s < p^(a-1), t != t*(s), are a basis (the p powers with one s add up to 0); zeta_d^b = prod zeta_q^(b mod q).
# So each element b gets an integer coordinate vector, and a signing is bad at d exactly if the signed sum of the vectors is 0.
import numpy as np, itertools, math
from functools import lru_cache

def factorize(n):
    f = {}; p = 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1; n //= p
        p += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f

def divisors(n):
    ds = [1]
    for p, a in factorize(n).items():
        ds = [x * p**i for x in ds for i in range(a + 1)]
    return sorted(ds)

def v3(d):
    v = 0
    while d % 3 == 0:
        d //= 3; v += 1
    return v

@lru_cache(None)
def signs(m):
    idx = np.arange(1 << m)
    return (((idx[:, None] >> np.arange(m)) & 1) * 2 - 1).astype(np.int64)

@lru_cache(None)
def sums(m):
    return signs(m).sum(axis=1)

def vmatrix(B, d):
    m = len(B)
    cols = [{(): 1} for _ in range(m)]
    for p, a in sorted(factorize(d).items()):
        q = p**a; q1 = p**(a - 1)
        res = [b % q for b in B]
        cnt = {}
        for r in res:
            cnt.setdefault(r % q1, [0] * p)[r // q1] += 1
        tstar = {s: min(range(p), key=lambda t: c[t]) for s, c in cnt.items()}
        new = []
        for i in range(m):
            r = res[i]; s = r % q1; t = r // q1
            if t != tstar[s]:
                new.append({k + ((p, s, t),): c for k, c in cols[i].items()})
            else:
                dd = {}
                for k, c in cols[i].items():
                    for t2 in range(p):
                        if t2 != tstar[s]:
                            dd[k + ((p, s, t2),)] = -c
                new.append(dd)
        cols = new
    keys = sorted(set().union(*[c.keys() for c in cols]))
    index = {k: i for i, k in enumerate(keys)}
    V = np.zeros((m, len(keys)), dtype=np.int64)
    for i, c in enumerate(cols):
        for k, val in c.items():
            V[i, index[k]] += val
    return np.unique(V, axis=1)

def bad_mask(B, d):
    """boolean array over the 2^m signings (bit i of the index set: sign + on element i)"""
    m = len(B)
    V = vmatrix(B, d)
    return ~np.any(signs(m) @ V, axis=1)

def bad_mask_big(B, d, rng):
    """the same for many elements: two random integer weightings as a filter (no bad signing is lost), then the exact test"""
    m = len(B); V = vmatrix(B, d); h = m // 2
    r = rng.integers(1, 1 << 20, size=(V.shape[1], 2))
    W = V @ r
    lo = signs(h) @ W[:h]; hi = signs(m - h) @ W[h:]
    mask = (hi[:, None, 0] + lo[None, :, 0]) == 0
    mask &= (hi[:, None, 1] + lo[None, :, 1]) == 0
    cand = np.flatnonzero(mask.ravel())
    ok = np.ones(len(cand), dtype=bool)
    Slo = signs(h); Shi = signs(m - h)
    for a in range(0, len(cand), 100000):
        c = cand[a:a + 100000]
        full = Slo[c & ((1 << h) - 1)] @ V[:h] + Shi[c >> h] @ V[h:]
        ok[a:a + 100000] = ~np.any(full, axis=1)
    out = np.zeros(1 << m, dtype=bool)
    out[cand[ok]] = True
    return out

def split_info(C, n):
    """(j_C, 3-split as a sorted tuple, classes as lists of positions); j_C = None if no split level"""
    k = v3(n)
    for j in range(1, k + 1):
        cl = {}
        for i, b in enumerate(C):
            cl.setdefault(b % 3**j, []).append(i)
        if len(cl) > 1:
            parts = sorted(cl.values(), key=lambda l: (-len(l), l))
            return j, tuple(len(l) for l in parts), parts
    return None, (len(C),), [list(range(len(C)))]

def all_masks(C, n):
    return {d: bad_mask(C, d) for d in divisors(n)}

def info_class(C, n, masks=None):
    """O, N', O*, levels, W, Z>= of one multiset, from the definitions"""
    m = len(C); s = sums(m)
    if masks is None: masks = all_masks(C, n)
    j, split, parts = split_info(C, n)
    k = v3(n)
    anybad = np.zeros(1 << m, bool); N = np.zeros(1 << m, bool)
    lev = {v: np.zeros(1 << m, bool) for v in range(k + 1)}
    for d, mk in masks.items():
        anybad |= mk; lev[v3(d)] |= mk
        if d % 3: N |= mk
    O = anybad & (s != 0)
    Np = N & (s != 0)
    Ostar = np.zeros(1 << m, bool); W = np.zeros(1 << m, bool); Wv = set(); Zge = np.zeros(1 << m, bool)
    if j is not None:
        for d, mk in masks.items():
            v = v3(d)
            if v >= j:
                Ostar |= mk & (s != 0)
                Zge |= mk & (s == 0)
                e = d // 3**v
                w = mk & ~masks[e] & (s == 0)
                if w.any():
                    W |= w; Wv.add(v)
    # levels of the signings of O
    levels_of = {}
    for idx in np.flatnonzero(O):
        levels_of[int(idx)] = tuple(v for v in range(k + 1) if lev[v][idx])
    return dict(j=j, split=split, parts=parts, O=O, Np=Np, Ostar=Ostar, W=W, Wv=Wv, Zge=Zge, levels_of=levels_of,
                masks=masks, lev=lev, bad=anybad)

def pi_set(X, Y, n, mx=None, my=None):
    """Pi(X, Y) from its definition; returns (P, P1) boolean (2^|X|, 2^|Y|): P the set, P1 the pairs that have a common d with v < j_X"""
    if mx is None: mx = all_masks(X, n)
    if my is None: my = all_masks(Y, n)
    jx, _, _ = split_info(X, n)
    sx = sums(len(X)); sy = sums(len(Y))
    P = np.zeros((1 << len(X), 1 << len(Y)), bool); P1 = P.copy()
    for d in divisors(n):
        v = v3(d)
        if v == 0: continue
        e = d // 3**v
        if not (mx[d].any() and my[d].any()): continue
        Q = np.outer(mx[d], my[d]) & ~np.outer(mx[e], my[e])
        P |= Q
        if jx is None or v < jx: P1 |= Q
    ok = (sx[:, None] + sy[None, :]) != 0
    return P & ok, P1 & ok

def crt(res_mods):
    """element with the given residues: list of (r, m), pairwise coprime m"""
    x = 0; M = 1
    for r, m in res_mods:
        t = ((r - x) * pow(M, -1, m)) % m
        x += M * t; M *= m
    return x % M
