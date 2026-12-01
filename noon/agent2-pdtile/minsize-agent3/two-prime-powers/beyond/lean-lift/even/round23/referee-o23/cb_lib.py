# cb_lib.py -- copy COUNTS-B of the referee of O23: an exact counter of my own, from the definition.
# A signing eps of the multiset B (elements of Z_n) is bad at d iff sum eps_b zeta_d^b = 0.
# Exact criterion used (proved in my notes, uses only linear independence over cyclotomic fields):
#   d = p^a * e, p prime not dividing e.  For every class of B modulo p^(a-1) (a "group") the p sub-sums over its
#   classes modulo p^a, taken at a primitive e-th root, are equal.  Fewer than p occupied: each occupied one vanishes
#   at e.  All p occupied: (c_t with +, c_0 with -) vanishes at e for every t != 0.  At e = 1: integer linear form = 0.
# Signings: first sign +, the others by the bits of an index; every set here is closed under negation, so
# the number of signings of a set is 2 * (number of indices).
import numpy as np, math
from math import comb
from collections import defaultdict


def factorint(n):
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
    for p, k in factorint(n).items():
        ds = [d * p ** j for d in ds for j in range(k + 1)]
    return sorted(ds)


class Count:
    def __init__(self, B, n):
        self.B = [b % n for b in B]
        self.n = n
        self.m = m = len(B)
        self.h = h = (m - 1) // 2
        self.g = g = m - 1 - h
        idx = np.arange(1 << h, dtype=np.int64)
        self.lo = [(1 - 2 * ((idx >> j) & 1)).astype(np.int8) for j in range(h)]
        idx = np.arange(1 << g, dtype=np.int64)
        self.hi = [(1 - 2 * ((idx >> j) & 1)).astype(np.int8) for j in range(g)]
        self.size = 1 << (m - 1)
        self._bad = {}
        self.zeros = np.zeros(self.size, dtype=bool)
        self.all_items = tuple((j, 1) for j in range(m))

    def form(self, items):
        """boolean array: the signings with sum_j s_j eps_j == 0."""
        coef = [0] * self.m
        for j, s in items:
            coef[j] += s
        h, g = self.h, self.g
        lo = np.zeros(1 << h, dtype=np.int8)
        for j in range(h):
            c = coef[1 + j]
            if c:
                lo += np.int8(c) * self.lo[j]
        hi = np.zeros(1 << g, dtype=np.int8)
        for j in range(g):
            c = coef[1 + h + j]
            if c:
                hi += np.int8(c) * self.hi[j]
        hi = hi + np.int8(coef[0])
        return (hi[:, None] == -lo[None, :]).ravel()

    def leaves(self, items, pl):
        if not pl:
            if len(items) % 2:
                return None
            return [tuple(sorted(items))]
        (p, a) = pl[0]
        rest = pl[1:]
        groups = defaultdict(lambda: defaultdict(list))
        pa1, pa = p ** (a - 1), p ** a
        for (j, s) in items:
            b = self.B[j]
            groups[b % pa1][b % pa].append((j, s))
        out = []
        for gkey, subs in groups.items():
            cl = list(subs.values())
            if len(cl) < p:
                for c in cl:
                    r = self.leaves(tuple(c), rest)
                    if r is None:
                        return None
                    out += r
            else:
                cl.sort(key=len)
                neg = [(j, -s) for (j, s) in cl[0]]
                for c in cl[1:]:
                    r = self.leaves(tuple(c + neg), rest)
                    if r is None:
                        return None
                    out += r
        return out

    def bad_items(self, items, d):
        """the signings (of the whole multiset; only the signs on `items` matter) for which the signed
        sub-multiset `items` vanishes at the primitive d-th roots."""
        pl = sorted(factorint(d).items(), reverse=True)
        L = self.leaves(tuple(items), pl)
        if L is None:
            return self.zeros
        res = None
        seen = set()
        for it in sorted(L, key=len):
            neg = tuple((j, -s) for (j, s) in it)
            if it in seen or neg in seen:
                continue
            seen.add(it)
            f = self.form(it)
            res = f if res is None else (res & f)
            if not res.any():
                return self.zeros
        return res

    def bad(self, d):
        if d not in self._bad:
            self._bad[d] = self.bad_items(self.all_items, d)
        return self._bad[d]


def cnt(arr):
    return 2 * int(np.count_nonzero(arr))


# ---------- structure ----------
def level_groups(B, p, a, idxs=None):
    """the groups at level a of p: list of groups, each a list of subclasses (lists of indices)."""
    groups = defaultdict(lambda: defaultdict(list))
    pa1, pa = p ** (a - 1), p ** a
    for j, b in enumerate(B):
        if idxs is not None and j not in idxs:
            continue
        groups[b % pa1][b % pa].append(j)
    return [list(s.values()) for s in groups.values()]


def is_live(B, p, a):
    return any(len(g) == p for g in level_groups(B, p, a))


def sizes_of(groups):
    return [tuple(sorted((len(c) for c in g), reverse=True)) for g in groups]


