# Referee's own exact counter (written from the definitions, not from the author's code).
# A signing eps of a multiset B on Z_n is bad at d (d | n) iff sum eps_b zeta_d^b = 0 for a primitive d-th root.
# Exact test: Z[zeta_d] = tensor of Z[zeta_q] over the prime powers q = p^k of d; in Z[zeta_q] the powers
# zeta^r with top digit t < p-1 (r = t*p^(k-1) + l) are a Z-basis and zeta^((p-1)p^(k-1)+l) = -sum_{t<p-1} zeta^(t p^(k-1)+l).
import numpy as np, itertools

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
        ds = [d * p ** i for d in ds for i in range(k + 1)]
    return sorted(ds)

def v3(d):
    v = 0
    while d % 3 == 0:
        d //= 3
        v += 1
    return v

_S = {}
def signs(m):
    if m not in _S:
        idx = np.arange(1 << m, dtype=np.int64)
        S = np.empty((1 << m, m), dtype=np.int64)
        for i in range(m):
            S[:, i] = 1 - 2 * ((idx >> i) & 1)
        _S[m] = S
    return _S[m]

def elem_vec(b, d, fd):
    # sparse vector of zeta_d^b in the tensor basis: dict index-tuple -> coefficient
    terms = [((), 1)]
    for p, k in fd:
        q = p ** k
        r = b % q
        low = p ** (k - 1)
        t, l = divmod(r, low)
        if t < p - 1:
            opts = [((p, t, l), 1)]
        else:
            opts = [((p, tt, l), -1) for tt in range(p - 1)]
        terms = [(ix + (o,), c * oc) for ix, c in terms for o, oc in opts]
    return terms

def bad_at(B, d):
    # boolean array over the 2^m signings: bad at d
    m = len(B)
    S = signs(m)
    if d == 1:
        return (S.sum(axis=1) == 0)
    fd = sorted(factor(d).items())
    cols = {}
    for i, b in enumerate(B):
        for ix, c in elem_vec(b, d, fd):
            v = cols.get(ix)
            if v is None:
                v = [0] * m
                cols[ix] = v
            v[i] += c
    uniq = set(tuple(v) for v in cols.values())
    uniq.discard(tuple([0] * m))
    if not uniq:
        return np.ones(1 << m, dtype=bool)
    M = np.array(sorted(uniq), dtype=np.int64).T  # m x ncols
    R = S @ M
    return ~R.any(axis=1)

class An:
    """all data of a multiset A on Z_n: bad[d], lev[v], sums, split level j, classes at j"""
    def __init__(self, A, n, K=None):
        self.A = list(A)
        self.n = n
        m = len(A)
        self.m = m
        self.S = signs(m)
        self.sums = self.S.sum(axis=1)
        self.K = v3(n) if K is None else K
        self.divs = divisors(n)
        self.bad = {d: bad_at(self.A, d) for d in self.divs}
        self.lev = [np.zeros(1 << m, dtype=bool) for _ in range(self.K + 1)]
        for d in self.divs:
            self.lev[v3(d)] |= self.bad[d]
        self.anybad = np.zeros(1 << m, dtype=bool)
        for v in range(self.K + 1):
            self.anybad |= self.lev[v]
        # split level
        self.j = None
        for jj in range(1, self.K + 1):
            if len(set(a % 3 ** jj for a in self.A)) > 1:
                self.j = jj
                break
        if self.j is not None:
            cl = {}
            for i, a in enumerate(self.A):
                cl.setdefault(a % 3 ** self.j, []).append(i)
            self.classes = sorted(cl.values(), key=lambda c: (-len(c), c))
            self.split = tuple(len(c) for c in self.classes)
        else:
            self.classes = [list(range(m))]
            self.split = (m,)
        self.nz = self.sums != 0
        self.N = self.lev[0]
        self.Nprime = self.N & self.nz
        self.O = self.anybad & self.nz
        if self.j is not None:
            st = np.zeros(1 << m, dtype=bool)
            for v in range(self.j, self.K + 1):
                st |= self.lev[v]
            self.Ostar = st & self.nz
            self.Zge = st & (~self.nz)
            # mu: least level >= j at which bad (K+1 if none)
            mu = np.full(1 << m, self.K + 1, dtype=np.int64)
            for v in range(self.K, self.j - 1, -1):
                mu[self.lev[v]] = v
            self.mu = mu
        else:
            self.Ostar = np.zeros(1 << m, dtype=bool)
            self.Zge = np.zeros(1 << m, dtype=bool)
            self.mu = np.full(1 << m, self.K + 1, dtype=np.int64)
    def alpha(self, v):
        return int(self.lev[v].sum())
    def levels_of(self, idx):
        # the levels v >= 1 ... (and 0) at which signing idx is bad
        return [v for v in range(self.K + 1) if self.lev[v][idx]]

def restrict_index(m, sub):
    # for every signing index of m elements, the index of its restriction to the positions in sub
    idx = np.arange(1 << m, dtype=np.int64)
    out = np.zeros(1 << m, dtype=np.int64)
    for k, pos in enumerate(sub):
        out |= ((idx >> pos) & 1) << k
    return out
