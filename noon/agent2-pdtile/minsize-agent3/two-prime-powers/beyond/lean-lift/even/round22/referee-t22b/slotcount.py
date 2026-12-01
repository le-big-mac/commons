# Referee's second counter (second look): exact counts for multisets with repeated elements.
# Equal elements are one "slot" (element, multiplicity m): the slot's coefficient is m - 2k with weight C(m, k).
# A signing class is a vector of coefficients; "bad at d" is sum_slots coef * zeta_d^elem = 0, decided exactly:
# a 64-bit linear hash finds the candidates among the pairs of half-vectors, and every candidate is then verified
# on the whole integer vectors (tensor basis of Z[zeta_d], from refcount.vec_d).  Weighted counts are numbers of signings.
import numpy as np
from itertools import product
from math import comb
from refcount import divisors, v3, vec_d, split


def slots_of(B):
    d = {}
    for b in B:
        d[b] = d.get(b, 0) + 1
    return list(d.items())


def states(sl):
    ranges = [[(m - 2 * k, comb(m, k)) for k in range(m + 1)] for _, m in sl]
    coefs, weights = [], []
    for tup in product(*ranges):
        coefs.append([c for c, _ in tup])
        w = 1
        for _, x in tup:
            w *= x
        weights.append(w)
    return np.array(coefs, dtype=np.int16).reshape(len(weights), len(sl)), np.array(weights, dtype=np.int64)


class Slots:
    def __init__(self, B, n, seed=12345):
        self.B = list(B); self.n = n
        sl = slots_of(B)
        tot = 1
        for _, m in sl: tot *= m + 1
        cut, acc, bestgap = 1, 1, None
        for i, (_, m) in enumerate(sl[:-1]):
            acc *= m + 1
            gap = abs(acc * acc - tot)
            if bestgap is None or gap < bestgap: bestgap, cut = gap, i + 1
        self.sl1, self.sl2 = sl[:cut], sl[cut:]
        self.C1, self.w1 = states(self.sl1)
        self.C2, self.w2 = states(self.sl2)
        self.W = self.w1[:, None] * self.w2[None, :]
        self.rng = np.random.default_rng(seed)
        self.total = self.C1.sum(axis=1)[:, None] + self.C2.sum(axis=1)[None, :]

    def class_sum(self, members):
        """sum of the coefficients over the slots whose element is in `members` (a set of elements)"""
        m1 = np.array([e in members for e, _ in self.sl1], dtype=bool)
        m2 = np.array([e in members for e, _ in self.sl2], dtype=bool)
        return self.C1[:, m1].sum(axis=1)[:, None] + self.C2[:, m2].sum(axis=1)[None, :]

    def bad(self, d):
        """boolean grid (states of half 1) x (states of half 2): bad at d, exact"""
        V1 = np.array([vec_d(d, e) for e, _ in self.sl1], dtype=np.int16).reshape(len(self.sl1), -1)
        V2 = np.array([vec_d(d, e) for e, _ in self.sl2], dtype=np.int16).reshape(len(self.sl2), -1)
        ph = V1.shape[1]
        r = self.rng.integers(-2 ** 62, 2 ** 62, size=ph, dtype=np.int64)
        h1 = V1.astype(np.int64) @ r; h2 = V2.astype(np.int64) @ r
        H1 = self.C1.astype(np.int64) @ h1
        H2 = -(self.C2.astype(np.int64) @ h2)
        cand = H1[:, None] == H2[None, :]
        ii, jj = np.nonzero(cand)
        grid = np.zeros(cand.shape, dtype=bool)
        if len(ii) == 0:
            return grid
        R1 = (self.C1 @ V1).astype(np.int8)
        R2 = (-(self.C2 @ V2)).astype(np.int8)
        step = max(1, 20_000_000 // ph)
        for s in range(0, len(ii), step):
            a, b = ii[s:s + step], jj[s:s + step]
            ok = (R1[a] == R2[b]).all(axis=1)
            grid[a[ok], b[ok]] = True
        return grid

    def count(self, grid):
        return int(self.W[grid].sum())


def pieces_slots(B, n, only_level=False):
    """the pieces of a multiset with three classes at its first split: dictionary of numbers of signings"""
    j0, sizes, parts = split(B, n)
    S = Slots(B, n)
    cls = [set(B[t] for t in p) for p in parts]
    sums = [S.class_sum(c) for c in cls]
    F0 = S.total == 0
    alleq = np.ones(F0.shape, dtype=bool)
    for s in sums[1:]:
        alleq &= (s == sums[0])
    z = np.zeros(F0.shape, dtype=bool)
    N = z.copy(); II = z.copy(); III = z.copy(); low = z.copy(); anyb = z.copy(); at3 = None
    for d in divisors(n):
        v = v3(d)
        if only_level and v != j0 and d != 1:
            continue
        g = S.bad(d)
        anyb |= g
        if d == 1:
            assert (g == F0).all()
        if v == 0: N |= g
        elif v < j0: low |= g
        elif v == j0:
            II |= g
            if d == 3 ** j0: at3 = g
        else: III |= g
    E = alleq & ~F0
    out = dict(j0=j0, sizes=sizes, F0=S.count(F0), E=S.count(E), E_in_II=bool((E & ~II).sum() == 0),
               at3_is_alleq=bool(at3 is not None and (at3 == alleq).all()),
               Sp=S.count(II & ~F0 & ~alleq), II_out=S.count(II & ~F0))
    if not only_level:
        out.update(bad=S.count(anyb), bad_out=S.count(anyb & ~F0), Np=S.count(N & ~F0), III_out=S.count(III & ~F0),
                   lemT=bool((low & ~N).sum() == 0), R0=bool((anyb & ~F0 & ~N & ~II & ~III).sum() == 0),
                   overlap=S.count(E) + S.count(II & ~F0 & ~alleq) + S.count(III & ~F0) + S.count(N & ~F0) - S.count(anyb & ~F0))
    return out


def nprime_by_Z(XZ, n, zelem):
    """N'(X u Z) for the sub-multiset XZ on Z_n (bad at some e > 1 prime to 3, sum not 0), split by the signs on the
    two equal elements zelem: (a, b) = (equal signs, opposite signs) ; also |N'(X)| is not computed here."""
    S = Slots(XZ, n)
    F0 = S.total == 0
    N = np.zeros(F0.shape, dtype=bool)
    for d in divisors(n):
        if d > 1 and d % 3 != 0:
            N |= S.bad(d)
    Np = N & ~F0
    zc = S.class_sum({zelem})
    return S.count(Np & (zc != 0)), S.count(Np & (zc == 0))
