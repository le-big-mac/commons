# Referee's exact counter, written from the definition (not from the authors' code).
# A signing eps of the multiset B (elements of Z_n, n odd) is bad at d | n if sum_b eps_b zeta^b = 0
# for zeta a primitive d-th root of unity.  Exact integer arithmetic: for d = p^a * d'' (p prime, p not | d''),
# zeta = zeta_(p^a) * x with x of order d''; 1, X, ..., X^(p^a - 1) at zeta_(p^a) have only the relations
# "sum over a coset of the subgroup of order p", and Q(x), Q(zeta_(p^a)) are linearly disjoint, so the sum vanishes
# iff inside every class modulo p^(a-1) the p partial sums (over the classes modulo p^a) at x are equal.
# Recursing over the primes of d gives a list of linear forms with coefficients 0, +1, -1 in the signs;
# bad at d  <=>  all forms vanish.  The forms are solved by a meet in the middle over the two halves of the elements.
import numpy as np


def factorize(n):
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


def divisors(nf):
    ds = [(1, ())]
    for p, a in nf:
        new = []
        for d, fac in ds:
            for k in range(a + 1):
                new.append((d * p ** k, fac + (((p, k),) if k else ())))
        ds = new
    ds.sort()
    return ds


def norm(f):
    for c in f:
        if c:
            if c < 0:
                return tuple(-x for x in f)
            return tuple(f)
    return tuple(f)


def forms_for(B, dfact):
    """list of forms (tuples of 0, +-1) whose common zeros are the signings bad at d; None if there is none."""
    m = len(B)
    forms = [tuple([1] * m)]
    for p, a in dfact:
        pa = p ** a
        pb = p ** (a - 1)
        new = set()
        for f in forms:
            groups = {}
            for i, c in enumerate(f):
                if c:
                    groups.setdefault(B[i] % pb, {}).setdefault(B[i] % pa, []).append(i)
            for g, subs in groups.items():
                if len(subs) < p:
                    for idxs in subs.values():
                        if len(idxs) == 1:
                            return None
                        nf = [0] * m
                        for i in idxs:
                            nf[i] = f[i]
                        new.add(norm(nf))
                else:
                    keys = sorted(subs, key=lambda s: (len(subs[s]), s))
                    ref = subs[keys[0]]
                    for s in keys[1:]:
                        nf = [0] * m
                        for i in subs[s]:
                            nf[i] = f[i]
                        for i in ref:
                            nf[i] = -f[i]
                        new.add(norm(nf))
        forms = list(new)
    return forms


class Counter:
    def __init__(self, m):
        self.m = m
        self.LO = min(12, m - 1)
        self.HB = m - 1 - self.LO
        lo = np.arange(1 << self.LO)
        self.SL = np.array([((lo >> i) & 1) * 2 - 1 for i in range(self.LO)], dtype=np.int16).T
        hi = np.arange(1 << self.HB)
        cols = [((hi >> j) & 1) * 2 - 1 for j in range(self.HB)]
        cols.append(np.ones(1 << self.HB, dtype=np.int64))
        self.SH = np.array(cols, dtype=np.int16).T

    def solve(self, forms):
        """indices (hi * 2^LO + lo) of the signings with the last sign +1 on which all forms vanish."""
        F = np.array(forms, dtype=np.int16)
        L = self.SL @ F[:, :self.LO].T
        H = -(self.SH @ F[:, self.LO:].T)
        both = np.vstack([L, H])
        _, inv = np.unique(both, axis=0, return_inverse=True)
        inv = np.asarray(inv).reshape(-1)
        idL = inv[:L.shape[0]]
        idH = inv[L.shape[0]:]
        order = np.argsort(idL, kind='stable')
        srt = idL[order]
        left = np.searchsorted(srt, idH, 'left')
        right = np.searchsorted(srt, idH, 'right')
        cnt = right - left
        tot = int(cnt.sum())
        if tot == 0:
            return np.zeros(0, dtype=np.int64)
        hrep = np.repeat(np.arange(len(idH), dtype=np.int64), cnt)
        start = np.cumsum(cnt) - cnt
        off = np.arange(tot, dtype=np.int64) - np.repeat(start, cnt) + np.repeat(left, cnt)
        los = order[off]
        return (hrep << self.LO) + los

    def count(self, B, n, by_least=False, want_map=False):
        m = self.m
        assert len(B) == m and n % 2 == 1
        B = [b % n for b in B]
        nf = factorize(n)
        bm = np.zeros(1 << (m - 1), dtype=bool)
        least = {}
        for d, fac in divisors(nf):
            forms = forms_for(B, fac)
            if forms is None:
                continue
            idx = self.solve(forms)
            if len(idx) == 0:
                continue
            if by_least:
                new = int((~bm[idx]).sum())
                if new:
                    least[d] = 2 * new
            bm[idx] = True
        total = 2 * int(bm.sum())
        if want_map:
            return total, least, bm
        if by_least:
            return total, least
        return total


def crt(res, primes):
    """element with the residues res[i] modulo primes[i] (pairwise coprime moduli)."""
    n = 1
    for p in primes:
        n *= p
    x = 0
    for r, p in zip(res, primes):
        q = n // p
        x += r * q * pow(q, -1, p)
    return x % n


def selftest():
    # against floating point on small random multisets
    import random, cmath, math
    rnd = random.Random(5)
    for trial in range(60):
        n = rnd.choice([15, 45, 105, 21, 63, 75, 225, 315, 33, 165, 495, 1155])
        m = rnd.choice([6, 7, 8, 9, 10, 11])
        B = [rnd.randrange(n) for _ in range(m)]
        if trial % 3 == 0:
            # more structure: few classes
            base = [rnd.randrange(n) for _ in range(3)]
            B = [(rnd.choice(base) + rnd.choice([0, 0, n // 3, 2 * n // 3, n // 5 if n % 5 == 0 else 0])) % n for _ in range(m)]
        C = Counter(m)
        got = C.count(B, n)
        ds = [d for d in range(1, n + 1) if n % d == 0]
        want = 0
        for s in range(1 << m):
            eps = [1 if (s >> i) & 1 else -1 for i in range(m)]
            bad = False
            for d in ds:
                z = cmath.exp(2j * math.pi / d)
                # primitive d-th root: all conjugate, one suffices
                v = sum(e * z ** (b % d) for e, b in zip(eps, B))
                if abs(v) < 1e-9:
                    bad = True
                    break
            want += bad
        assert got == want, (n, B, got, want)
    print('selftest: 60 small multisets, exact count equals the floating-point count (ASSERTED)')


if __name__ == '__main__':
    selftest()
