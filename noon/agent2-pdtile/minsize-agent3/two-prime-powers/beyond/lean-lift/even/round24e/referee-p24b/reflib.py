# Referee's own library (written from the text's definitions; no code of the author's is used).
# A multiset A of r elements of Z_n, n odd.  A signing is bad at d (d | n) if sum eps_b zeta^b = 0 for zeta a primitive
# d-th root of unity, i.e. if the integer polynomial sum eps_b x^(b mod d) is divisible by the cyclotomic polynomial
# Phi_d.  Exact integer arithmetic: x^j is reduced modulo Phi_d by an integer matrix.
import numpy as np
from functools import lru_cache
from math import comb

B = {1: 0, 2: 2, 3: 2, 4: 6, 5: 8, 6: 22, 7: 28, 8: 78, 9: 96, 10: 292, 11: 344, 12: 1078}

# T12, Theorem A, last column (typed by the referee from twelve/t12/result.final.md)
O12 = {(12,): 8, (11, 1): 8, (10, 2): 92, (9, 3): 134, (8, 4): 56, (7, 5): 152, (6, 6): 92, (10, 1, 1): 100,
       (9, 2, 1): 8, (8, 3, 1): 86, (8, 2, 2): 154, (7, 4, 1): 78, (7, 3, 2): 106, (6, 5, 1): 88, (6, 4, 2): 152,
       (6, 3, 3): 134, (5, 5, 2): 104, (5, 4, 3): 148, (4, 4, 4): 138}
# N1, Theorem 5 (512ths there; doubled here), typed by the referee from nine/n1/result.final.md
O10_512 = {(10,): 1, (9, 1): 1, (8, 2): 9, (7, 3): 19, (6, 4): 7, (5, 5): 17, (8, 1, 1): 14, (7, 2, 1): 1,
           (6, 3, 1): 13, (5, 4, 1): 11, (6, 2, 2): 20, (5, 3, 2): 15, (4, 4, 2): 17, (4, 3, 3): 19}
O10 = {s: 2 * v for s, v in O10_512.items()}
# T22, Lemma M10 (b), typed by the referee from round22/t22/result.final.md
M10 = {(10,): 0, (9, 1): 0, (8, 2): 140, (7, 3): 28, (6, 4): 120, (5, 5): 34, (8, 1, 1): 26, (7, 2, 1): 0,
       (6, 3, 1): 24, (5, 4, 1): 0, (6, 2, 2): 80, (5, 3, 2): 24, (4, 4, 2): 72, (4, 3, 3): 36}
# the text's Lemma M12 (b), typed by the referee from the text's Statement 3
M12 = {(12,): 0, (11, 1): 0, (10, 2): 504, (9, 3): 96, (8, 4): 420, (7, 5): 112, (6, 6): 402, (10, 1, 1): 92,
       (9, 2, 1): 0, (8, 3, 1): 78, (8, 2, 2): 282, (7, 4, 1): 0, (7, 3, 2): 42, (6, 5, 1): 80, (6, 4, 2): 240,
       (6, 3, 3): 120, (5, 5, 2): 96, (5, 4, 3): 128, (4, 4, 4): 216}


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def v3(d):
    v = 0
    while d % 3 == 0:
        d //= 3
        v += 1
    return v


def polydiv_exact(num, den):
    num = list(num)
    q = [0] * (len(num) - len(den) + 1)
    for i in range(len(q) - 1, -1, -1):
        c = num[i + len(den) - 1] // den[-1]
        q[i] = c
        for j, dj in enumerate(den):
            num[i + j] -= c * dj
    assert not any(num), "division not exact"
    return q


@lru_cache(None)
def cyclo(d):
    num = [-1] + [0] * (d - 1) + [1]
    for e in divisors(d):
        if e < d:
            num = polydiv_exact(num, cyclo(e))
    return tuple(num)


@lru_cache(None)
def redmat(d):
    phi = cyclo(d)
    k = len(phi) - 1
    low = np.array(phi[:k], dtype=np.int64)
    R = np.zeros((d, k), dtype=np.int64)
    cur = np.zeros(k, dtype=np.int64)
    cur[0] = 1
    for j in range(d):
        R[j] = cur
        top = cur[k - 1]
        nxt = np.zeros(k, dtype=np.int64)
        nxt[1:] = cur[:-1]
        nxt -= top * low
        cur = nxt
    return R


@lru_cache(None)
def signs(r):
    idx = np.arange(1 << r, dtype=np.int64)
    S = np.empty((1 << r, r), dtype=np.int64)
    for i in range(r):
        S[:, i] = 1 - 2 * ((idx >> i) & 1)
    return S


def split_of(A, n):
    """the 3-split and the split level (None if A lies in one class modulo the full power of 3 in n)"""
    K = v3(n)
    for t in range(1, K + 1):
        cl = {}
        for a in A:
            cl[a % 3 ** t] = cl.get(a % 3 ** t, 0) + 1
        if len(cl) > 1:
            return t, tuple(sorted(cl.values(), reverse=True))
    return None, (len(A),)


