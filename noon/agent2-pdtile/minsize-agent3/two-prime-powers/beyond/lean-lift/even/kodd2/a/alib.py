"""Road A library (own code, from the definitions).
A decoration E on Z_M is a dict residue -> multiplicity.  A 'row' gives, for each distinct residue, the sum of the signs
of its copies; its weight is the number of signings with these sums (a product of binomials).  With all multiplicities 1
the rows are the signings.  Q_eps(zeta_d) = -v is decided as in the definition: the remainder of sum_x s_x X^(x mod d)
modulo the cyclotomic polynomial Phi_d is the constant -v.  Exact: small integers carried in float32/float64."""
import numpy as np, math
from fractions import Fraction as Fr
from functools import lru_cache

def divisors(n): return [d for d in range(1, n + 1) if n % d == 0]
def pfac(n):
    out = {}; p = 2
    while p * p <= n:
        while n % p == 0: out[p] = out.get(p, 0) + 1; n //= p
        p += 1
    if n > 1: out[n] = out.get(n, 0) + 1
    return out
def vp(n, p):
    e = 0
    while n % p == 0: n //= p; e += 1
    return e
def pdiv(a, b):
    a = list(a); q = [0] * (len(a) - len(b) + 1)
    for i in range(len(q) - 1, -1, -1):
        q[i] = a[i + len(b) - 1]
        for j, bj in enumerate(b): a[i + j] -= q[i] * bj
    assert not any(a)
    return q
@lru_cache(None)
def cyclo(d):
    num = [-1] + [0] * (d - 1) + [1]
    for e in divisors(d)[:-1]: num = pdiv(num, cyclo(e))
    return tuple(num)
@lru_cache(None)
def redmat(d):
    """d x phi(d): row j = coefficients of X^j mod Phi_d"""
    phi = cyclo(d); m = len(phi) - 1
    R = np.zeros((d, m)); cur = [0] * m; cur[0] = 1
    for j in range(d):
        R[j, :] = cur
        top = cur[m - 1]; cur = [0] + cur[:m - 1]
        if top: cur = [c - top * phi[i] for i, c in enumerate(cur)]
    assert np.abs(R).max() < 2**20
    return R
def rows_of(mults):
    rows = np.zeros((1, 0), dtype=np.float32); w = np.ones(1, dtype=np.int64)
    for n in mults:
        s = np.arange(-n, n + 1, 2, dtype=np.float32)
        c = np.array([math.comb(n, k) for k in range(n + 1)], dtype=np.int64)
        N = len(w)
        rows = np.hstack([np.repeat(rows, len(s), axis=0), np.tile(s, N)[:, None]])
        w = np.repeat(w, len(s)) * np.tile(c, N)
    return rows, w
def nrows(mult):
    n = 1
    for x in mult.values(): n *= x + 1
    return n
class Dec:
    """values of a decoration at every divisor of M, row by row"""
    def __init__(self, M, mult, divs=None):
        self.M = M; self.mult = {x % M: 0 for x in mult}
        for x, n in mult.items(): self.mult[x % M] += n
        self.mult = {x: n for x, n in self.mult.items() if n > 0}
        self.res = sorted(self.mult); self.r = sum(self.mult.values())
        rows, self.w = rows_of([self.mult[x] for x in self.res])
        self.N = len(self.w); self.val = {}
        for d in (divs or divisors(M)):
            O = np.zeros((len(self.res), d))
            for j, x in enumerate(self.res): O[j, x % d] = 1
            P = (O @ redmat(d)).astype(np.float32)
            ex = np.empty(self.N, dtype=bool); v = np.empty(self.N, dtype=np.int32)
            for a in range(0, self.N, 1 << 16):
                Rm = rows[a:a + (1 << 16)] @ P
                ex[a:a + (1 << 16)] = ~np.any(Rm[:, 1:] != 0, axis=1) if Rm.shape[1] > 1 else True
                v[a:a + (1 << 16)] = np.rint(-Rm[:, 0])
            self.val[d] = (ex, v)
    def prob(self, mask): return Fr(int(self.w[mask].sum()), 2**self.r)
    def exists(self, d): return self.val[d][0]
    def new_at(self, d):
        ex, v = self.val[d]; new = ex.copy()
        for p in pfac(d):
            exq, vq = self.val[d // p]; new &= ~(exq & (vq == v))
        return new
    def par(self, d, same):
        """mask: the value at d exists and has the parity of r (same=True) or the other one"""
        ex, v = self.val[d]
        return ex & (((v - self.r) % 2 == 0) == same)
    def K(self, same, divs=None):
        divs = sorted(divs or self.val); tot = np.zeros(self.N, dtype=np.int64)
        for i, d in enumerate(divs):
            ex, v = self.val[d]; new = self.par(d, same).copy()
            for e in divs[:i]:
                exe, ve = self.val[e]; new &= ~(exe & (ve == v))
            tot += new
        return Fr(int((tot * self.w).sum()), 2**self.r)
def occupied_with_zero(mult, m): return {x % m for x in mult} | {0}
def live_levels(mult, p, b):
    """levels i in 1..b of p that are live for B = E with 0; and the number of cells k(p^i) for every i"""
    live = []; k = {}
    for i in range(1, b + 1):
        occ = occupied_with_zero(mult, p**i); cells = {x % p**(i - 1) for x in occ}; k[i] = len(cells)
        if any(all((c + t * p**(i - 1)) in occ for t in range(p)) for c in cells): live.append(i)
    return live, k
if __name__ == '__main__':
    # self-check against known values (the text's kodd_lib.out): {1,2} on Z_3: (1, 1/2); twelve elements on Z_105: (277/256, 337/512);
    # {1,2,3,7,9,11} on Z_15: K_other 1/32; the fours on Z_3: K_same 145/128 (by rows with multiplicities)
    d = Dec(3, {1: 1, 2: 1}); print(d.K(True), d.K(False))
    D105 = [35, 70] + [21 * i for i in range(1, 5)] + [15 * i for i in range(1, 7)]
    d = Dec(105, {x: 1 for x in D105}); print(d.K(True), d.K(False))
    d = Dec(15, {x: 1 for x in [1, 2, 3, 7, 9, 11]}); print(d.K(True), d.K(False))
    d = Dec(3, {1: 4, 2: 4}); print(d.K(True), d.K(False), d.N)
    d = Dec(15, {x: 1 for x in [3, 5, 6, 9, 10, 12]}); print(d.K(True), d.K(False))
