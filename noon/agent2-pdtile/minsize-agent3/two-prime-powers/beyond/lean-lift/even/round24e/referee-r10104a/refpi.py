# Referee's own library: "bad at d" from the definition by an exact integer criterion,
# the sets of a class, the set Pi(X, Y) over all 1024 x 1024 pairs.
# Criterion: f(zeta_d) = 0 for the primitive d-th roots  iff  f(x) * prod_{p | d} (1 - x^(d/p)) = 0 mod (x^d - 1)
# (the product vanishes at every d-th root of unity of order < d and at none of order d).
import numpy as np
from collections import Counter

def factor(n):
    f = {}; p = 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1; n //= p
        p += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f

def divisors(n):
    ds = [1]
    for p, a in factor(n).items():
        ds = [d * p**i for d in ds for i in range(a + 1)]
    return sorted(ds)

_E = {}
def signs(k):
    if k not in _E:
        idx = np.arange(1 << k)
        _E[k] = (1 - 2 * ((idx[:, None] >> np.arange(k)[None, :]) & 1)).astype(np.float32)
    return _E[k]

def bad_at(C, d):
    k = len(C); E = signs(k)
    if d == 1:
        return E.sum(1) == 0
    shifts = [(0, 1)]
    for p in factor(d):
        shifts = shifts + [((s + d // p) % d, -sg) for s, sg in shifts]
    pos = {}; ent = []
    for i, b in enumerate(C):
        for s, sg in shifts:
            j = pos.setdefault((b + s) % d, len(pos))
            ent.append((j, i, sg))
    A = np.zeros((len(pos), k), dtype=np.float32)
    for j, i, sg in ent:
        A[j, i] += sg
    V = E @ A.T
    return ~(V != 0).any(axis=1)

def bad_at_complex(C, d):
    # the definition with complex numbers (a check of bad_at only)
    k = len(C); E = signs(k).astype(np.float64)
    import math
    out = np.ones(1 << k, dtype=bool)
    for t in range(1, d + 1):
        if math.gcd(t, d) == 1:
            z = np.exp(2j * np.pi * t * (np.array(C) % d) / d)
            out &= np.abs(E @ z) < 1e-7
    return out

def v3(n):
    K = 0
    while n % 3 == 0: n //= 3; K += 1
    return K

class Cls:
    def __init__(self, C, n):
        self.C = list(C); self.n = n; k = len(C); self.k = k
        K = v3(n); self.K = K; n1 = n // 3**K; self.es = divisors(n1)
        self.sig = signs(k).sum(1).astype(np.int64)
        self.bad = {(v, e): bad_at(C, 3**v * e) for v in range(K + 1) for e in self.es}
        self.j = None
        for t in range(1, K + 1):
            if len(set(c % 3**t for c in C)) > 1:
                self.j = t; break
        if self.j is None:
            self.split = (k,); self.classes = [list(range(k))]
        else:
            cl = {}
            for i, c in enumerate(C): cl.setdefault(c % 3**self.j, []).append(i)
            self.classes = sorted(cl.values(), key=lambda l: -len(l))
            self.split = tuple(len(l) for l in self.classes)
        z = np.zeros(1 << k, dtype=bool)
        self.L = []
        for v in range(K + 1):
            a = z.copy()
            for e in self.es: a |= self.bad[(v, e)]
            self.L.append(a)
        self.N = self.L[0]
        self.Np = self.N & (self.sig != 0)
        self.anybad = z.copy()
        for a in self.L: self.anybad |= a
        self.O = self.anybad & (self.sig != 0)
        ge = z.copy(); gt = z.copy(); w = z.copy()
        if self.j is not None:
            for v in range(self.j, K + 1):
                ge |= self.L[v]
                if v > self.j: gt |= self.L[v]
                for e in self.es:
                    w |= self.bad[(v, e)] & ~self.bad[(0, e)]
        self.ge = ge                     # bad at some level >= j
        self.Ostar = ge & (self.sig != 0)
        self.Zge = ge & (self.sig == 0)
        self.III = gt                    # bad at some level above j
        self.W = w & (self.sig == 0)
        self.Wall = w                    # bad at some d of level >= j and not at its e

    def levels_of(self, mask):
        # for each signing of the mask: the set of levels >= 1 at which it is bad
        out = {}
        for s in np.nonzero(mask)[0]:
            out[int(s)] = [v for v in range(1, self.K + 1) if self.L[v][s]]
        return out

def pi_set(cx, cy):
    P = np.zeros((1 << cx.k, 1 << cy.k), dtype=bool)
    for v in range(1, cx.K + 1):
        for e in cx.es:
            bx = cx.bad[(v, e)]; by = cy.bad[(v, e)]
            if not bx.any() or not by.any(): continue
            T = np.outer(bx, by)
            T &= ~np.outer(cx.bad[(0, e)], cy.bad[(0, e)])
            P |= T
    P &= (cx.sig[:, None] + cy.sig[None, :]) != 0
    return P

# the three numbers of a class of ten, typed by the referee from R10's Statement O10+ (o*), T22's Lemma M10 (b) (M)
# and the numbers b(r) (m is computed)
B = {1: 0, 2: 2, 3: 2, 4: 6, 5: 8, 6: 22, 7: 28, 8: 78, 9: 96}
OST = {(10,): 0, (9, 1): 0, (7, 2, 1): 0, (8, 2): 16, (8, 1, 1): 26, (7, 3): 36, (6, 4): 12, (6, 3, 1): 24, (6, 2, 2): 38,
       (5, 5): 32, (5, 4, 1): 20, (5, 3, 2): 28, (4, 4, 2): 32, (4, 3, 3): 36}
M10 = {(10,): 0, (9, 1): 0, (8, 2): 140, (7, 3): 28, (6, 4): 120, (5, 5): 34, (8, 1, 1): 26, (7, 2, 1): 0, (6, 3, 1): 24,
       (5, 4, 1): 0, (6, 2, 2): 80, (5, 3, 2): 24, (4, 4, 2): 72, (4, 3, 3): 36}
def mnum(split):
    if len(split) == 1: return 0
    r = 1
    for s in split: r *= B[s]
    return r
SPLITS = [s for s in OST if len(s) > 1]
