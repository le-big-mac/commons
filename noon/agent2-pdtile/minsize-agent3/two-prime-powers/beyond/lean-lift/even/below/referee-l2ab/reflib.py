# reflib.py -- referee's own library (written from R's final text, Statements 2 and 4, and T200's final "Given" (4)).
# Table numbers for the sizes up to 200, hypothesis numbers above; row numbers in exact integers.
import hashlib
from fractions import Fraction as F
from functools import lru_cache
from math import comb, isqrt

TSV = '/home/agent3/lean/lift-check/even/below/t200/numbers-200-circ.tsv'
SHA = '6768bf6d79fdb8c1c68516be8b24f9890af8559b3599db53f44b1d89b31631b3'
NUF = F(16281, 10 ** 6)


@lru_cache(maxsize=None)
def M(r):
    return comb(r, r // 2)


def Z(r):
    return M(r) if r % 2 == 0 else 0


def ubar(r):
    return F(190110, 10 ** 6) + F(85, 100) / r


class Tab:
    def __init__(self):
        data = open(TSV, 'rb').read()
        assert hashlib.sha256(data).hexdigest() == SHA
        # below 18: typed from T200's final text, "Given" (4) (NP, NU, os in T24's words there) and from
        # T200's inputs200.out for b(1..17) (the final text names them "b(1), ..., b(17)" without printing them)
        b = {1: 0, 2: 2, 3: 2, 4: 6, 5: 8, 6: 22, 7: 28, 8: 78, 9: 96, 10: 292, 11: 344, 12: 1078, 13: 1260,
             14: 4046, 15: 4654, 16: 15218, 17: 17394}
        NP = dict(zip(range(2, 18, 2), [0, 0, 0, 0, 2, 8, 34, 136]))
        NUo = dict(zip(range(1, 18, 2), [0, 0, 2, 8, 26, 92, 330, 1202, 4448]))
        os_ = dict(zip(range(3, 14, 2), [0, 2, 8, 30, 124, 626]))
        os_[15] = 3538
        os_[17] = 13072
        n = 0
        for line in data.decode().split('\n'):
            if not line or line[0] == '#' or line.startswith('size'):
                continue
            f = line.split('\t')
            r = int(f[0])
            n += 1
            if f[1] == 'even':
                assert r % 2 == 0
                NP[r] = int(f[2]); b[r] = int(f[3])
            else:
                assert f[1] == 'odd' and r % 2 == 1
                NUo[r] = int(f[2]); b[r] = int(f[3]); os_[r] = int(f[7])
        assert n == 183 and sorted(b) == list(range(1, 201))
        assert sorted(NP) == list(range(2, 201, 2)) and sorted(NUo) == list(range(1, 200, 2))
        assert sorted(os_) == list(range(3, 200, 2))
        self.tb, self.tNP, self.tNUo, self.tos = b, NP, NUo, os_

    # numbers "as in R" of a size r: the table up to 200, the hypothesis numbers above
    @lru_cache(maxsize=None)
    def NP(self, r):
        assert r % 2 == 0 and r >= 2
        if r <= 200:
            return self.tNP[r]
        return (NUF.numerator * M(r)) // NUF.denominator

    @lru_cache(maxsize=None)
    def NU(self, r):
        if r % 2 == 0:
            return M(r) + self.NP(r)
        if r <= 200:
            return self.tNUo[r]
        u = ubar(r)
        return (u.numerator * M(r)) // u.denominator

    @lru_cache(maxsize=None)
    def O(self, r):
        if r <= 200:
            return self.tb[r] - Z(r)
        if r % 2 == 0:
            return M(r) // 4
        return (3 * M(r)) // 4

    def b(self, r):
        return Z(r) + self.O(r)

    @lru_cache(maxsize=None)
    def os(self, r):
        assert r % 2 == 1 and r >= 3
        if r <= 200:
            return self.tos[r]
        return (11 * M(r)) // 20

    def PP(self, a, c):
        Oa, Oc, sa, sc = self.O(a), self.O(c), self.os(a), self.os(c)
        assert sa <= Oa and sc <= Oc
        return (2 * Oa * Oc - (Oa - sa) * (Oc - sc)) // 2

    # ---- pieces of the rules ----
    def P(self, r):
        return self.NP(r) if r % 2 == 0 else self.NU(r)

    def Sbound(self, x, y, z):
        """(D3): the least of five sums; classes of one parity; the three pair sizes are even."""
        Pxy, Pxz, Pyz = self.NP(x + y), self.NP(x + z), self.NP(y + z)
        tX, tY, tZ = (Pxy * Pxz) // 2, (Pxy * Pyz) // 2, (Pxz * Pyz) // 2
        uX = min(tX, Pxy * M(z), Pxz * M(y))
        uY = min(tY, Pxy * M(z), Pyz * M(x))
        uZ = min(tZ, Pxz * M(y), Pyz * M(x))
        d = min(Pxy << z, Pxz << y, Pyz << x)
        return min(tX + tY + tZ, uX + uY + uZ + min(tX, tY, tZ, d), tX + uY + uZ, tY + uX + uZ, tZ + uX + uY)

    def R6(self, x, y, z):
        """X of the parity other than Y, Z: min over the two orders of NU(x+y) min(NU(x+z)//2, M(z)+NP(y+z)//2, 2^z)."""
        hp = self.NP(y + z) // 2
        v1 = self.NU(x + y) * min(self.NU(x + z) // 2, M(z) + hp, 1 << z)
        v2 = self.NU(x + z) * min(self.NU(x + y) // 2, M(y) + hp, 1 << y)
        return min(v1, v2)

    def R6pp(self, x, y, z):
        return min(self.NU(x + y) * M(z), self.NU(x + z) * M(y)) + (self.NP(y + z) << x)

    def R5(self, a, c):
        return 2 * (self.NU(a + 1) // 2) * (self.NU(c + 1) // 2)


def Esum(x, y, z, lo):
    """sum over s of the parity of the classes, |s| >= lo (and s != 0), of the three binomials."""
    t = 0
    par = x % 2
    for s in range(-min(x, y, z), min(x, y, z) + 1):
        if (s - par) % 2 or s == 0 or abs(s) < lo:
            continue
        t += comb(x, (x + s) // 2) * comb(y, (y + s) // 2) * comb(z, (z + s) // 2)
    return t


def sq_up(fr, dig=10 ** 12):
    """an upper bound of the square root of a positive fraction, twelve decimals"""
    n = (fr.numerator * dig * dig) // fr.denominator + 1
    return F(isqrt(n) + 1, dig)


def up6(fr):
    return -((-fr.numerator * 10 ** 6) // fr.denominator)
