# Referee's own core: values of a decoration from the definition.
# Q_eps(zeta_d) is an integer iff the remainder of Q_eps(X) modulo Phi_d(X) is a constant; then v_d = -constant.
# Nothing here is taken from the author's or the brief's code.
import numpy as np, itertools, math
from fractions import Fraction
from functools import lru_cache


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def primes_of(n):
    out = []
    p = 2
    while n > 1:
        if n % p == 0:
            out.append(p)
            while n % p == 0:
                n //= p
        p += 1
    return out


def vp(n, p):
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def polydiv_exact(a, b):
    # a, b coefficient lists low -> high, b monic; exact quotient
    a = list(a)
    db = len(b) - 1
    q = [0] * (len(a) - db)
    for i in range(len(a) - 1, db - 1, -1):
        c = a[i]
        if c:
            q[i - db] = c
            for j in range(db + 1):
                a[i - db + j] -= c * b[j]
    assert all(x == 0 for x in a), "inexact division"
    return q


@lru_cache(maxsize=None)
def cyclo(n):
    num = [-1] + [0] * (n - 1) + [1]
    for e in divisors(n):
        if e < n:
            num = polydiv_exact(num, cyclo(e))
    return tuple(num)


def redvecs(L, d):
    phi = cyclo(d)
    deg = len(phi) - 1
    out = np.zeros((L, deg), dtype=np.int64)
    r = [0] * deg
    r[0] = 1
    for b in range(L):
        out[b] = r
        top = r[-1]
        r = [0] + r[:-1]
        if top:
            r = [r[i] - top * phi[i] for i in range(deg)]
    return out


@lru_cache(maxsize=None)
def signs(r):
    if r == 0:
        return np.ones((1, 0))
    a = np.arange(1 << r, dtype=np.int64)[:, None]
    bits = (a >> np.arange(r)[None, :]) & 1
    return (1 - 2 * bits).astype(np.float64)


class Mod:
    def __init__(self, L):
        self.L = L
        self.divs = divisors(L)
        cols = []
        self.rng = {}
        c = 0
        for d in self.divs:
            R = redvecs(L, d)
            self.rng[d] = (c, c + R.shape[1])
            c += R.shape[1]
            cols.append(R)
        self.M = np.concatenate(cols, axis=1).astype(np.float64)
        assert self.M.shape == (L, L)
        self.primes = primes_of(L)

    def values(self, D):
        """ex[d] (bool per signing), val[d] (float per signing) for every divisor d."""
        S = signs(len(D))
        X = S @ self.M[list(D)] if len(D) else np.zeros((1, self.L))
        ex = {}
        val = {}
        for d in self.divs:
            a, b = self.rng[d]
            if b > a + 1:
                ex[d] = ~np.any(X[:, a + 1:b] != 0, axis=1)
            else:
                ex[d] = np.ones(X.shape[0], dtype=bool)
            val[d] = -X[:, a]
        return ex, val

    def K(self, D, ex=None, val=None):
        """(K_same, K_other, {d: (new same, new other)}) as Fractions; a value is credited to the smallest
        divisor (in size) at which it is met."""
        if ex is None:
            ex, val = self.values(D)
        r = len(D)
        n = 1 << r
        ks = Fraction(0)
        ko = Fraction(0)
        per = {}
        for i, d in enumerate(self.divs):
            new = ex[d].copy()
            for e in self.divs[:i]:
                new &= ~(ex[e] & (val[e] == val[d]))
            same = (np.round(val[d]).astype(np.int64) - r) % 2 == 0
            a = Fraction(int(np.count_nonzero(new & same)), n)
            b = Fraction(int(np.count_nonzero(new & ~same)), n)
            per[d] = (a, b)
            ks += a
            ko += b
        return ks, ko, per


def multisets(elems, r):
    return itertools.combinations_with_replacement(elems, r)


def K_by_sets(mod, D):
    """Slow second method for cross-check: literal set of values per signing."""
    r = len(D)
    ex, val = mod.values(D)
    n = 1 << r
    cs = co = 0
    for i in range(n):
        V = set()
        for d in mod.divs:
            if ex[d][i]:
                V.add(int(round(val[d][i])))
        for v in V:
            if (v - r) % 2 == 0:
                cs += 1
            else:
                co += 1
    return Fraction(cs, n), Fraction(co, n)


if __name__ == "__main__":
    import sys
    L = int(sys.argv[1])
    D = [int(x) % L for x in sys.argv[2].split(",")] if len(sys.argv) > 2 and sys.argv[2] else []
    m = Mod(L)
    ks, ko, per = m.K(D)
    print("L", L, "r", len(D), "K_same", ks, float(ks), "K_other", ko, float(ko))
    for d in m.divs:
        if per[d][0] or per[d][1]:
            print("  d", d, "same", per[d][0], "other", per[d][1])
    if len(D) <= 12:
        print("  by sets:", K_by_sets(m, D))
