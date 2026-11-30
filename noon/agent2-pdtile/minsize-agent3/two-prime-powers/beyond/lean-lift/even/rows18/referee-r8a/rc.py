# Referee's own counter, written from the definitions (not from the author's code).
# A signing eps of a multiset B in Z_n is bad at d (d | n) iff sum_b eps_b x^(b mod d) is divisible by Phi_d(x)
# (the d-th cyclotomic polynomial): exact integer arithmetic.  A random integer functional is used only as a
# necessary screen; every candidate is verified with the whole integer vector.
import numpy as np

_cyc = {}
def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]

def polydiv_exact(num, den):
    num = list(num); out = [0] * (len(num) - len(den) + 1)
    for i in range(len(out) - 1, -1, -1):
        q = num[i + len(den) - 1] // den[-1]
        out[i] = q
        if q:
            for j, c in enumerate(den):
                num[i + j] -= q * c
    assert all(c == 0 for c in num)
    return out

def cyclo(n):
    if n in _cyc:
        return _cyc[n]
    p = [-1] + [0] * (n - 1) + [1]
    for d in divisors(n):
        if d < n:
            p = polydiv_exact(p, cyclo(d))
    _cyc[n] = p
    return p

_tab = {}
def xtab(d):
    """rows k = 0..d-1: x^k mod Phi_d, integer vectors of length phi(d)"""
    if d in _tab:
        return _tab[d]
    ph = cyclo(d)
    phi = len(ph) - 1
    low = np.array(ph[:phi], dtype=np.int64)
    T = np.zeros((d, phi), dtype=np.int64)
    cur = np.zeros(phi, dtype=np.int64); cur[0] = 1
    for k in range(d):
        T[k] = cur
        top = cur[phi - 1]
        nxt = np.zeros(phi, dtype=np.int64)
        nxt[1:] = cur[:-1]
        nxt -= top * low
        cur = nxt
    _tab[d] = T
    return T

_S = {}
def signs(m):
    """half of the signings: first sign +1; float64 matrix (2^(m-1), m)"""
    if m not in _S:
        r = np.arange(1 << (m - 1), dtype=np.int64)
        S = np.ones((1 << (m - 1), m), dtype=np.float64)
        for j in range(1, m):
            S[:, j] = 1 - 2 * ((r >> (j - 1)) & 1)
        _S[m] = S
    return _S[m]

_rng = np.random.default_rng(20261130)
_fun = {}
def functional(d):
    if d not in _fun:
        _fun[d] = _rng.integers(-999, 1000, size=xtab(d).shape[1]).astype(np.int64)
    return _fun[d]

def bad_masks(B, divs):
    """dict d -> boolean mask over signs(len(B)) of the signings bad at d (exact)"""
    m = len(B)
    S = signs(m)
    W = np.zeros((m, len(divs)), dtype=np.float64)
    Vs = []
    for t, d in enumerate(divs):
        V = xtab(d)[[b % d for b in B]]
        Vs.append(V)
        W[:, t] = (V @ functional(d)).astype(np.float64)
    T = S @ W
    out = {}
    for t, d in enumerate(divs):
        cand = np.nonzero(T[:, t] == 0)[0]
        mask = np.zeros(S.shape[0], dtype=bool)
        if len(cand):
            ex = S[cand] @ Vs[t].astype(np.float64)
            ok = ~np.any(ex != 0, axis=1)
            mask[cand[ok]] = True
        out[d] = mask
    return out

def nprime_mask(A, m):
    """mask (half signings of A) of N'(A): bad at some e | m, e > 1 (m prime to 3), sum of signs not 0"""
    S = signs(len(A))
    divs = [d for d in divisors(m) if d > 1]
    bm = bad_masks(A, divs)
    mk = np.zeros(S.shape[0], dtype=bool)
    for d in divs:
        mk |= bm[d]
    mk &= (S.sum(axis=1) != 0)
    return mk, bm

def vp(n, p):
    k = 0
    while n % p == 0:
        n //= p; k += 1
    return k

def live_levels(A, m, p):
    """list of live levels of p for A (levels 1..v_p(m)); with, for each, the list of full groups (class mod p^(i-1) -> sizes dict)"""
    res = []
    for i in range(1, vp(m, p) + 1):
        groups = {}
        for b in A:
            groups.setdefault(b % p ** (i - 1), {}).setdefault(b % p ** i, 0)
            groups[b % p ** (i - 1)][b % p ** i] += 1
        full = {g: sub for g, sub in groups.items() if len(sub) == p}
        if full:
            res.append((i, full, groups))
    return res

def first_live(A, m, p):
    L = live_levels(A, m, p)
    return L[0] if L else None

def class_sizes(A, q):
    c = {}
    for b in A:
        c[b % q] = c.get(b % q, 0) + 1
    return c
