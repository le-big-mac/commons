# COUNTS-A's exact counter, from the definition (referee of O23).  No author's code read.
# A signing eps of the multiset B on Z_n is bad at d (d | n) if sum eps_b zeta_d^b = 0.
# Exact criterion by recursion on the primes of d:  d = p^a * e, p not dividing e.  For every class g of the
# (signed) elements modulo p^(a-1), the p sub-sums over the classes modulo p^a must be equal in Q(zeta_e).
#   fewer than p subclasses occupied: every occupied subclass vanishes at e;
#   all p occupied: (c_t with +, c_0 with -) vanishes at e for every t != 0 (c_0 the smallest subclass).
# At e = 1 a leaf is a linear form with coefficients 0, +1, -1 in the signs that must be 0 (integers).
import numpy as np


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
    for p, a in factor(n).items():
        ds = [d * p ** k for d in ds for k in range(a + 1)]
    return sorted(ds)


class Dead(Exception):
    pass


def leaves(B, coef, plist):
    """coef: dict index -> +1/-1; plist: list of (p, a).  Returns list of dicts (leaf forms)."""
    if len(coef) % 2 == 1 and len(coef) == 1:
        raise Dead()
    if not plist:
        if len(coef) % 2 == 1:
            raise Dead()
        return [coef]
    (p, a), rest = plist[0], plist[1:]
    lo, hi = p ** (a - 1), p ** a
    groups = {}
    for i in coef:
        groups.setdefault(B[i] % lo, {}).setdefault(B[i] % hi, []).append(i)
    out = []
    for g in groups.values():
        classes = list(g.values())
        if len(classes) < p:
            for cl in classes:
                out += leaves(B, {i: coef[i] for i in cl}, rest)
        else:
            classes.sort(key=len)
            c0 = classes[0]
            for cl in classes[1:]:
                cf = {i: coef[i] for i in cl}
                for i in c0:
                    cf[i] = -coef[i]
                out += leaves(B, cf, rest)
    return out


class Counter:
    """All signings with the first sign +.  Index idx in [0, 2^(m-1)): bit j-1 set means element j has sign -."""

    def __init__(self, B, n):
        self.B = [b % n for b in B]
        self.n = n
        self.m = m = len(B)
        self.nlo = (m - 1) // 2
        self.nhi = (m - 1) - self.nlo
        self.size = 1 << (m - 1)
        klo = np.arange(1 << self.nlo, dtype=np.int64)
        khi = np.arange(1 << self.nhi, dtype=np.int64)
        # sign tables: slo[j][k] sign of element 1+j ; shi[j][k] sign of element 1+nlo+j
        self.slo = [(1 - 2 * ((klo >> j) & 1)).astype(np.int8) for j in range(self.nlo)]
        self.shi = [(1 - 2 * ((khi >> j) & 1)).astype(np.int8) for j in range(self.nhi)]
        self.cache = {}

    def tables(self, form):
        lo = np.zeros(1 << self.nlo, dtype=np.int8)
        hi = np.zeros(1 << self.nhi, dtype=np.int8)
        for i, c in form.items():
            if i == 0:
                hi += c
            elif i <= self.nlo:
                lo += c * self.slo[i - 1]
            else:
                hi += c * self.shi[i - 1 - self.nlo]
        return lo, hi

    def forms(self, d):
        fd = factor(d)
        plist = sorted(fd.items(), reverse=True)
        try:
            ls = leaves(self.B, {i: 1 for i in range(self.m)}, plist)
        except Dead:
            return None
        # dedupe (a form and its negative are the same condition)
        seen = {}
        for f in ls:
            key = tuple(sorted(f.items()))
            nkey = tuple(sorted((i, -c) for i, c in f.items()))
            if key in seen or nkey in seen:
                continue
            seen[key] = f
        out = list(seen.values())
        out.sort(key=lambda f: -len(f))
        return out

    def badidx(self, d):
        """sorted array of the indices (first sign +) of the signings bad at d."""
        if d in self.cache:
            return self.cache[d]
        fs = self.forms(d)
        if fs is None:
            r = np.zeros(0, dtype=np.int64)
        else:
            lo, hi = self.tables(fs[0])
            full = (hi[:, None] + lo[None, :]) == 0
            idx = np.flatnonzero(full.ravel()).astype(np.int64)
            mask = (1 << self.nlo) - 1
            for f in fs[1:]:
                if idx.size == 0:
                    break
                lo, hi = self.tables(f)
                v = hi[idx >> self.nlo] + lo[idx & mask]
                idx = idx[v == 0]
            r = idx
        self.cache[d] = r
        return r

    def badmask(self, ds):
        """boolean array over the half space: bad at some member of ds."""
        b = np.zeros(self.size, dtype=bool)
        for d in ds:
            b[self.badidx(d)] = True
        return b

    def by_least(self):
        bad = np.zeros(self.size, dtype=bool)
        res = {}
        for d in divisors(self.n):
            idx = self.badidx(d)
            if idx.size == 0:
                continue
            new = idx[~bad[idx]]
            if new.size:
                res[d] = 2 * int(new.size)
                bad[new] = True
        return 2 * int(bad.sum()), res

    def sums(self):
        """sum of signs of every signing of the half space (int8 array)."""
        lo, hi = self.tables({i: 1 for i in range(self.m)})
        return (hi[:, None] + lo[None, :]).ravel()


def classes(B, q):
    c = {}
    for b in B:
        c[b % q] = c.get(b % q, 0) + 1
    return tuple(sorted(c.values(), reverse=True))


def live_levels(B, p, n):
    """levels i >= 1 with p^i | n at which some class modulo p^(i-1) meets all p classes modulo p^i."""
    out = []
    i = 1
    while n % p ** i == 0:
        g = {}
        for b in B:
            g.setdefault(b % p ** (i - 1), set()).add(b % p ** i)
        if any(len(s) == p for s in g.values()):
            out.append(i)
        i += 1
    return out


def brute(B, n, d):
    """slow check by complex arithmetic for small cases (testing the counter only)."""
    import cmath, itertools
    m = len(B)
    z = [cmath.exp(2j * cmath.pi * (b % d) / d) for b in B]
    out = []
    for k in range(1 << (m - 1)):
        s = z[0]
        for j in range(1, m):
            s += -z[j] if (k >> (j - 1)) & 1 else z[j]
        if abs(s) < 1e-9:
            out.append(k)
    return out
