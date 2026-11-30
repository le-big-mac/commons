# Copy B of the referee of R16b: exact counting from the definition.
# A signing eps of B (multiset on Z_n) is bad at d | n  iff  sum_b eps_b X^(b mod d) == 0 modulo Phi_d(X)
# (the sum vanishes at the primitive d-th roots of unity).  Exact: integer coordinates of X^r modulo Phi_d.
import numpy as np
from math import gcd

def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]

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

def mobius(n):
    f = factor(n)
    for p in f:
        if f[p] > 1:
            return 0
    return -1 if len(f) % 2 else 1

_phi_cache = {}
def cyclo(d):
    # Phi_d as a list of integer coefficients, lowest degree first: product over k | d of (X^k - 1)^mu(d/k)
    if d in _phi_cache:
        return _phi_cache[d]
    num = [1]
    den = []
    for k in divisors(d):
        mu = mobius(d // k)
        if mu == 1:
            new = [0] * (len(num) + k)
            for i, c in enumerate(num):
                new[i + k] += c
                new[i] -= c
            num = new
        elif mu == -1:
            den.append(k)
    for k in den:
        # exact division of num by (X^k - 1): num = q * (X^k - 1), q_i = q_(i-k)... solve from the top
        deg = len(num) - 1
        q = [0] * (deg - k + 1)
        work = num[:]
        for i in range(deg, k - 1, -1):
            c = work[i]
            q[i - k] = c
            work[i] -= c
            work[i - k] += c
        assert all(c == 0 for c in work), "division not exact"
        num = q
    while num and num[-1] == 0:
        num.pop()
    assert num[-1] == 1
    _phi_cache[d] = num
    return num

_red_cache = {}
def reductions(d):
    # rows r = 0..d-1: coordinates of X^r modulo Phi_d (int64 array d x phi(d))
    if d in _red_cache:
        return _red_cache[d]
    phi = cyclo(d)
    k = len(phi) - 1
    if k == 0:
        raise ValueError
    low = np.array(phi[:k], dtype=np.int64)
    rows = np.zeros((d, k), dtype=np.int64)
    cur = np.zeros(k, dtype=np.int64)
    cur[0] = 1
    for r in range(d):
        rows[r] = cur
        top = cur[k - 1]
        nxt = np.zeros(k, dtype=np.int64)
        nxt[1:] = cur[:-1]
        if top != 0:
            nxt -= top * low
        cur = nxt
    assert (cur == rows[0]).all()      # X^d == 1 modulo Phi_d
    _red_cache[d] = rows
    return rows

def elem_rows(B, d):
    if d == 1:
        return np.ones((len(B), 1), dtype=np.int64)
    R = reductions(d)
    return R[[b % d for b in B]]

def signs_of(idx, m):
    # signing number idx (bit j set: element j has sign -1); returns array len(idx) x m of +-1
    idx = np.asarray(idx, dtype=np.int64)
    bits = (idx[:, None] >> np.arange(m, dtype=np.int64)[None, :]) & 1
    return 1 - 2 * bits

def bad_small(B, d):
    # all signings, direct exact computation (for small m); boolean array of length 2^m
    m = len(B)
    S = signs_of(np.arange(1 << m), m)
    V = S @ elem_rows(B, d)
    return ~V.any(axis=1)

_rng = np.random.default_rng(20261130)
def bad_half(B, d):
    # signings with eps_0 = +1 (index over elements 1..m-1: bit j-1 set means element j has sign -1);
    # returns the sorted indices of those bad at d: hash filter, then exact verification of every survivor.
    m = len(B)
    R = elem_rows(B, d)
    w = _rng.integers(-(1 << 20), 1 << 20, size=R.shape[1], dtype=np.int64)
    h = R @ w
    vals = np.array([h[0]], dtype=np.int64)
    for j in range(1, m):
        vals = np.concatenate((vals + h[j], vals - h[j]))
    idx = np.nonzero(vals == 0)[0]
    if len(idx) == 0:
        return idx
    keep = np.zeros(len(idx), dtype=bool)
    step = max(1, 2000000 // R.shape[1])
    for a in range(0, len(idx), step):
        sub = idx[a:a + step]
        full = (sub << 1)                      # element 0 has sign + (bit 0 clear)
        S = signs_of(full, m)
        V = S @ R
        keep[a:a + step] = ~V.any(axis=1)
    return idx[keep]

def live_levels(B, p, amax):
    # the levels i <= amax of p that are live for B: some class modulo p^(i-1) meets all p classes modulo p^i
    out = []
    for i in range(1, amax + 1):
        groups = {}
        for b in B:
            groups.setdefault(b % p ** (i - 1), set()).add(b % p ** i)
        if any(len(s) == p for s in groups.values()):
            out.append(i)
    return out

def structure(B, p, i):
    # level i of p: list of full groups (sorted sizes), and the sizes of occupied subclasses outside full groups
    groups = {}
    for b in B:
        groups.setdefault(b % p ** (i - 1), {}).setdefault(b % p ** i, 0)
        groups[b % p ** (i - 1)][b % p ** i] += 1
    full = []
    rest = []
    for g in groups.values():
        if len(g) == p:
            full.append(tuple(sorted(g.values(), reverse=True)))
        else:
            rest.extend(g.values())
    return sorted(full, reverse=True), sorted(rest, reverse=True)
