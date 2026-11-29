# Referee's evaluator, written from the definitions (not from the author's code).
# Q_eps(zeta_d) = -v is tested as: the remainder of sum eps_b X^(b mod d) modulo Phi_d is the constant -v.
# Two methods: direct (all 2^r signings) and by cells (uses only (1.1): 1, zeta, .., zeta^(d0-1) is a basis
# of Q(zeta_d) over Q(zeta_rad(d)); the cells carry disjoint signs).  The second is validated against the first.
import numpy as np
from fractions import Fraction as Fr
from functools import lru_cache
from collections import Counter


def primes_of(n):
    ps = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            ps.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        ps.append(n)
    return ps


def rad(n):
    x = 1
    for p in primes_of(n):
        x *= p
    return x


def pdiv(a, b):
    a = list(a)
    q = [0] * (len(a) - len(b) + 1)
    for i in range(len(a) - len(b), -1, -1):
        c = a[i + len(b) - 1]
        q[i] = c
        for j, bj in enumerate(b):
            a[i + j] -= c * bj
    assert all(x == 0 for x in a)
    return q


@lru_cache(None)
def cyclo(d):
    a = [-1] + [0] * (d - 1) + [1]
    for e in range(1, d):
        if d % e == 0:
            a = pdiv(a, list(cyclo(e)))
    return tuple(a)


@lru_cache(None)
def redmat(d):
    phi = cyclo(d)
    n = len(phi) - 1
    R = np.zeros((n, d), dtype=np.float64)
    v = [0] * n
    v[0] = 1
    for j in range(d):
        R[:, j] = v
        top = v[-1]
        v = [0] + v[:-1]
        if top:
            for i in range(n):
                v[i] -= top * phi[i]
    return R


@lru_cache(None)
def signs(n):
    idx = np.arange(1 << n, dtype=np.int64)[:, None]
    return (((idx >> np.arange(n)) & 1) * 2 - 1).astype(np.float64).reshape(1 << n, n)


def vals(S, els, d):
    R = redmat(d)[:, [b % d for b in els]]
    red = S @ R.T
    if red.shape[1] > 1:
        ex = np.all(red[:, 1:] == 0, axis=1)
    else:
        ex = np.ones(len(S), dtype=bool)
    return ex, -red[:, 0]


def layer_matrix(els, m):
    A = np.zeros((len(els), m))
    for i, b in enumerate(els):
        if b % 3 == 1:
            A[i, b % m] += 1
        elif b % 3 == 2:
            A[i, b % m] -= 1
    return A


def direct(D, d):
    """counts of signings in E, E0, E1 (out of 2^r); D residues modulo L with d | L, 3 | d."""
    r = len(D)
    S = signs(r)
    ex, v = vals(S, D, d)
    new = ex.copy()
    for p in primes_of(d):
        ex2, v2 = vals(S, D, d // p)
        new &= ~(ex2 & (v2 == v))
    E = new & (np.mod(v - r, 2) == 0)
    an = np.any((S @ layer_matrix(D, d // 3)) != 0, axis=1)
    return int(E.sum()), int((E & ~an).sum()), int((E & an).sum())


def pnew_direct(F, m):
    """count of signings with v_m(F) new at m and v_m = |F| mod 2."""
    r = len(F)
    S = signs(r)
    ex, v = vals(S, F, m)
    new = ex.copy()
    for p in primes_of(m):
        ex2, v2 = vals(S, F, m // p)
        new &= ~(ex2 & (v2 == v))
    return int((new & (np.mod(v - r, 2) == 0)).sum())


def cell_states(D, d, layer):
    d0 = d // rad(d)
    ps = primes_of(d)
    cells = {0: []}
    for b in D:
        cells.setdefault(b % d0, []).append(b % d)
    out = []
    for c, els in cells.items():
        n = len(els)
        S = signs(n)
        red = S @ redmat(d)[:, els].T
        ok = np.all(red[:, 1:] == 0, axis=1)
        if c != 0:
            ok &= (red[:, 0] == 0)
        Sx = S[ok]
        keys = [(-red[ok, 0]).astype(np.int64)[:, None]]
        for p in ps:
            e = d // p
            keys.append((Sx @ redmat(e)[:, [b % e for b in els]].T).astype(np.int64))
        if layer:
            keys.append(np.any((Sx @ layer_matrix(els, d // 3)) != 0, axis=1).astype(np.int64)[:, None])
        else:
            keys.append(np.zeros((len(Sx), 1), dtype=np.int64))
        K = np.hstack(keys)
        out.append(Counter(map(tuple, K.tolist())))
    return out


def by_cells(D, d, layer=True):
    """counts of signings in E0 and E1 (layer=True), or (count of the event, 0) for layer=False."""
    r = len(D)
    ps = primes_of(d)
    widths = [redmat(d // p).shape[0] for p in ps]
    st = cell_states(D, d, layer)
    acc = st[0]
    for nxt in st[1:]:
        new = Counter()
        for k1, c1 in acc.items():
            for k2, c2 in nxt.items():
                key = tuple(x + y for x, y in zip(k1[:-1], k2[:-1])) + (k1[-1] | k2[-1],)
                new[key] += c1 * c2
        acc = new
    res = [0, 0]
    for key, cnt in acc.items():
        v = key[0]
        if (v - r) % 2:
            continue
        pos = 1
        isnew = True
        for w in widths:
            seg = key[pos:pos + w]
            pos += w
            if seg[0] == -v and all(x == 0 for x in seg[1:]):
                isnew = False
                break
        if isnew:
            res[key[-1]] += cnt
    return res[0], res[1]


def crt3(t, y, m):
    """the residue b modulo 3m with b = t (mod 3), b = y (mod m); 3 does not divide m."""
    for s in range(3):
        b = y + s * m
        if b % 3 == t % 3:
            return b
    raise ValueError


def P(n, w):
    from math import comb
    if n < abs(w) or (n - w) % 2:
        return Fr(0)
    return Fr(comb(n, (n + w) // 2), 2 ** n)


def Hhat(q):
    return Fr(1025, 524288) / 4 ** (q - 5)
