"""R20a: an exact counter of my own, and the pieces of the frame of the row (20,2,2) with every clause of the text asserted.

Criterion (integers only, written from the definition).  d = prod p_j^(k_j).  For f(c) = sum of eps_b over b = c (mod d),
eps is bad at d iff f lies in the sum over j of the functions that are constant on the cosets of the subgroup of order p_j
of Z_d, iff prod_j (p_j - p_j E_j) f = 0, E_j = the mean over such a coset.  The value of that product at c in Z_d is
   sum_b eps_b prod_j w_j(b, c),   w_j = p_j - 1 if b = c (mod p_j^(k_j)); -1 if b = c (mod p_j^(k_j - 1)) only; 0 otherwise.
These are my forms (other than the forms of exactn.forms_at, which uses base points); the common zeros are the same set.
A signing is a number s: bit i set means sign -1 on element i.
"""
import itertools
import numpy as np


def factor(n):
    f = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
        p += 1 if p == 2 else 2
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def divisors(n):
    ds = [1]
    for p, k in factor(n).items():
        ds = [d * p ** e for d in ds for e in range(k + 1)]
    return sorted(ds)


def v(p, d):
    k = 0
    while d % p == 0:
        d //= p
        k += 1
    return k


def myforms(B, d):
    """the forms as rows of an integer array: for every c in a product of cosets that B meets, the coefficients prod_j w_j(b, c)"""
    m = len(B)
    fd = sorted(factor(d).items())
    if not fd:
        return np.ones((1, m), dtype=np.int64)
    Bq = [np.array([b % p ** k for b in B], dtype=np.int64) for p, k in fd]
    G = [p ** (k - 1) for p, k in fd]; Ps = [p for p, k in fd]
    seen = set(); cols = []
    for i in range(m):
        key = tuple(int(Bq[j][i] % G[j]) for j in range(len(fd)))
        if key in seen:
            continue
        seen.add(key)
        opts = [key[j] + G[j] * np.arange(Ps[j], dtype=np.int64) for j in range(len(fd))]
        grids = np.meshgrid(*opts, indexing='ij')
        cs = [g.reshape(-1) for g in grids]
        W = np.ones((m, len(cs[0])), dtype=np.int64)
        for j in range(len(fd)):
            r = Bq[j][:, None]; c = cs[j][None, :]
            W *= np.where(r == c, Ps[j] - 1, np.where((r % G[j]) == (c % G[j]), -1, 0))
        cols.append(W)
    W = np.concatenate(cols, axis=1)
    W = W[:, np.any(W != 0, axis=0)]
    first = (W != 0).argmax(axis=0)
    W = W * np.sign(W[first, np.arange(W.shape[1])])
    W = W // np.gcd.reduce(np.abs(W), axis=0)
    W = np.unique(W, axis=1)
    order = np.argsort(-(W != 0).sum(axis=0), kind='stable')
    return np.ascontiguousarray(W[:, order].T)


class Sg:
    def __init__(self, m):
        self.m = m
        self.N = 1 << m
        self.LO = m // 2
        self.mask = (1 << self.LO) - 1

    def tables(self, w):
        lo = np.zeros(1, dtype=np.int32)
        for x in w[:self.LO]:
            lo = np.concatenate([lo, lo + x])
        hi = np.zeros(1, dtype=np.int32)
        for x in w[self.LO:]:
            hi = np.concatenate([hi, hi + x])
        return lo, hi

    def zeros_all(self, w):
        W = sum(w)
        if W % 2:
            return np.zeros(0, dtype=np.int64)
        lo, hi = self.tables(w)
        out = []
        step = 1024
        for a in range(0, len(hi), step):
            hit = (hi[a:a + step, None] + lo[None, :]) == W // 2
            idx = np.flatnonzero(hit.reshape(-1))
            if len(idx):
                out.append(idx + a * len(lo))
        return np.concatenate(out) if out else np.zeros(0, dtype=np.int64)

    def zeros_among(self, w, cand):
        W = sum(w)
        if W % 2:
            return cand[:0]
        lo, hi = self.tables(w)
        vv = hi[cand >> self.LO] + lo[cand & self.mask]
        return cand[vv == W // 2]

    def bad_at(self, B, d):
        forms = myforms(B, d)
        cand = self.zeros_all([int(x) for x in forms[0]])
        k = 1
        while k < len(forms) and len(cand) and (k < 65 or len(cand) > 200000):
            cand = self.zeros_among([int(x) for x in forms[k]], cand)
            k += 1
        if k < len(forms) and len(cand):
            # the remaining forms on the remaining candidates, exactly, by matrix products
            F = forms[k:]
            sg = 1 - 2 * ((cand[:, None] >> np.arange(self.m, dtype=np.int64)[None, :]) & 1)
            pos = 0
            while pos < len(F) and len(cand):
                step = max(1, 20000000 // max(1, len(cand)))
                vals = F[pos:pos + step] @ sg.T
                keep = ~vals.any(axis=0)
                cand = cand[keep]; sg = sg[keep]
                pos += step
        return cand


def bad_sets(B, n, ds=None):
    S = Sg(len(B))
    return {d: S.bad_at(B, d) for d in (divisors(n) if ds is None else ds)}


def popcount(a):
    a = a.astype(np.uint64)
    c = np.zeros(a.shape, dtype=np.int64)
    for k in range(64 // 8):
        pass
    x = a.copy()
    while x.any():
        c += (x & np.uint64(1)).astype(np.int64)
        x >>= np.uint64(1)
    return c


def sigma_bits(idx, bits):
    """sum of the signs on the elements whose bit numbers are in bits"""
    s = np.zeros(len(idx), dtype=np.int64)
    for b in bits:
        s += 1 - 2 * ((idx >> b) & 1)
    return s


def classes(B, q):
    c = {}
    for x in B:
        c[x % q] = c.get(x % q, 0) + 1
    return sorted(c.values(), reverse=True)


def split3(B, n):
    """(j0, list of classes as lists of positions) at the split level, or (None, None)"""
    j = 1
    while n % 3 ** j == 0:
        cl = {}
        for i, x in enumerate(B):
            cl.setdefault(x % 3 ** j, []).append(i)
        if len(cl) > 1:
            return j, sorted(cl.values(), key=lambda t: -len(t))
        j += 1
    return None, None


def order_row(B, n):
    """reorder B as C (twenty), P, P' ; returns (B ordered, j0) ; asserts the 3-split (m-4,2,2)"""
    j0, cl = split3(B, n)
    assert j0 is not None and [len(c) for c in cl] == [len(B) - 4, 2, 2], (j0, cl and [len(c) for c in cl])
    return [B[i] for i in cl[0]] + [B[i] for i in cl[1]] + [B[i] for i in cl[2]], j0
