"""Referee's own exact counter (written from the definitions; not from the author's code).
A signing of a multiset A of Z_n is bad at d | n if sum eps_a zeta^a = 0 at the primitive d-th roots.
Exact test: the ring Z[x]/(x^d - 1) -> tensor of Z[zeta_q] over the prime powers q || d, each with the integer basis
zeta^r * omega^t (r < q/p, t < p - 1), omega = zeta^(q/p); the image vector is 0 exactly if the sum vanishes."""
import numpy as np
from functools import lru_cache
from collections import Counter


def factorize(n):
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
    for p, a in factorize(n).items():
        ds = [d * p ** k for d in ds for k in range(a + 1)]
    return sorted(ds)


def v3(d):
    v = 0
    while d % 3 == 0:
        d //= 3
        v += 1
    return v


@lru_cache(maxsize=None)
def ppvec(p, a):
    q = p ** a
    f = q // p
    V = np.zeros((q, f * (p - 1)), dtype=np.int32)
    for j in range(q):
        r = j % f
        t = j // f
        if t < p - 1:
            V[j, r * (p - 1) + t] = 1
        else:
            V[j, r * (p - 1):(r + 1) * (p - 1)] = -1
    return V


@lru_cache(maxsize=None)
def vecs(d):
    V = np.ones((d, 1), dtype=np.int32)
    for p, a in factorize(d).items():
        q = p ** a
        W = ppvec(p, a)[np.arange(d) % q]
        V = (V[:, :, None] * W[:, None, :]).reshape(d, -1)
    return V


@lru_cache(maxsize=None)
def signs(m):
    idx = np.arange(1 << m)
    S = np.empty((1 << m, m), dtype=np.int32)
    for i in range(m):
        S[:, i] = 1 - 2 * ((idx >> i) & 1)
    return S


class Mod:
    def __init__(self, n):
        assert n % 2 == 1
        self.n = n
        self.divs = divisors(n)
        self.v = [v3(d) for d in self.divs]
        self.K = v3(n)
        self.e_idx = [self.divs.index(d // 3 ** v3(d)) for d in self.divs]
        self.Vm = [0] * (self.K + 2)
        for k, v in enumerate(self.v):
            self.Vm[v] |= 1 << k
        self.GE = [0] * (self.K + 2)
        for v in range(self.K, -1, -1):
            self.GE[v] = self.GE[v + 1] | self.Vm[v]
        self._good = {}

    def good(self, com):
        """is there d with 3 | d in com whose part prime to 3 is not in com"""
        g = self._good.get(com)
        if g is None:
            g = False
            for k in range(len(self.divs)):
                if self.v[k] >= 1 and (com >> k) & 1 and not (com >> self.e_idx[k]) & 1:
                    g = True
                    break
            self._good[com] = g
        return g

    def levels(self, mask):
        return [v for v in range(self.K + 1) if mask & self.Vm[v]]


def masks(A, M):
    """for every signing of A (index s: bit i set = sign -1 on A[i]) the set of divisors at which it is bad, as a bit mask"""
    m = len(A)
    S = signs(m)
    out = np.zeros(1 << m, dtype=np.int64)
    for k, d in enumerate(M.divs):
        V = vecs(d)[[a % d for a in A]]
        R = S @ V
        bad = ~R.any(axis=1)
        out |= bad.astype(np.int64) << k
    return out


def sums(m):
    return signs(m).sum(axis=1)


def split(C, M):
    """split level and 3-split of the multiset C on Z_n (None, (len,), None if it never meets two classes)"""
    for j in range(1, M.K + 1):
        cl = {}
        for i, c in enumerate(C):
            cl.setdefault(c % 3 ** j, []).append(i)
        if len(cl) > 1:
            parts = sorted(cl.values(), key=lambda t: (-len(t), t))
            return j, tuple(len(t) for t in parts), parts
    return None, (len(C),), None


def pair_count(mx, sx, my, sy, M):
    """pairs (eta, kappa), sums not adding to 0, bad at one common d with 3 | d, not both bad at its part prime to 3"""
    hx = Counter(zip(mx.tolist(), sx.tolist()))
    hy = Counter(zip(my.tolist(), sy.tolist()))
    tot = 0
    for (a, s), c in hx.items():
        if a == 0:
            continue
        for (b, t), c2 in hy.items():
            if s + t == 0 or b == 0:
                continue
            com = a & b
            if com and M.good(com):
                tot += c * c2
    return tot


def pair_count_direct(X, Y, n):
    """the same set, straight from the definition, with no histogram and no bit masks (slow; for checks)"""
    ds = divisors(n)
    SX = signs(len(X))
    SY = signs(len(Y))
    bx = {}
    by = {}
    for d in ds:
        bx[d] = ~(SX @ vecs(d)[[a % d for a in X]]).any(axis=1)
        by[d] = ~(SY @ vecs(d)[[a % d for a in Y]]).any(axis=1)
    sx = SX.sum(axis=1)
    sy = SY.sum(axis=1)
    ok = np.zeros((len(sx), len(sy)), dtype=bool)
    for d in ds:
        if d % 3:
            continue
        e = d // 3 ** v3(d)
        both_d = np.outer(bx[d], by[d])
        both_e = np.outer(bx[e], by[e])
        ok |= both_d & ~both_e
    ok &= (sx[:, None] + sy[None, :]) != 0
    return int(ok.sum())


def count22(B, n, sizes=None):
    """all signings of B (any size up to about 24) by halves: for each divisor the set of bad signings, from the definition.
    returns dict with flags arrays (bool over 2^m signings; index = a + 2^h1 * b)"""
    m = len(B)
    h1 = m // 2
    h2 = m - h1
    M = Mod(n)
    S1 = signs(h1)
    S2 = signs(h2)
    bad = {}
    for k, d in enumerate(M.divs):
        V = vecs(d)
        U = S1 @ V[[a % d for a in B[:h1]]]
        W = -(S2 @ V[[a % d for a in B[h1:]]])
        table = {}
        for a in range(U.shape[0]):
            table.setdefault(U[a].tobytes(), []).append(a)
        table = {key: np.array(val, dtype=np.int64) for key, val in table.items()}
        flag = np.zeros(1 << m, dtype=bool)
        for b in range(W.shape[0]):
            arr = table.get(W[b].tobytes())
            if arr is not None:
                flag[arr + (b << h1)] = True
        bad[d] = flag
    return M, bad
