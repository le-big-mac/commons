"""Referee B's own evaluator, from the definitions.
A decoration D on Z_L (L odd): for a signing eps, Q(X) = sum eps_b X^b; v is a value at d | L iff
Q(zeta_d) = -v with v an integer, i.e. iff the remainder of Q modulo the cyclotomic polynomial Phi_d is the constant -v.
All signings with the first sign +1 (the map eps -> -eps maps v -> -v and keeps parities, so the averages are the same).
A random integer functional of the non-constant coefficients finds the candidates; each candidate is then verified exactly
(full integer remainder), so the result is exact.
"""
import numpy as np, random
from fractions import Fraction

def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]

def prime_factors(n):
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

def mobius(n):
    f = prime_factors(n)
    if any(e > 1 for e in f.values()):
        return 0
    return -1 if len(f) % 2 else 1

def pmul(a, b):
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                c[i + j] += x * y
    return c

def pdiv_exact(a, b):
    a = a[:]
    q = [0] * (len(a) - len(b) + 1)
    for i in range(len(q) - 1, -1, -1):
        c = a[i + len(b) - 1] // b[-1]
        q[i] = c
        for j, y in enumerate(b):
            a[i + j] -= c * y
    assert not any(a)
    return q

def cyclo(d):
    num, den = [1], [1]
    for e in divisors(d):
        m = mobius(d // e)
        t = [-1] + [0] * (e - 1) + [1]
        if m == 1:
            num = pmul(num, t)
        elif m == -1:
            den = pmul(den, t)
    return pdiv_exact(num, den)

class Ctx:
    def __init__(self, L, seed=12345):
        assert L % 2 == 1
        self.L = L
        self.divs = divisors(L)
        rnd = random.Random(seed + L)
        self.R = {}      # d -> integer array (phi, d): column b = X^b mod Phi_d
        self.h = {}      # d -> int64 array (d,): functional of the non-constant coefficients
        self.c0 = {}
        for d in self.divs:
            if d == 1:
                continue
            phi_poly = cyclo(d)
            phi = len(phi_poly) - 1
            assert phi_poly[-1] == 1
            R = np.zeros((phi, d), dtype=np.int64)
            rem = [0] * phi
            rem[0] = 1
            for b in range(d):
                R[:, b] = rem
                top = rem[-1]
                rem = [0] + rem[:-1]
                if top:
                    for i in range(phi):
                        rem[i] -= top * phi_poly[i]
            assert rem == [1] + [0] * (phi - 1)      # X^d = 1 modulo Phi_d
            self.R[d] = R
            w = np.array([rnd.randrange(1, 1 << 36) for _ in range(phi - 1)], dtype=np.int64) if phi > 1 else np.zeros(0, dtype=np.int64)
            self.h[d] = (w @ R[1:, :]) if phi > 1 else np.zeros(d, dtype=np.int64)
        self.false_pos = 0

    def start(self, b):
        return {d: np.array([self.h[d][b % d]], dtype=np.int64) for d in self.divs if d > 1}

    def extend(self, H, b):
        out = {}
        for d, a in H.items():
            x = self.h[d][b % d]
            out[d] = np.concatenate((a + x, a - x))
        return out

    def triples(self, H, elems):
        """all (signing index, d, v) with v the value at d > 1; exact."""
        r = len(elems)
        res = []
        for d, a in H.items():
            cand = np.flatnonzero(a == 0)
            if cand.size == 0:
                continue
            S = np.ones((cand.size, r), dtype=np.int64)
            for j in range(1, r):
                S[:, j] = 1 - 2 * ((cand >> (j - 1)) & 1)
            Rsel = self.R[d][:, [b % d for b in elems]]
            rem = S @ Rsel.T
            ok = ~rem[:, 1:].any(axis=1)
            nbad = int((~ok).sum())
            if nbad:
                self.false_pos += nbad
                cand = cand[ok]
                rem = rem[ok]
            if cand.size:
                res.append((d, cand, -rem[:, 0]))
        return res

def popcount(x):
    x = x.astype(np.uint64)
    c = np.zeros(x.shape, dtype=np.int64)
    while x.any():
        c += (x & np.uint64(1)).astype(np.int64)
        x >>= np.uint64(1)
    return c

OFF, M = 1 << 12, 1 << 13

def K_from_triples(tr, r, only=None):
    """(count_same_without_v1, count_other) summed over the signings with first sign +; divide by 2^(r-1).
    only: a set of divisors to restrict to (None = all)."""
    ks, ko = [], []
    for d, idx, v in tr:
        if only is not None and d not in only:
            continue
        odd = ((v - r) % 2) != 0
        if odd.any():
            ko.append(idx[odd] * M + (v[odd] + OFF))
        ev = ~odd
        if ev.any():
            i2, v2 = idx[ev], v[ev]
            v1 = -(r - 2 * popcount(i2))          # v_1 = -(sum of signs); sign j is - iff bit j-1 of the index is set
            keep = v2 != v1
            if keep.any():
                ks.append(i2[keep] * M + (v2[keep] + OFF))
    ns = np.unique(np.concatenate(ks)).size if ks else 0
    no = np.unique(np.concatenate(ko)).size if ko else 0
    return ns, no

def K(L, elems, ctx=None):
    """(K_same, K_other) as Fractions."""
    elems = [b % L for b in elems]
    r = len(elems)
    if r == 0:
        return Fraction(1), Fraction(0)
    ctx = ctx or Ctx(L)
    H = ctx.start(elems[0])
    for b in elems[1:]:
        H = ctx.extend(H, b)
    tr = ctx.triples(H, elems)
    ns, no = K_from_triples(tr, r)
    den = 1 << (r - 1)
    return 1 + Fraction(ns, den), Fraction(no, den)

def shape(L, elems):
    """divide by 3 while 3 | L and all elements = 0 mod 3; then the shape of Theorem 2, with (L, elems) after the division."""
    elems = list(elems)
    while L % 3 == 0 and all(b % 3 == 0 for b in elems):
        L //= 3
        elems = [(b // 3) % L for b in elems]
    if L % 3:
        return 'N', L, elems
    n1 = sum(1 for b in elems if b % 3 == 1)
    n2 = sum(1 for b in elems if b % 3 == 2)
    a, b = min(n1, n2), max(n1, n2)
    if a % 2 == 1 and b % 2 == 1:
        s = 'S11' if b == 1 else ('S1n' if a == 1 else 'OO')
    elif (a + b) % 2 == 1:
        odd, even = (a, b) if a % 2 else (b, a)
        s = 'M0' if even == 0 else 'M2'
    else:
        s = 'E0' if a == 0 else 'EE'
    return s, L, elems

BOUND = {'N': 0.163462, 'S11': 0.661843, 'S1n': 0.624608, 'OO': 0.656564, 'M0': 0.636638, 'M2': 0.482953, 'E0': 0.538508, 'EE': 0.413508}
B3 = {'S11': Fraction(1, 2), 'S1n': Fraction(3, 8), 'OO': Fraction(53, 144), 'M0': Fraction(7, 18), 'M2': Fraction(7, 36), 'E0': Fraction(1, 4), 'EE': Fraction(1, 8)}

if __name__ == '__main__':
    tests = [(3, [1, 2]), (3, [1, 1, 2, 2]), (3, [1, 1, 1, 1, 2, 2, 2, 2]), (15, [3, 5, 6, 9, 10, 12]), (15, [1, 2, 3, 7, 9, 11]),
             (105, [35, 70, 21, 42, 63, 84, 15, 30, 45, 60, 75, 90]), (9, [1, 1, 2, 2, 3, 3, 6, 6]),
             (1155, [385, 770] + [231 * t for t in range(1, 5)] + [165 * t for t in range(1, 7)] + [105 * t for t in range(1, 11)])]
    for L, D in tests:
        c = Ctx(L)
        print(L, D, K(L, D, c), 'false positives of the functional:', c.false_pos, shape(L, D)[0])
