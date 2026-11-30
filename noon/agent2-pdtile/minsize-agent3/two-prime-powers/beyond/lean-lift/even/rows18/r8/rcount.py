# Referee's own exact counter, written from the definition (not from the author's code).
# A signing eps of the multiset B (elements of Z_n, n odd) is bad at d | n if sum_b eps_b zeta_d^b = 0.
# Z[zeta_d] = tensor product of Z[zeta_q] over the prime powers q exactly dividing d; zeta_q^r is written in the
# basis 1, zeta, ..., zeta^(phi(q)-1) by the relation Phi_q(x) = sum_{k<p} x^(k q/p) = 0.  A signing is first screened
# by two random integer functionals of the integer vector (a bad signing passes both), then checked with the whole
# integer vector (float64 matrix product of small integers, exact).  Only the half with first sign + is enumerated.
import numpy as np
from math import comb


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


def v3(d):
    v = 0
    while d % 3 == 0:
        d //= 3
        v += 1
    return v


def vec_q(p, k):
    """rows r = 0..q-1: zeta_q^r in the basis zeta^0..zeta^(phi-1), q = p^k"""
    q = p ** k
    s = q // p
    phi = q - s
    M = np.zeros((q, phi), dtype=np.int8)
    for r in range(q):
        if r < phi:
            M[r, r] = 1
        else:
            t = r - phi  # 0 <= t < s ; x^((p-1)s + t) = - sum_{k<p-1} x^(k s + t)
            for kk in range(p - 1):
                M[r, kk * s + t] = -1
    return M


class Counter:
    def __init__(self, n, seed=12345, exact=True):
        assert n % 2 == 1
        self.n = n
        self.divs = divisors(n)
        self.exact = exact
        rng = np.random.default_rng(seed)
        self.R = {}
        self.F = {}
        for d in self.divs:
            if d == 1:
                continue
            mats = [vec_q(p, a) for p, a in sorted(factor(d).items())]
            qs = [p ** a for p, a in sorted(factor(d).items())]
            rows = []
            for r in range(d):
                v = np.array([1], dtype=np.int8)
                for M, q in zip(mats, qs):
                    v = np.kron(v, M[r % q])
                rows.append(v)
            R = np.array(rows, dtype=np.int8)
            w = rng.integers(-(1 << 40), 1 << 40, size=(R.shape[1], 2), dtype=np.int64)
            self.F[d] = R.astype(np.int64) @ w
            if exact:
                self.R[d] = R

    @staticmethod
    def allsums(vals):
        """all signed sums with first sign +; index bit (k-1) set <=> element k has sign -"""
        arr = np.array([vals[0]], dtype=np.int64)
        for s in vals[1:]:
            arr = np.concatenate((arr + s, arr - s))
        return arr

    def signs(self, idx, m):
        S = np.ones((len(idx), m), dtype=np.float64)
        for k in range(1, m):
            S[:, k] = 1.0 - 2.0 * ((idx >> (k - 1)) & 1)
        return S

    def bad_at(self, B, d):
        """boolean array over the 2^(m-1) signings with first sign +"""
        m = len(B)
        if d == 1:
            return self.allsums([1] * m) == 0
        F = self.F[d]
        r = [b % d for b in B]
        a0 = self.allsums([int(F[x, 0]) for x in r]) == 0
        if not a0.any():
            return a0
        idx = np.nonzero(a0)[0]
        # second functional on the candidates only
        S = None
        if self.exact:
            S = self.signs(idx, m)
            V = self.R[d][r].astype(np.float64)
            ok = ~(S @ V).any(axis=1)
            if not ok.all():
                a0[idx[~ok]] = False
        return a0

    def masks(self, B):
        return {d: self.bad_at(B, d) for d in self.divs}

    def count(self, B):
        tot = None
        for d in self.divs:
            a = self.bad_at(B, d)
            tot = a if tot is None else (tot | a)
        return 2 * int(tot.sum())


def split3(B, n):
    """(j0, classes) : j0 the least j with more than one class modulo 3^j (None if none); classes = lists of indices"""
    a = factor(n).get(3, 0)
    for j in range(1, a + 1):
        cl = {}
        for i, b in enumerate(B):
            cl.setdefault(b % 3 ** j, []).append(i)
        if len(cl) > 1:
            return j, sorted(cl.values(), key=lambda c: (-len(c), c))
    return None, [list(range(len(B)))]


def class_sums(m, cls):
    out = []
    for c in cls:
        ind = [1 if i in c else 0 for i in range(m)]
        arr = np.array([ind[0]], dtype=np.int16)
        for s in ind[1:]:
            arr = np.concatenate((arr + s, arr - s))
        out.append(arr)
    return out


def parts(cnt, B):
    """exact numbers, by the definitions of the text; all counts are of whole signings (the half, doubled)"""
    n = cnt.n
    m = len(B)
    mk = cnt.masks(B)
    j0, cls = split3(B, n)
    F0 = mk[1]
    z = np.zeros_like(F0)
    N = z.copy(); II = z.copy(); III = z.copy(); LOW = z.copy(); ALL = z.copy()
    for d, a in mk.items():
        ALL |= a
        v = v3(d)
        if v == 0:
            N |= a
        elif j0 is None or v < j0:
            LOW |= a
        elif v == j0:
            II |= a
        else:
            III |= a
    res = {'n': n, 'j0': j0, 'split': tuple(len(c) for c in cls)}
    res['bad'] = 2 * int(ALL.sum())
    res['F0'] = 2 * int(F0.sum())
    res['badout'] = 2 * int((ALL & ~F0).sum())
    res['Nprime'] = 2 * int((N & ~F0).sum())
    res['N'] = 2 * int(N.sum())
    res['II'] = 2 * int(II.sum())
    res['IIout'] = 2 * int((II & ~F0).sum())
    res['IIIout'] = 2 * int((III & ~F0).sum())
    res['III'] = 2 * int(III.sum())
    res['low_not_N'] = 2 * int((LOW & ~N).sum())
    res['II_not_N'] = 2 * int((II & ~N).sum())
    if len(cls) == 3:
        s = class_sums(m, cls)
        eq = (s[0] == s[1]) & (s[1] == s[2])
        Eev = eq & ~F0
        res['Eevent'] = 2 * int(Eev.sum())
        res['E_in_II'] = 2 * int((Eev & II).sum())
        res['Sprime'] = 2 * int((II & ~F0 & ~eq).sum())
    res['first'] = {}
    seen = z.copy()
    for d in sorted(mk):
        new = mk[d] & ~seen
        c = 2 * int(new.sum())
        if c:
            res['first'][d] = c
        seen |= mk[d]
    return res


if __name__ == '__main__':
    import sys, time
    t = time.time()
    c = Counter(2835)
    print('tables for Z_2835 in %.1f s' % (time.time() - t))
    named = [
        ('brief 57604', [558, 558, 646, 646, 1355, 1355, 1463, 1463, 1555, 1555, 1599, 1599, 1924, 1924, 2037, 2037, 2381, 2381]),
        ('text (14,2,2) 57594', [244, 244, 252, 252, 651, 651, 1215, 1215, 1647, 1647, 1755, 1755, 1784, 1784, 2598, 2598, 2691, 2691]),
    ]
    for name, B in named:
        t = time.time()
        p = parts(c, B)
        print(name, p, '%.2f s' % (time.time() - t))
