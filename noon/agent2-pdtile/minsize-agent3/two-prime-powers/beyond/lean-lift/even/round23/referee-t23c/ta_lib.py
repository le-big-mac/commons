# Copy A of the referee: exact counter, written from the definition.
# A signing eps of the multiset B (elements of Z_n) is bad at d | n iff
#   sum_b eps_b X^(b mod d) * prod_{p | d} (X^(d/p) - 1) = 0  modulo X^d - 1
# (the polynomial of class sums modulo d is divisible by the d-th cyclotomic polynomial).
# Signings: the LAST sign is fixed +1; index bit j = 1 means sign +1 for element j (j < m-1).
import numpy as np
from itertools import product


def factor(n):
    f = {}
    p = 3
    while n > 1:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
        p += 2
    return f


def divisors(n):
    ds = [1]
    for p, a in factor(n).items():
        ds = [d * p ** k for d in ds for k in range(a + 1)]
    return sorted(ds)


class Cnt:
    def __init__(self, elems, n):
        self.n = n
        self.e = [int(x) % n for x in elems]
        self.m = len(self.e)
        self.nb = self.m - 1
        self.lo = self.nb // 2
        self.mask = (1 << self.lo) - 1
        self.size = 1 << self.nb

    @staticmethod
    def _tab(cs):
        t = np.zeros(1, dtype=np.int16)
        for c in cs:
            t = np.concatenate([t - c, t + c])
        return t

    def rows(self, d):
        ps = list(factor(d).keys())
        M = {}
        for j, b in enumerate(self.e):
            for S in product((0, 1), repeat=len(ps)):
                pos = (b + sum(d // p for p, s in zip(ps, S) if s)) % d
                sg = -1 if sum(S) % 2 else 1
                M.setdefault(pos, [0] * self.m)[j] += sg
        rows = set()
        for r in M.values():
            if any(r):
                t = tuple(r)
                for x in t:
                    if x:
                        if x < 0:
                            t = tuple(-y for y in t)
                        break
                rows.add(t)
        return sorted(rows, key=lambda r: -sum(1 for x in r if x))

    def bad_at(self, d):
        rows = self.rows(d)
        if not rows:
            return np.arange(self.size, dtype=np.int32)
        for r in rows:
            assert all(abs(x) <= 1 for x in r)
            if sum(1 for x in r if x) % 2:
                return np.zeros(0, dtype=np.int32)
        idx = None
        for r in rows:
            lo = self._tab(r[:self.lo])
            hi = self._tab(r[self.lo:self.nb]) + np.int16(r[self.m - 1])
            if idx is None:
                v = hi[:, None] + lo[None, :]
                idx = np.flatnonzero(v.ravel() == 0).astype(np.int32)
            else:
                v = lo[idx & self.mask] + hi[idx >> self.lo]
                idx = idx[v == 0]
            if idx.size == 0:
                break
        return idx

    def signs(self, idx):
        # sign matrix (len(idx), m) of +-1
        out = np.ones((len(idx), self.m), dtype=np.int8)
        for j in range(self.nb):
            out[:, j] = 2 * ((idx >> j) & 1) - 1
        return out


def tree(elems, p, a):
    """levels[i-1] = list of groups at level i; a group = list of subclasses (lists of element indices)."""
    levels = []
    for i in range(1, a + 1):
        groups = {}
        for j, b in enumerate(elems):
            groups.setdefault(b % p ** (i - 1), {}).setdefault(b % p ** i, []).append(j)
        levels.append([list(g.values()) for g in groups.values()])
    return levels


def live_levels(levels, p):
    return [i + 1 for i, gs in enumerate(levels) if any(len(g) == p for g in gs)]


def first_split(levels):
    """(level, sorted sizes) of the first level at which the multiset is not in one class; None if never."""
    for i, gs in enumerate(levels):
        if len(gs) == 1 and len(gs[0]) > 1:
            return i + 1, tuple(sorted((len(c) for c in gs[0]), reverse=True)), gs[0]
        if len(gs) > 1:
            raise AssertionError("first split missed")
    return None


def heavy_level(levels, p, m):
    fs = first_split(levels)
    if fs is None:
        return None
    lev, sizes, cls = fs
    if sizes == (m - p + 1,) + (1,) * (p - 1) and m - p + 1 >= 2:
        return lev
    return None


def crt(res, mods):
    n = 1
    for q in mods:
        n *= q
    x = 0
    for r, q in zip(res, mods):
        nq = n // q
        x += r * nq * pow(nq, -1, q)
    return x % n


def assign(spec, p, a, order, rng):
    """spec: list of children at the top level (at most p); a child is an int k (k elements, deeper digits 0)
    or a list (a subtree at the next level).  Elements are taken from `order` leaf by leaf.
    Returns dict element -> residue modulo p^a."""
    res = {}
    pos = [0]

    def rec(sp, level, base):
        assert len(sp) <= p, (sp, p)
        assert level < a, ("too deep", sp)
        digs = rng.sample(range(p), len(sp))
        for ch, dg in zip(sp, digs):
            val = base + dg * p ** level
            if isinstance(ch, int):
                for _ in range(ch):
                    res[order[pos[0]]] = val
                    pos[0] += 1
            else:
                rec(ch, level + 1, val)

    rec(spec, 0, 0)
    assert pos[0] == len(order), (pos[0], len(order), spec)
    return res


def build(n, specs, rng, m=23):
    """specs: dict p -> (spec, order or None).  Every prime of n must have a spec."""
    f = factor(n)
    mods = [p ** a for p, a in f.items()]
    per = []
    for p, a in f.items():
        spec, order = specs[p]
        if order is None:
            order = list(range(m))
            rng.shuffle(order)
        per.append(assign(spec, p, a, order, rng))
    return [crt([r[j] for r in per], mods) for j in range(m)]