def pure_exact(groups_sizes, p):
    """(number of signings with p equal sums of signs in every group, the same outside sum 0), by the formula."""
    nonfull = 1
    fulls = []
    for g in groups_sizes:
        if len(g) < p:
            for u in g:
                nonfull *= comb(u, u // 2) if u % 2 == 0 else 0
        else:
            dct = {}
            mn = min(g)
            for s in range(-mn, mn + 1):
                if all((r + s) % 2 == 0 for r in g):
                    dct[s] = math.prod(comb(r, (r + s) // 2) for r in g)
            fulls.append(dct)
    dist = {0: 1}
    for dct in fulls:
        nd = defaultdict(int)
        for a, x in dist.items():
            for s, y in dct.items():
                nd[a + s] += x * y
        dist = nd
    total = sum(dist.values()) * nonfull
    out = sum(v for k, v in dist.items() if k != 0) * nonfull
    return total, out


# ---------- the text's numbers (typed from part 1 of the text) ----------
OM5 = [None, 0, 2, 0, 6, 2, 20, 6, 70, 20, 254, 70, 932, 252, 3466, 924, 13006, 3432, 49164]   # omega(1..18), powers of 5
OMALL = [None, 0, 2, 0, 6, 2, 20, 8, 70, 26, 254, 92, 932, 330, 3466]                      # omega(1..14), all prime to 3
OM5OUT_EVEN = {2: 0, 4: 0, 6: 0, 8: 0, 10: 2, 12: 8, 14: 34, 16: 136, 18: 544}


def n5(r):
    return OM5[r + 1] // 2


def nall(r):
    return OMALL[r + 1] // 2


def om5out(u):
    return OM5[u] if u % 2 else OM5OUT_EVEN[u]


def tb(sizes):
    tot = 0
    for k, c0 in enumerate(sizes):
        pr = om5out(c0)
        for k2, c in enumerate(sizes):
            if k2 != k:
                pr *= OM5[c]
        tot += pr
    return tot


def phi7_nosingle(g):
    """(N7): any sum, a full group of 7 without a single element, sizes g."""
    g = sorted(g, reverse=True)
    c = g.count(2)
    w = math.prod(OM5[r + 2] // 2 for r in g if r >= 3)
    if c >= 1:
        if 3 in g:
            return 2 * w
        return 2 * w + 2 ** c * w
    if g == [3] * 7:
        return 4376
    if g == [4] + [3] * 6:
        return 4380
    if g == [5] + [3] * 6:
        return 14590
    if g == [4, 4] + [3] * 5:
        return 4392
    raise ValueError(g)


def group_factor7(g):
    """the factor of one group at a level of 7 for the powers of 5 (the proof of Tool 2''')."""
    if len(g) < 7:
        return math.prod(OM5[u] for u in g)
    if 1 in g:
        return 2 * math.prod(n5(r) for r in g if r >= 2)
    return phi7_nosingle(g)


def tool7_anysum(groups_sizes):
    return math.prod(group_factor7(g) for g in groups_sizes)


def t_rs(r, s):
    if r == 3:
        return 1 if s != 0 else 0
    if r in (4, 6):
        return min(OM5[r + 2] // 2, comb(r, (r + abs(s)) // 2))
    return OM5[r + 2] // 2


def rule7_out22(groups_sizes):
    """Lemma N22c (7), the number for one live level of 7, signings outside sum 0, TIGHT form: the classes of the
    elements outside the full group are the actual ones (the text takes the largest product over partitions of R)."""
    fulls = [g for g in groups_sizes if len(g) == 7]
    if any(1 in g for g in fulls):
        return tool7_anysum(groups_sizes), 'single'
    assert len(fulls) == 1
    G = sorted(fulls[0], reverse=True)
    U = [u for g in groups_sizes if len(g) < 7 for u in g]
    Om = math.prod(OM5[u] for u in U)
    odd_out = any(u % 2 for u in U)
    c = G.count(2)
    big = [r for r in G if r >= 3]
    if c == 0:
        if G == [3] * 7:
            assert sum(U) == 1
            return 0, 'c0'
        assert G == [4] + [3] * 6 and not U
        return 4380, 'c0'
    val = 2 * math.prod(t_rs(r, 2) for r in big) * Om
    if any(r % 2 for r in G):
        val += 2 ** c * math.prod(t_rs(r, 0) for r in big) * Om
        return val, 'c>=1 odd'
    if odd_out:
        val += 2 ** c * math.prod(t_rs(r, 0) for r in big) * Om
    for k, r0 in enumerate(big):
        if r0 in (8, 10):
            w2 = 1 if r0 == 8 else 4
            val += 2 ** c * w2 * math.prod(t_rs(r, 0) for k2, r in enumerate(big) if k2 != k) * Om
    return val, 'c>=1 even'


def crt_build(n, res):
    x = 0
    for pk, r in res.items():
        M = n // pk
        x = (x + r * M * pow(M, -1, pk)) % n
    return x
