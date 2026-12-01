"""R1084, after the reports: my criterion of r1084lib.py in a sparse form, for moduli too large for an array of
length d.  A signing eps of B is bad at d iff c(x) * prod_{p | d} (x^(d/p) - 1) = 0 modulo x^d - 1, c(x) = sum eps_b x^b.
The product is sum over subsets S of the primes of (-1)^(k - |S|) x^(sum_{p in S} d/p); so the coefficient at a position u
is sum_i eps_i w[i][u] with w[i][u] = sum of the signs of the S with b_i + shift(S) = u (mod d): bad iff every such
integer form vanishes.  Also: the sets Pi(X, Y) and Pi^-(X, Y) (Statement R) from their definitions."""
import itertools
import numpy as np
import r1084lib as L


def bad_at(B, d, sg=None):
    m = len(B)
    if sg is None: sg = L.signs(m)
    if d == 1: return sg.sum(axis=1) == 0
    primes = list(L.factor(d)); k = len(primes); W = {}
    for i, b in enumerate(B):
        for S in itertools.product((0, 1), repeat=k):
            u = (b + sum(d // p for p, s in zip(primes, S) if s)) % d
            W.setdefault(u, np.zeros(m, dtype=np.int64))[i] += (-1) ** (k - sum(S))
    M = np.array(list(W.values()), dtype=np.int64).T
    return ~((sg.astype(np.int64) @ M) != 0).any(axis=1)


def table(B, n):
    sg = L.signs(len(B))
    return {d: bad_at(B, d, sg) for d in L.divisors(n)}


def both(X, Y, n, tx=None, ty=None):
    """(Pi, Pi^-) as boolean matrices: sums not adding up to 0, and for some d = 3^v e (v >= 1) both bad at d and
    not both bad at e (Pi); not both bad at any divisor of e (Pi^-)"""
    tx = tx or table(X, n); ty = ty or table(Y, n)
    sx = L.sums(len(X)); sy = L.sums(len(Y))
    P = np.zeros((len(sx), len(sy)), dtype=bool); Pm = P.copy()
    es = [e for e in L.divisors(n) if e % 3]
    G = {}
    for e in es:
        g = np.zeros_like(P)
        for f in es:
            if e % f == 0: g |= np.outer(tx[f], ty[f])
        G[e] = g
    for d in L.divisors(n):
        v = L.v3(d)
        if v == 0: continue
        e = d // 3 ** v
        o = np.outer(tx[d], ty[d])
        P |= o & ~np.outer(tx[e], ty[e]); Pm |= o & ~G[e]
    ns = (sx[:, None] + sy[None, :]) != 0
    return P & ns, Pm & ns


def sets_of(X, n, tx):
    """N'(X), O*(X) as boolean arrays, and the split level"""
    sx = L.sums(len(X)); j, cl = L.split(X, n)
    npr = np.zeros(len(sx), dtype=bool); ost = npr.copy()
    for d, a in tx.items():
        if d % 3: npr |= a
        elif j is not None and L.v3(d) >= j: ost |= a
    return npr & (sx != 0), ost & (sx != 0), j, tuple(len(c) for c in cl)


def wset(Y, n, ty):
    sy = L.sums(len(Y)); j, cl = L.split(Y, n)
    w = np.zeros(len(sy), dtype=bool)
    if j is None: return w
    for d, a in ty.items():
        v = L.v3(d)
        if v >= j: w |= a & ~ty[d // 3 ** v]
    return w & (sy == 0)
