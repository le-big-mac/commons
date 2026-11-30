# Copy A of the referee: an exact counter of bad signings, divisor by divisor, written from the definition through
# the slice criterion in integers (no array of the size of the modulus), with a check against the definition by
# polynomial division (fa_cnt_check.py); and the numbers of O21's Tool 2'' and of Tool 1 as its TEXT states them.
import numpy as np
from math import comb
from collections import defaultdict


def factor(n):
    f = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            a = 0
            while n % p == 0:
                n //= p
                a += 1
            f.append((p, a))
        p += 1
    if n > 1:
        f.append((n, 1))
    return f


def divisors(n):
    ds = [1]
    for p, a in factor(n):
        ds = [d * p ** k for d in ds for k in range(a + 1)]
    return sorted(ds)


class Signings:
    """All signings of m elements with the first sign +: index k, sign of element j >= 1 is 1 - 2*bit_(j-1)(k)."""

    def __init__(self, B, n):
        self.B = [b % n for b in B]
        self.n = n
        self.m = m = len(B)
        self.nlow = min(10, m - 1)
        self.nhigh = m - 1 - self.nlow
        kl = np.arange(1 << self.nlow, dtype=np.int64)
        kh = np.arange(1 << self.nhigh, dtype=np.int64)
        self.bl = [((kl >> i) & 1).astype(np.int32) for i in range(self.nlow)]
        self.bh = [((kh >> i) & 1).astype(np.int32) for i in range(self.nhigh)]
        self.half = 1 << (m - 1)

    def forms(self, d):
        """The linear forms in the signs that must all vanish for 'bad at d'; None if no signing is bad at d."""
        fac = sorted(factor(d), reverse=True)
        start = {j: 1 for j in range(self.m)}
        return self._rec(fac, start)

    def _rec(self, fac, form):
        form = {j: c for j, c in form.items() if c != 0}
        if not form:
            return []
        if len(form) == 1:
            return None  # one element with a nonzero coefficient: a unit times an integer, never 0
        if not fac:
            return [form]
        (p, a), rest = fac[0], fac[1:]
        groups = defaultdict(lambda: defaultdict(dict))
        lo, hi = p ** (a - 1), p ** a
        for j, c in form.items():
            b = self.B[j]
            groups[b % lo][b % hi][j] = c
        out = []
        for g, subs in groups.items():
            if len(subs) < p:
                # an empty subclass: every occupied subclass must vanish at the rest
                for T in subs.values():
                    r = self._rec(rest, T)
                    if r is None:
                        return None
                    out.extend(r)
            else:
                keys = sorted(subs, key=lambda t: (len(subs[t]), t))
                T0 = subs[keys[0]]
                for t in keys[1:]:
                    f = dict(subs[t])
                    for j, c in T0.items():
                        f[j] = f.get(j, 0) - c
                    r = self._rec(rest, f)
                    if r is None:
                        return None
                    out.extend(r)
        return out

    def solve(self, forms):
        """indices k of the signings (first sign +) on which all forms vanish"""
        if forms is None:
            return np.zeros(0, dtype=np.int64)
        seen = set()
        fl = []
        for f in forms:
            key = tuple(sorted(f.items()))
            neg = tuple(sorted((j, -c) for j, c in f.items()))
            if key in seen or neg in seen:
                continue
            seen.add(key)
            fl.append(f)
        fl.sort(key=lambda f: -len(f))
        idx = None
        for f in fl:
            S = sum(f.values())
            tl = np.zeros(1 << self.nlow, dtype=np.int32)
            th = np.zeros(1 << self.nhigh, dtype=np.int32)
            for j, c in f.items():
                if j == 0:
                    continue
                if j <= self.nlow:
                    tl += c * self.bl[j - 1]
                else:
                    th += c * self.bh[j - 1 - self.nlow]
            if idx is None:
                vals = S - 2 * (th[:, None] + tl[None, :])
                idx = np.flatnonzero(vals.ravel() == 0)
            else:
                vals = S - 2 * (th[idx >> self.nlow] + tl[idx & ((1 << self.nlow) - 1)])
                idx = idx[vals == 0]
            if idx.size == 0:
                break
        if idx is None:
            idx = np.arange(self.half, dtype=np.int64)
        return idx

    def bad_at(self, d):
        return self.solve(self.forms(d))