class Cls:
    """all signings of A on Z_n: for each the set of the divisors at which it is bad (a bit mask)"""

    def __init__(self, A, n):
        self.A = sorted(a % n for a in A)
        self.n = n
        r = len(A)
        self.r = r
        S = signs(r)
        self.sums = S.sum(1)
        self.ds = divisors(n)
        assert len(self.ds) < 63
        mask = np.zeros(1 << r, dtype=np.int64)
        for i, d in enumerate(self.ds):
            M = redmat(d)[[a % d for a in self.A]]
            V = S @ M
            bad = ~V.any(axis=1)
            mask |= bad.astype(np.int64) << i
        self.mask = mask
        self.j, self.split = split_of(self.A, n)
        vs = np.array([v3(d) for d in self.ds])
        def bits(sel):
            m = 0
            for i in range(len(self.ds)):
                if sel[i]:
                    m |= 1 << i
            return m
        self.bit_prime3 = bits(vs == 0)
        if self.j is None:
            self.bit_eq = 0
            self.bit_gt = 0
            self.bit_lt = bits(vs >= 0)
        else:
            self.bit_eq = bits(vs == self.j)
            self.bit_gt = bits(vs > self.j)
            self.bit_lt = bits(vs < self.j)
        self.bad = mask != 0
        self.F0 = self.sums == 0
        # bad at d = 1 is "sum 0" (a check of the table against the definition)
        assert np.array_equal((mask & 1) != 0, self.F0)
        self.N = (mask & self.bit_prime3) != 0
        self.Np = self.N & ~self.F0
        self.II = (mask & self.bit_eq) != 0
        self.III = (mask & self.bit_gt) != 0
        self.O = self.bad & ~self.F0
        self.Zge = self.F0 & (self.II | self.III)
        cls = self.split
        m = 1
        for c in cls:
            m *= B[c]
        self.m = 0 if (self.j is None) else m

    def n_(self, arr):
        return int(arr.sum())

    def groups(self):
        """bad signings grouped by (mask, sum 0?) -> number"""
        g = {}
        idx = np.nonzero(self.bad)[0]
        for i in idx:
            key = (int(self.mask[i]), bool(self.F0[i]))
            g[key] = g.get(key, 0) + 1
        return g


def count_pairs(C, K):
    """pairs (eta, eta') of bad signings of C and K, bad at one common divisor, not both of sum 0;
    returned: all, type A (eta' outside F_0), type B (eta' of sum 0, eta outside F_0)"""
    assert C.n == K.n
    gc, gk = C.groups(), K.groups()
    a = b = 0
    for (m1, z1), c1 in gc.items():
        for (m2, z2), c2 in gk.items():
            if m1 & m2:
                if not z2:
                    a += c1 * c2
                elif not z1:
                    b += c1 * c2
    return a + b, a, b


# ---------------------------------------------------------------- generators (referee's)
def crt(a, K, c, m):
    """the residue modulo 3^K*m that is a modulo 3^K and c modulo m"""
    P = 3 ** K
    if m == 1:
        return a % P
    inv = pow(P, -1, m)
    return (a + P * (((c - a) * inv) % m)) % (P * m)


def fill3(c, level, K, rng, pstay):
    """c three-adic tails (digits at the levels level..K), by a random tree"""
    if c == 0:
        return []
    if level > K:
        return [0] * c
    if c == 1 or rng.random() < pstay:
        dg = rng.integers(0, 3)
        return [dg * 3 ** (level - 1) + t for t in fill3(c, level + 1, K, rng, pstay)]
    # split into two or three parts
    k = 2 if (c == 2 or rng.random() < 0.4) else 3
    while True:
        cuts = sorted(rng.integers(0, c + 1, size=k - 1))
        parts = [b - a for a, b in zip([0] + list(cuts), list(cuts) + [c])]
        if sum(1 for p in parts if p > 0) >= 2:
            break
    digs = rng.permutation(3)[:k]
    out = []
    for p, dg in zip(parts, digs):
        out += [dg * 3 ** (level - 1) + t for t in fill3(p, level + 1, K, rng, pstay)]
    return out


def rand_class(sizes, j, K, m, rng, pstay=0.5):
    """a multiset on Z_(3^K m) with split level j and classes of the given sizes at that level"""
    assert 1 <= j <= K and len(sizes) >= 2
    prefix = int(rng.integers(0, 3 ** (j - 1)))
    digs = rng.permutation(3)[:len(sizes)]
    tails = []
    for c, dg in zip(sizes, digs):
        tails += [prefix + dg * 3 ** (j - 1) + t for t in fill3(c, j + 1, K, rng, pstay)]
    r = len(tails)
    if m == 1:
        res = [0] * r
    else:
        mode = int(rng.integers(0, 5))
        if mode == 0:
            res = [int(rng.integers(0, m))] * r
        else:
            if mode == 1:
                q = int(rng.integers(2, 8))
                pal = [int(x) for x in rng.integers(0, m, size=q)]
            elif mode in (2, 4) and m % 5 == 0:
                base = int(rng.integers(0, m))
                pal = [(base + (m // 5) * i) % m for i in range(5)]
                if mode == 4 and m % 25 == 0:
                    pal += [(base + (m // 25) * i) % m for i in range(1, 5)]
            elif m % 7 == 0:
                base = int(rng.integers(0, m))
                pal = [(base + (m // 7) * i) % m for i in range(7)]
            else:
                base = int(rng.integers(0, m))
                pal = [(base + (m // 5) * i) % m for i in range(5)]
            heavy = rng.random() < 0.6
            res = []
            for _ in range(r):
                if heavy and rng.random() < 0.55:
                    res.append(pal[0])
                else:
                    res.append(pal[int(rng.integers(0, len(pal)))])
    return [int(crt(t, K, c, m)) for t, c in zip(tails, res)]
