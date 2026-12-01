# rlib.py -- the referee's own exact counter, written from the definitions (no code of the authors).
# A signing eps of a multiset B in Z_n is bad at d | n if sum_b eps_b zeta^b = 0 for a primitive d-th root zeta.
# Exact arithmetic: Z[zeta_d] = tensor of Z[x]/Phi_{p^k}(x) over the prime powers p^k || d; the basis of
# Z[x]/Phi_{p^k} is x^j, j < (p-1)p^(k-1), and x^((p-1)m + r) = -sum_{t<p-1} x^(tm + r), m = p^(k-1).
import numpy as np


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
    for p, k in factorize(n).items():
        ds = [d * p ** t for d in ds for t in range(k + 1)]
    return sorted(ds)


def pp_vec(p, k, j):
    m = p ** (k - 1)
    phi = (p - 1) * m
    j %= p ** k
    if j < phi:
        return {j: 1}
    r = j - phi
    return {r + t * m: -1 for t in range(p - 1)}


def matrix(B, d):
    fac = sorted(factorize(d).items())
    cols = {}
    rows = []
    for b in B:
        vec = {(): 1}
        for p, k in fac:
            pv = pp_vec(p, k, b % p ** k)
            vec = {key + (c,): v * w for key, v in vec.items() for c, w in pv.items()}
        rows.append(vec)
        for key in vec:
            if key not in cols:
                cols[key] = len(cols)
    M = np.zeros((len(B), len(cols)), dtype=np.int16)
    for i, v in enumerate(rows):
        for key, c in v.items():
            M[i, cols[key]] += c
    if M.shape[1] > 1:
        M = np.unique(M, axis=1)
    return M


def half_sums(Mh):
    arr = np.zeros((1, Mh.shape[1]), dtype=np.int16)
    for t in range(Mh.shape[0]):
        arr = np.concatenate([arr + Mh[t], arr - Mh[t]])
    return arr


def bad_at(B, d, a):
    """boolean array over the 2^m signings; index i*2^(m-a)+j, i over the first a elements, bit t set = sign -1."""
    M = matrix(B, d)
    L = np.ascontiguousarray(half_sums(M[:a]))
    R = np.ascontiguousarray(-half_sums(M[a:]))
    ids = {}
    idL = np.empty(L.shape[0], dtype=np.int32)
    for i in range(L.shape[0]):
        idL[i] = ids.setdefault(L[i].tobytes(), len(ids))
    idR = np.empty(R.shape[0], dtype=np.int32)
    for j in range(R.shape[0]):
        idR[j] = ids.get(R[j].tobytes(), -1)
    return (idL[:, None] == idR[None, :]).reshape(-1)


def subset_sum(m, a, positions):
    b = m - a
    ia = np.arange(1 << a)
    ib = np.arange(1 << b)
    l = np.zeros(1 << a, dtype=np.int8)
    r = np.zeros(1 << b, dtype=np.int8)
    for pos in positions:
        if pos < a:
            l += (1 - 2 * ((ia >> pos) & 1)).astype(np.int8)
        else:
            r += (1 - 2 * ((ib >> (pos - a)) & 1)).astype(np.int8)
    return (l[:, None] + r[None, :]).reshape(-1)


def v3(d):
    k = 0
    while d % 3 == 0:
        d //= 3
        k += 1
    return k


def split3(B, n):
    """(j0, classes as lists of positions) or (None, [all]) if B never splits modulo the powers of 3 dividing n."""
    k = v3(n)
    for j in range(1, k + 1):
        cl = {}
        for pos, b in enumerate(B):
            cl.setdefault(b % 3 ** j, []).append(pos)
        if len(cl) > 1:
            return j, sorted(cl.values(), key=lambda c: (-len(c), c))
    return None, [list(range(len(B)))]


class Count:
    """all bad sets of a multiset B on Z_n."""

    def __init__(self, B, n, a=None):
        self.B = list(B)
        self.n = n
        self.m = len(B)
        self.a = self.m // 2 if a is None else a
        self.divs = divisors(n)
        self.bad = {d: bad_at(self.B, d, self.a) for d in self.divs}
        self.F0 = self.bad[1]
        self.j0, self.classes = split3(self.B, n)

    def sum_on(self, positions):
        return subset_sum(self.m, self.a, positions)

    def any_of(self, ds):
        out = np.zeros(1 << self.m, dtype=bool)
        for d in ds:
            out |= self.bad[d]
        return out

    def badall(self):
        return self.any_of(self.divs)

    def N(self):
        return self.any_of([d for d in self.divs if d % 3])

    def Nprime(self):
        return self.N() & ~self.F0

    def E(self):
        return self.any_of([d for d in self.divs if d % 3 and d % 5 and d > 1]) & ~self.F0

    def II(self):
        if self.j0 is None:
            return np.zeros(1 << self.m, dtype=bool)
        return self.any_of([d for d in self.divs if v3(d) == self.j0])

    def III(self):
        if self.j0 is None:
            return np.zeros(1 << self.m, dtype=bool)
        return self.any_of([d for d in self.divs if v3(d) > self.j0])

    def Z(self):
        """bad at some 3^j e (j >= 1, 3 not | e) and at no divisor of this e."""
        out = np.zeros(1 << self.m, dtype=bool)
        es = [e for e in self.divs if e % 3]
        for e in es:
            atdiv = self.any_of([g for g in es if e % g == 0])
            hi = self.any_of([d for d in self.divs if d % 3 == 0 and d // 3 ** v3(d) == e])
            out |= hi & ~atdiv
        return out

    def Y(self):
        """bad at some 3^(j0) e and at no divisor of e, the three class sums not all equal (three classes)."""
        out = np.zeros(1 << self.m, dtype=bool)
        if self.j0 is None or len(self.classes) != 3:
            return out
        es = [e for e in self.divs if e % 3]
        for e in es:
            atdiv = self.any_of([g for g in es if e % g == 0])
            d = 3 ** self.j0 * e
            if d in self.bad:
                out |= self.bad[d] & ~atdiv
        s = [self.sum_on(c) for c in self.classes]
        alleq = (s[0] == s[1]) & (s[1] == s[2])
        return out & ~alleq
