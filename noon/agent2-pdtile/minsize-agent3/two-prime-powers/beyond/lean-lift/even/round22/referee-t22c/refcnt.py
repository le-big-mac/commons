# Referee's own exact counter, written from the definition (not from the authors' libraries).
# A signing eps of a multiset A on Z_n is bad at d | n iff sum eps_b zeta^b = 0 for a primitive d-th root zeta.
# Exact test: Z[zeta_d] = tensor over primes of Z[x]/Phi_{p^k}(x), with basis x^r, r < phi(p^k); the element zeta^b is
# the tensor of the reductions of x^(b mod p^k).  A random integer functional is used as a SIEVE only (a zero vector
# has hash zero); every survivor is tested with the whole integer vector.
import numpy as np
from collections import Counter
INF = 99
def factor(n):
    f = {}; p = 2
    while p * p <= n:
        while n % p == 0: f[p] = f.get(p, 0) + 1; n //= p
        p += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f
def v3(d):
    v = 0
    while d % 3 == 0: d //= 3; v += 1
    return v
def qtab(p, k):
    q = p ** k; s = q // p; ph = q - s
    t = np.zeros((q, ph), dtype=np.int64)
    for r in range(q):
        if r < ph: t[r, r] = 1
        else:
            r0 = r - ph
            for i in range(p - 1): t[r, i * s + r0] = -1
    return t
class Mod:
    def __init__(self, n, seed=20261201):
        self.n = n; self.f = factor(n); self.k3 = self.f.get(3, 0)
        self.divs = [d for d in range(1, n + 1) if n % d == 0]; self.nd = len(self.divs); assert self.nd <= 62
        self.v3 = [v3(d) for d in self.divs]
        rng = np.random.default_rng(seed)
        self.qt = {p ** kk: qtab(p, kk) for p, k in self.f.items() for kk in range(1, k + 1)}
        self.dq = []; self.fn = []
        for d in self.divs:
            qs = [p ** k for p, k in sorted(factor(d).items())]; self.dq.append(qs)
            ph = 1
            for q in qs: ph *= self.qt[q].shape[1]
            self.fn.append(rng.integers(1, 1 << 30, size=ph, dtype=np.int64))
        self.cache = {}
    def vec(self, di, b):
        r = b % self.divs[di]; key = (di, r); got = self.cache.get(key)
        if got is None:
            v = np.ones(1, dtype=np.int64)
            for q in self.dq[di]: v = np.kron(v, self.qt[q][r % q])
            got = (int(v @ self.fn[di]), v); self.cache[key] = got
        return got
    def bits(self, pred):
        return sum(1 << di for di in range(self.nd) if pred(self.v3[di]))
_SUMS = {}
def sums(m):
    if m not in _SUMS:
        s = np.zeros(1, dtype=np.int32)
        for _ in range(m): s = np.concatenate((s + 1, s - 1))
        _SUMS[m] = s
    return _SUMS[m]
def masks(M, A):
    """int64 array over the 2^m signings (bit k of the index = 1: element k has sign -1): bit di set iff bad at divs[di]."""
    m = len(A); res = np.zeros(1 << m, dtype=np.int64)
    ar = np.arange(m)
    for di in range(M.nd):
        hv = [M.vec(di, b) for b in A]
        s = np.zeros(1, dtype=np.int64)
        for h, _ in hv: s = np.concatenate((s + h, s - h))
        cand = np.flatnonzero(s == 0)
        if cand.size == 0: continue
        V = np.array([v for _, v in hv], dtype=np.int32); V = V[:, np.any(V != 0, axis=0)]
        ok = np.ones(cand.size, dtype=bool)
        step = max(256, (1 << 24) // max(1, V.shape[1]))
        for st in range(0, cand.size, step):
            sg = (1 - 2 * ((cand[st:st + step, None] >> ar) & 1)).astype(np.int32)
            ok[st:st + step] = ~np.any(sg @ V, axis=1)
        res[cand[ok]] |= (1 << di)
    return res
def split3(A, k3):
    for j in range(1, k3 + 1):
        c = Counter(a % 3 ** j for a in A)
        if len(c) > 1: return j, tuple(sorted(c.values(), reverse=True))
    return INF, (len(A),)
def classes3(A, j):
    c = {}
    for a in A: c.setdefault(a % 3 ** j, []).append(a)
    return sorted(c.values(), key=lambda x: -len(x))
class Stat:
    """the sets of a class A from the definition"""
    def __init__(self, M, A):
        self.A = list(A); m = len(A); self.m = m
        self.mk = masks(M, A); self.sg = sums(m)
        self.j, self.sp = split3(A, M.k3)
        mk, sg = self.mk, self.sg
        self.bad = mk != 0; self.O = self.bad & (sg != 0)
        bN = M.bits(lambda v: v == 0); bge = M.bits(lambda v: v >= self.j); bgt = M.bits(lambda v: v > self.j); beq = M.bits(lambda v: v == self.j)
        self.N = (mk & bN) != 0; self.Np = self.N & (sg != 0)
        self.II = (mk & beq) != 0; self.III = (mk & bgt) != 0
        self.Zge = (sg == 0) & ((mk & bge) != 0)
        self.below = (mk & ~bge) != 0          # bad at some d with v_3(d) < j
        self.nO = int(self.O.sum()); self.nbad = int(self.bad.sum()); self.nNp = int(self.Np.sum())
        self.nZge = int(self.Zge.sum()); self.nIII = int(self.III.sum()); self.nII = int(self.II.sum())
        # Lemma T, first case, from the definition: bad at some d with v<j  =>  in N
        self.T_ok = not bool(np.any(self.below & ~self.N))
        self.Olevel_ok = not bool(np.any(self.O & ~self.Np & self.below))   # O outside N' only at v >= j
        b = self.bad
        self.grp = Counter(zip(mk[b].tolist(), (sg[b] == 0).tolist()))
def pair_count(S, T):
    """pairs (eta, eta') of bad signings of the two classes, bad at one common divisor, not both of sum 0"""
    tot = 0
    for (a, za), x in S.grp.items():
        for (c, zc), y in T.grp.items():
            if (a & c) and not (za and zc): tot += x * y
    return tot
def float_check(M, A):
    """independent check of masks() by floating point (for small cases)"""
    m = len(A); sg = 1 - 2 * ((np.arange(1 << m)[:, None] >> np.arange(m)) & 1)
    res = np.zeros(1 << m, dtype=np.int64)
    for di, d in enumerate(M.divs):
        z = np.exp(2j * np.pi * (np.array(A) % d) / d)
        res[np.abs(sg @ z) < 1e-7] |= (1 << di)
    return res
