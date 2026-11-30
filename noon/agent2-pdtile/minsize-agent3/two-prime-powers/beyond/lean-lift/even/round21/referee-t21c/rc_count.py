# Referee's exact counter and structure reader, written from the definitions (not from the author's code).
# A multiset is a list of integers modulo n (n odd, given by its factorisation).  A signing is bad at d
# when sum eps_b zeta^b = 0 at the primitive d-th roots.  Exact criterion used, prime by prime (it is the
# linear independence of 1, zeta_p, ..., zeta_p^(p-2) over the field of the other roots): with p^a || d,
# the sum vanishes iff inside every class modulo p^(a-1) the p partial sums over the classes modulo p^a
# are equal at the roots of order d/p^a.  Each "partial sums equal" is again a signed sum that must vanish,
# so in the end a list of integer forms w with: bad at d  <=>  sum w_i eps_i = 0 for every form.
import numpy as np
from itertools import product


def divisors(fac):
    ps = sorted(fac)
    out = []
    for exps in product(*[range(fac[p] + 1) for p in ps]):
        out.append({p: e for p, e in zip(ps, exps) if e > 0})
    return out


def dval(d):
    v = 1
    for p, e in d.items():
        v *= p ** e
    return v


class Counter:
    def __init__(self, B, fac):
        self.B = list(B)
        self.fac = dict(fac)
        m = self.m = len(B)
        h = self.h = (m - 1) // 2
        k = m - 1 - h
        lo = np.arange(1 << h, dtype=np.int64)
        hi = np.arange(1 << k, dtype=np.int64)
        self.SLO = (1 - 2 * ((lo[:, None] >> np.arange(h)[None, :]) & 1)).astype(np.int16)
        self.SHI = (1 - 2 * ((hi[:, None] >> np.arange(k)[None, :]) & 1)).astype(np.int16)
        self.cache = {}

    def signs(self, idx):
        m = self.m
        S = np.empty((len(idx), m), dtype=np.int16)
        S[:, 0] = 1
        S[:, 1:] = 1 - 2 * ((idx[:, None] >> np.arange(m - 1)[None, :]) & 1)
        return S

    def forms(self, d):
        m = self.m
        fs = [np.ones(m, dtype=np.int16)]
        for p in sorted(d, reverse=True):
            a = d[p]
            q1, q2 = p ** (a - 1), p ** a
            new = []
            for w in fs:
                groups = {}
                for i in np.flatnonzero(w):
                    b = self.B[i] % q2
                    groups.setdefault(b % q1, {}).setdefault(b, []).append(i)
                for g in groups.values():
                    cls = list(g.values())
                    if len(cls) == p:
                        ref = np.zeros(m, dtype=np.int16)
                        ref[cls[0]] = w[cls[0]]
                        for c in cls[1:]:
                            v = ref.copy()
                            v[c] = -w[c]
                            new.append(v)
                    else:
                        for c in cls:
                            v = np.zeros(m, dtype=np.int16)
                            v[c] = w[c]
                            new.append(v)
            fs = new
        return fs

    def bad_at(self, d):
        key = dval(d)
        if key in self.cache:
            return self.cache[key]
        fs = self.forms(d)
        empty = np.zeros(0, dtype=np.int64)
        for w in fs:
            if int(np.abs(w).sum()) % 2:
                self.cache[key] = empty
                return empty
        fs.sort(key=lambda w: -int(np.abs(w).sum()))
        h = self.h
        mask = None
        used = 0
        for w in fs:
            A = self.SLO @ w[1:h + 1]
            Bv = self.SHI @ w[h + 1:] + w[0]
            t = (Bv[:, None] + A[None, :]) == 0
            mask = t if mask is None else (mask & t)
            used += 1
            if used >= 6 or np.count_nonzero(mask) <= 20000:
                break
        idx = np.flatnonzero(mask).astype(np.int64)
        if len(fs) > used and len(idx):
            S = self.signs(idx)
            keep = np.ones(len(idx), dtype=bool)
            for w in fs[used:]:
                keep &= (S @ w) == 0
            idx = idx[keep]
        self.cache[key] = idx
        return idx

    def union(self, ds):
        parts = [self.bad_at(d) for d in ds]
        parts = [x for x in parts if len(x)]
        if not parts:
            return np.zeros(0, dtype=np.int64)
        return np.unique(np.concatenate(parts))

    def sum0(self, idx):
        if len(idx) == 0:
            return np.zeros(0, dtype=bool)
        return self.signs(idx).sum(axis=1) == 0


# ---------- the trees ----------
def level_groups(B, p, i):
    """groups at level i of the p-tree: dict class mod p^(i-1) -> dict class mod p^i -> list of indices"""
    q1, q2 = p ** (i - 1), p ** i
    g = {}
    for k, b in enumerate(B):
        g.setdefault(b % q1, {}).setdefault(b % q2, []).append(k)
    return g


def live_levels(B, p, a):
    return [i for i in range(1, a + 1) if any(len(g) == p for g in level_groups(B, p, i).values())]


def split3(B, a3):
    for j in range(1, a3 + 1):
        g = level_groups(B, 3, j)
        if len(g) != 1:
            raise AssertionError("split order")
        cls = list(g.values())[0]
        if len(cls) > 1:
            return j, sorted(cls.values(), key=lambda c: -len(c))
    return None, [list(range(len(B)))]


def single_structure(B, p, a):
    """level i with B in one class mod p^(i-1) and classes (big, 1^(p-1)) mod p^i, or None"""
    for i in range(1, a + 1):
        g = level_groups(B, p, i)
        if len(g) != 1:
            return None
        cls = list(g.values())[0]
        if len(cls) > 1:
            sz = sorted(len(c) for c in cls.values())
            if len(cls) == p and sz[:-1] == [1] * (p - 1) and sz[-1] >= 2:
                return i
            return None
    return None
