# Referee's own library (written from the definitions, not from the author's code).
# bad at d  <=>  Phi_d(X) divides P(X) = sum eps_b X^(b mod d)  <=>  P(X) * Psi_d(X) == 0 mod (X^d - 1),
# where Psi_d = (X^d - 1)/Phi_d.  A float evaluation at one primitive d-th root is used only as a filter
# (|value| >= 1e-6 means certainly not zero); every candidate is then decided by the exact integer test.
import numpy as np, math, itertools, random
from functools import lru_cache

def factor(n):
    f = {}; p = 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1; n //= p
        p += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f

@lru_cache(maxsize=None)
def divisors(n):
    ds = [1]
    for p, a in factor(n).items():
        ds = [d * p ** k for d in ds for k in range(a + 1)]
    return tuple(sorted(ds))

def mu(n):
    f = factor(n)
    if any(a > 1 for a in f.values()): return 0
    return -1 if len(f) % 2 else 1

@lru_cache(maxsize=None)
def psi(d):
    """(X^d - 1)/Phi_d(X) as a float64 vector of length d (exact small integers)."""
    num = [e for e in divisors(d) if e < d and mu(d // e) == -1]
    den = [e for e in divisors(d) if e < d and mu(d // e) == 1]
    poly = [1]
    for e in num:                       # multiply by X^e - 1
        new = [0] * (len(poly) + e)
        for k, c in enumerate(poly):
            new[k + e] += c; new[k] -= c
        poly = new
    for e in den:                       # exact division by X^e - 1
        q = [0] * len(poly)
        for k in range(len(poly)):
            q[k] = (q[k - e] if k >= e else 0) - poly[k]
        # remainder zero <=> q vanishes from degree len(poly)-e on
        assert all(c == 0 for c in q[len(poly) - e:]), (d, e)
        poly = q[:len(poly) - e]
    phi = d
    for p in factor(d): phi = phi // p * (p - 1)
    while len(poly) > 1 and poly[-1] == 0: poly.pop()
    assert len(poly) - 1 == d - phi and poly[-1] == 1, (d, len(poly), phi)
    assert max(abs(c) for c in poly) < 10 ** 9
    v = np.zeros(d); v[:len(poly)] = poly
    return v

_S = {}
def signs(m):
    """2^m x m matrix of signs; bit t of the row index is 1 <=> sign of element t is -1."""
    if m not in _S:
        idx = np.arange(1 << m)
        _S[m] = np.stack([1.0 - 2.0 * ((idx >> t) & 1) for t in range(m)], axis=1)
    return _S[m]

def bad_sets(B, n, divs=None):
    """dict d -> boolean vector over all 2^m signings: bad at d (exact)."""
    m = len(B); S = signs(m); out = {}
    Ba = np.array(B, dtype=np.int64)
    for d in (divs if divs is not None else divisors(n)):
        z = np.exp(2j * np.pi * ((Ba % d) / d))
        v = S @ z
        cand = np.nonzero(np.abs(v) < 1e-6)[0]
        mask = np.zeros(1 << m, dtype=bool)
        if len(cand):
            P = psi(d)
            M = np.stack([np.roll(P, int(b % d)) for b in B])     # m x d
            W = S[cand] @ M
            ok = ~np.any(W != 0, axis=1)
            mask[cand[ok]] = True
        out[d] = mask
    return out

def count_bad(B, n):
    bs = bad_sets(B, n)
    u = np.zeros(1 << len(B), dtype=bool)
    for d in bs: u |= bs[d]
    return int(u.sum()), {d: int(bs[d].sum()) for d in bs if bs[d].any()}

# ---------- trees ----------
def vp(n, p):
    a = 0
    while n % p == 0: n //= p; a += 1
    return a

def classes(B, mod, pos=None):
    c = {}
    for t in (range(len(B)) if pos is None else pos):
        c.setdefault(B[t] % mod, []).append(t)
    return c

def full_groups(B, p, i):
    """full groups at level i of p: list of (sizes largest first, R, list of subclasses (lists of positions))."""
    res = []
    for g in classes(B, p ** (i - 1)).values():
        sub = classes(B, p ** i, g)
        if len(sub) == p:
            subs = sorted(sub.values(), key=lambda s: -len(s))
            res.append((tuple(len(s) for s in subs), len(B) - len(g), subs))
    return res

def is_live(B, p, i):
    return len(full_groups(B, p, i)) > 0

def structure0(B, p, i, sizes):
    """level i of p has structure (sizes; 0): returns the subclasses or None."""
    fg = full_groups(B, p, i)
    for s, R, subs in fg:
        if R == 0 and s == tuple(sizes): return subs
    return None

def split3(B, n):
    a = vp(n, 3)
    for j in range(1, a + 1):
        c = classes(B, 3 ** j)
        if len(c) > 1:
            return j, sorted(c.values(), key=lambda s: -len(s))
    return None, [list(range(len(B)))]

def live_divisors(B, n):
    """divisors e > 1 of n prime to 3 all of whose levels are live for B, with their largest prime."""
    res = []
    for e in divisors(n):
        if e == 1 or e % 3 == 0: continue
        f = factor(e)
        if all(is_live(B, p, a) for p, a in f.items()):
            res.append((e, max(f)))
    return res

def crt(res, mods):
    """res[k] modulo mods[k] (pairwise coprime) -> the residue modulo the product."""
    n = 1
    for q in mods: n *= q
    x = 0
    for r, q in zip(res, mods):
        M = n // q
        x += r * M * pow(M, -1, q)
    return x % n

def union(masks, size):
    u = np.zeros(size, dtype=bool)
    for mk in masks: u |= mk
    return u
