# Referee's library (prime parts).  Everything from the definitions:
# a decoration is a list of residues modulo M; a row is the vector of the sums of the signs of the copies of each
# distinct residue, with weight = number of signings with these sums (product of binomials).  Q_eps(zeta_d) depends on
# the row only (Q = sum_x s_x zeta^x), so counting rows with weights is counting signings.
# For a divisor d: the remainder of sum_x s_x X^(x mod d) modulo Phi_d (integer arithmetic) is the constant -v
# iff the value v_d exists and equals v.
import math, itertools
from fractions import Fraction as F
from functools import lru_cache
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
        ds = [d * p ** i for d in ds for i in range(a + 1)]
    return sorted(ds)


def polymul(a, b):
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                c[i + j] += x * y
    return c


def polydivexact(a, b):
    a = a[:]
    q = [0] * (len(a) - len(b) + 1)
    for i in range(len(q) - 1, -1, -1):
        q[i] = a[i + len(b) - 1] // b[-1]
        for j, y in enumerate(b):
            a[i + j] -= q[i] * y
    assert all(x == 0 for x in a)
    return q


@lru_cache(maxsize=None)
def cyclo(d):
    num = [-1] + [0] * (d - 1) + [1]
    for e in divisors(d):
        if e < d:
            num = polydivexact(num, list(cyclo(e)))
    return tuple(num)


@lru_cache(maxsize=None)
def redtable(d):
    phi = cyclo(d)
    deg = len(phi) - 1
    T = np.zeros((d, deg), dtype=np.int64)
    cur = [1] + [0] * (deg - 1)
    for x in range(d):
        T[x] = cur
        top = cur[-1]
        new = [0] + cur[:-1]
        if top:
            new = [new[i] - top * phi[i] for i in range(deg)]
        cur = new
    # after d steps we are back at 1
    assert cur == [1] + [0] * (deg - 1)
    return T


def rows(E):
    """distinct residues, rows of class sums (N x m, int16), weights (int64)."""
    cnt = {}
    for x in E:
        cnt[x] = cnt.get(x, 0) + 1
    xs = sorted(cnt)
    ns = [cnt[x] for x in xs]
    m = len(xs)
    N = 1
    for n in ns:
        N *= n + 1
    S = np.zeros((N, m), dtype=np.int16)
    W = np.ones(N, dtype=np.int64)
    rep = 1
    for i, n in enumerate(ns):
        vals = np.arange(-n, n + 1, 2, dtype=np.int16)
        ws = np.array([math.comb(n, t) for t in range(n + 1)], dtype=np.int64)
        idx = (np.arange(N) // rep) % (n + 1)
        S[:, i] = vals[idx]
        W *= ws[idx]
        rep *= n + 1
    return xs, S, W


class Vals:
    """values of the decoration E on Z_M at the divisors in divs (default: all)."""

    def __init__(self, E, M, divs=None):
        self.E = sorted(x % M for x in E)
        self.M = M
        self.r = len(E)
        self.divs = divisors(M) if divs is None else sorted(divs)
        xs, S, W = rows(self.E)
        self.W = W
        self.tot = 1 << self.r
        assert int(W.sum()) == self.tot
        self.ex = {}
        self.val = {}
        for d in self.divs:
            T = redtable(d)
            Rm = T[[x % d for x in xs]]  # m x phi(d)
            vec = S.astype(np.int32) @ Rm.astype(np.int32)
            if vec.shape[1] > 1:
                ex = ~(vec[:, 1:].any(axis=1))
            else:
                ex = np.ones(len(W), dtype=bool)
            self.ex[d] = ex
            self.val[d] = -vec[:, 0]

    def has_value(self, d):
        return bool(self.ex[d].any())

    def other(self, d):
        """mask: value at d exists and is of the other parity (not = r mod 2)."""
        return self.ex[d] & (((self.val[d] - self.r) % 2) == 1)

    def same(self, d):
        return self.ex[d] & (((self.val[d] - self.r) % 2) == 0)

    def new(self, d):
        m = self.ex[d].copy()
        for p in factor(d):
            e = d // p
            m &= ~(self.ex[e] & (self.val[e] == self.val[d]))
        return m

    def count(self, mask):
        return int(self.W[mask].sum())

    def K(self, divs=None, parity='other'):
        """numerator (over 2^r) of the expected number of distinct values of the given parity met at divs."""
        divs = self.divs if divs is None else divs
        total = 0
        seen = []
        for d in divs:
            m = self.other(d) if parity == 'other' else self.same(d)
            for e in seen:
                m &= ~(self.ex[e] & (self.val[e] == self.val[d]))
            seen.append(d)
            total += int(self.W[m].sum())
        return total


def K_pair(E, M):
    V = Vals(E, M)
    return F(V.K(parity='same'), V.tot), F(V.K(parity='other'), V.tot)


def Pn(n, u):
    if (n + u) % 2 or abs(u) > n:
        return F(0)
    return F(math.comb(n, (n + u) // 2), 2 ** n)


def cn(n):
    return F(math.comb(n, n // 2), 2 ** n)


def live_levels(E, M, p):
    """live levels of p for B = E with 0, and the numbers of cells k(p^i) (classes modulo p^(i-1) occupied by B)."""
    b = factor(M).get(p, 0)
    Bm = set(E) | {0}
    lv = []
    kk = {}
    for i in range(1, b + 1):
        occ = {x % p ** i for x in Bm}
        low = {x % p ** (i - 1) for x in Bm}
        kk[i] = len(low)
        if any(all((c + t * p ** (i - 1)) in occ for t in range(p)) for c in low):
            lv.append(i)
    return lv, kk


def single_structure(E, M, p):
    b = factor(M).get(p, 0)
    for j in range(0, b):
        if all(x % p ** j == 0 for x in E):
            ok = True
            for t in range(1, p):
                if sum(1 for x in E if x % p ** (j + 1) == t * p ** j) != 1:
                    ok = False
                    break
            if ok:
                return j
    return None


if __name__ == '__main__':
    # self-check against values quoted in the texts
    print('Z_3 {1,2}:', K_pair([1, 2], 3))
    print('Z_15 one in each nonzero class mod 3, 5:', K_pair([5, 10, 3, 6, 9, 12], 15))
    E = [35, 70] + [21 * t for t in range(1, 5)] + [15 * t for t in range(1, 7)]
    print('Z_105 twelve:', K_pair(E, 105))
    print('Z_5 {1,2,3,4}:', K_pair([1, 2, 3, 4], 5))
    print('Z_25 {5,10,15,20}:', K_pair([5, 10, 15, 20], 25))
    V = Vals([3, 6, 9, 12, 5, 10], 15)
    print('P(v_15 new, other) Z_15 six:', F(V.count(V.new(15) & V.other(15)), V.tot))