def union(arrs):
    arrs = [a for a in arrs if a.size]
    if not arrs:
        return np.zeros(0, dtype=np.int64)
    return np.unique(np.concatenate(arrs))


# ---- the structure of a level
def level_groups(B, p, i):
    """groups at level i of p: dict class modulo p^(i-1) -> dict class modulo p^i -> list of indices"""
    g = defaultdict(lambda: defaultdict(list))
    for j, b in enumerate(B):
        g[b % p ** (i - 1)][b % p ** i].append(j)
    return g


def full_groups(B, p, i):
    """list of (sizes sorted down, set of indices) of the full groups at level i of p"""
    out = []
    for g, subs in level_groups(B, p, i).items():
        if len(subs) == p:
            sizes = tuple(sorted((len(v) for v in subs.values()), reverse=True))
            members = set(j for v in subs.values() for j in v)
            out.append((sizes, members))
    return out


# ---- the numbers of the text
OM5 = {1: 0, 2: 2, 3: 0, 4: 6, 5: 2, 6: 20, 7: 6, 8: 70, 9: 20, 10: 254, 11: 70, 12: 932, 13: 252, 14: 3466, 15: 924,
       16: 13006}
OMALL = {1: 0, 2: 2, 3: 0, 4: 6, 5: 2, 6: 20, 7: 8, 8: 70, 9: 26, 10: 254, 11: 92, 12: 932}
N5 = {r: OM5[r + 1] // 2 for r in range(2, 16)}
NALL = {r: OMALL[r + 1] // 2 for r in range(2, 12)}


def parts(total, k, largest=None):
    if largest is None:
        largest = total
    if k == 0:
        if total == 0:
            yield ()
        return
    for a in range(min(largest, total - (k - 1)), 0, -1):
        if a * k < total:
            break
        for rest in parts(total - a, k - 1, a):
            yield (a,) + rest


def allparts(total, largest=None):
    if largest is None:
        largest = total
    if total == 0:
        yield ()
        return
    for a in range(min(largest, total), 0, -1):
        for rest in allparts(total - a, a):
            yield (a,) + rest


class Level:
    """Tool 2'' of O21's text for a level of q, twenty-one elements"""

    def __init__(self, q, om, n, n7rule, M=21):
        self.q, self.om, self.n, self.n7rule, self.M = q, om, n, n7rule, M
        self.wcache = {}

    def phi(self, G):
        if 1 in G:
            v = 2
            for r in G:
                if r >= 2:
                    v *= self.n[r]
            return v
        assert self.n7rule
        c = sum(1 for r in G if r == 2)
        if c == 0:
            assert G == (3,) * 7, G
            return 2 * 3 ** 7 + 2
        w = 1
        for r in G:
            if r >= 3:
                w *= self.om[r + 2] // 2
        if 3 in G:
            return 2 * w
        return 2 * w + 2 ** c * w

    def W(self, R):
        if R == 0:
            return 1
        if R in self.wcache:
            return self.wcache[R]
        best = 0
        for p in allparts(R):
            v = 1
            for u in p:
                v *= self.om[u]
            best = max(best, v)
        for g in range(self.q, R + 1):
            for G1 in parts(g, self.q):
                best = max(best, self.phi(G1) * self.W(R - g))
        self.wcache[R] = best
        return best

    def bound(self, G, R):
        return self.phi(G) * self.W(R)


def tool1_bound(fulls, R):
    """Tool 1: full groups (sizes) at one level of 5 and R other elements"""
    if R % 2:
        return 0
    tot = comb(R, R // 2)
    for G in fulls:
        if len({r % 2 for r in G}) != 1:
            return 0
        mn = min(G)
        s_tot = 0
        for s in range(-mn, mn + 1):
            if (s - mn) % 2 == 0:
                v = 1
                for r in G:
                    v *= comb(r, (r + s) // 2)
                s_tot += v
        tot *= s_tot
    return tot
