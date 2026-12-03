# A table for large sizes: the same rule functions as rlib_c.Tab (inherited unchanged), with the numbers of the
# sizes above 200 formed on demand as the text's part 3.0 defines them, and binomial rows formed on demand
# near the middle.
from math import comb
from fractions import Fraction as F
from rlib_c import Tab, read_t200, load_below18, splits

class Lazy(dict):
    def __init__(self, fn):
        super().__init__(); self.fn = fn
    def __missing__(self, k):
        v = self.fn(k); self[k] = v; return v

class RowView:
    def __init__(self, r):
        self.r = r; self.h = (r + 1) // 2
        self.vals = [comb(r, self.h)]
    def __getitem__(self, i):
        k = i - self.h
        assert k >= 0
        v = self.vals
        while len(v) <= k:
            j = self.h + len(v) - 1          # index of the last value
            v.append(v[-1] * (self.r - j) // (j + 1))
        return v[k]

def fl(fr, n):
    return fr.numerator * n // fr.denominator

class Consts:
    def __init__(self, nu=F(16281, 10**6), U=F(1, 4), W=F(3, 4), V=F(11, 20), ua=F(19011, 100000), ub=F(17, 20)):
        self.nu, self.U, self.W, self.V, self.ua, self.ub = nu, U, W, V, ua, ub
    def ubar(self, r):
        return self.ua + self.ub / r

class TabLazy(Tab):
    def __init__(self, path, K=None):
        K = K or Consts()
        self.K = K
        self.binom = Lazy(RowView)
        self.M = Lazy(lambda r: comb(r, r // 2))
        self.Z = Lazy(lambda r: comb(r, r // 2) if r % 2 == 0 else 0)
        def need_above(r):
            assert r > 200, r
        def fNP(r):
            need_above(r); assert r % 2 == 0
            return fl(K.nu, self.Z[r])
        def fNU(r):
            need_above(r)
            if r % 2 == 0:
                return self.Z[r] + self.NP[r]
            return fl(K.ubar(r), self.M[r])
        def fO(r):
            need_above(r)
            return fl(K.U, self.Z[r]) if r % 2 == 0 else fl(K.W, self.M[r])
        def fb(r):
            need_above(r)
            return self.Z[r] + self.O[r]
        def fos(r):
            need_above(r); assert r % 2 == 1
            return fl(K.V, self.M[r])
        def fP(r):
            return self.NP[r] if r % 2 == 0 else self.NU[r]
        self.NP = Lazy(fNP); self.NU = Lazy(fNU); self.O = Lazy(fO); self.b = Lazy(fb); self.os = Lazy(fos); self.P = Lazy(fP)
        # the table up to 200
        head, rows = read_t200(path)
        load_below18(self)
        for r in range(18, 201):
            R = rows[r]
            if r % 2 == 0:
                self.set_even(r, R['N'], b=R['b'])
            else:
                self.set_odd(r, R['N'], b=R['b'], os=R['os'])
