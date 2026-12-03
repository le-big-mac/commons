# Referee's own library: the table (T200 (I-circ) with T24's "Given" below 18), the hypothesis
# numbers above 200, the rows by R's words (Statements 4, 2, 1, Remark O7), and the family
# functions F as the text's part 3.4 writes them.  Exact integers and fractions only.
import ast, hashlib
from fractions import Fraction as Fr
from math import comb
from functools import lru_cache

T200 = '/home/agent3/lean/lift-check/even/below/t200/'
NUM = T200 + 'numbers-200-circ.tsv'
INP = T200 + 'inputs200.out'
SHA = '6768bf6d79fdb8c1c68516be8b24f9890af8559b3599db53f44b1d89b31631b3'

NU_ = Fr(16281, 10**6)          # the text's nu
UB = Fr(1, 4); WB = Fr(3, 4); VB = Fr(11, 20)


@lru_cache(maxsize=None)
def M(r):
    return comb(r, r // 2)


def Z(r):
    return comb(r, r // 2) if r % 2 == 0 else 0


def ubar(r):
    assert r % 2 == 1 and r >= 201, r
    return Fr(190110, 10**6) + Fr(85, 100) / r


def load_table():
    raw = open(NUM, 'rb').read()
    assert hashlib.sha256(raw).hexdigest() == SHA
    b = {}; os_ = {}; NP = {}; NUo = {}
    lines = open(INP).read().split('\n')
    gb = ast.literal_eval(lines[0][lines[0].index('{'):])
    gnp = ast.literal_eval(lines[1][lines[1].index('{'):])
    gnu = ast.literal_eval(lines[2][lines[2].index('{'):])
    gos = ast.literal_eval(lines[3][lines[3].index('{'):])
    assert lines[0].startswith('T24 Given b') and lines[1].startswith('NP') and lines[2].startswith('NU') and lines[3].startswith('os')
    for r in range(1, 18):
        b[r] = gb[r]
    for r in range(2, 18, 2):
        NP[r] = gnp[r]
    for r in range(1, 18, 2):
        NUo[r] = gnu[r]
    for r in range(3, 14, 2):
        os_[r] = gos[r]
    os_[15] = 3538; os_[17] = 13072
    seen = []
    for ln in raw.decode().split('\n'):
        if not ln or ln.startswith('#') or ln.startswith('size'):
            continue
        f = ln.split('\t')
        r = int(f[0]); seen.append(r)
        assert f[1] == ('even' if r % 2 == 0 else 'odd')
        if r % 2 == 0:
            NP[r] = int(f[2]); b[r] = int(f[3]); assert f[7] == ''
        else:
            NUo[r] = int(f[2]); b[r] = int(f[3]); os_[r] = int(f[7])
    assert seen == list(range(18, 201)), (seen[:3], seen[-3:], len(seen))
    return b, os_, NP, NUo


TB, TOS, TNP, TNU = load_table()


class Nums:
    """numbers as in R: the table up to 200, the hypothesis numbers above (integer parts)."""
    def __init__(self, nu=NU_):
        self.nu = nu
        self.cb = {}; self.cnp = {}; self.cnu = {}; self.cos = {}

    def NP(self, r):
        assert r % 2 == 0 and r >= 2, r
        if r <= 200:
            return TNP[r]
        if r not in self.cnp:
            self.cnp[r] = (self.nu.numerator * Z(r)) // self.nu.denominator
        return self.cnp[r]

    def NU(self, r):
        assert r >= 1
        if r % 2 == 0:
            return Z(r) + self.NP(r)
        if r <= 200:
            return TNU[r]
        if r not in self.cnu:
            u = ubar(r)
            self.cnu[r] = (u.numerator * M(r)) // u.denominator
        return self.cnu[r]

    def O(self, r):
        assert r >= 1
        if r <= 200:
            return TB[r] - Z(r)
        if r % 2 == 0:
            return Z(r) // 4
        return (3 * M(r)) // 4

    def b(self, r):
        if r <= 200:
            return TB[r]
        return Z(r) + self.O(r)

    def os(self, r):
        assert r % 2 == 1 and r >= 3, r
        if r <= 200:
            return TOS[r]
        return (11 * M(r)) // 20

    def PP(self, a, c):
        Oa, Oc, sa, sc = self.O(a), self.O(c), self.os(a), self.os(c)
        assert sa <= Oa and sc <= Oc
        # floor of Oa*Oc - (Oa-sa)(Oc-sc)/2
        return (2 * Oa * Oc - (Oa - sa) * (Oc - sc)) // 2


def E_sum(x, y, z, smin):
    """sum over s of the parity of the classes, |s| >= smin (s != 0 for even classes: smin=2;
    odd classes: smin=1 for |E|, smin=3 for (O6)), of the product of the three binomials."""
    tot = 0
    lim = min(x, y, z)
    s = smin
    while s <= lim:
        tot += comb(x, (x + s) // 2) * comb(y, (y + s) // 2) * comb(z, (z + s) // 2)
        s += 2
    return 2 * tot


def S_bound(N, x, y, z):
    """the bound for S' of (D3): three classes of one parity; P = NP of the pair sizes."""
    Pxy, Pxz, Pyz = N.NP(x + y), N.NP(x + z), N.NP(y + z)
    tX = (Pxy * Pxz) // 2; tY = (Pxy * Pyz) // 2; tZ = (Pxz * Pyz) // 2
    uX = min(tX, Pxy * M(z), Pxz * M(y))
    uY = min(tY, Pxy * M(z), Pyz * M(x))
    uZ = min(tZ, Pxz * M(y), Pyz * M(x))
    d = min(Pxy * 2**z, Pxz * 2**y, Pyz * 2**x)
    return min(tX + tY + tZ, uX + uY + uZ + min(tX, tY, tZ, d), tX + uY + uZ, tY + uX + uZ, tZ + uX + uY)


def II_mixed(N, x, y, z):
    """x: the class of the parity other than that of y, z.  min((R6), (R6''))."""
    def one(y, z):
        return N.NU(x + y) * min(N.NU(x + z) // 2, M(z) + N.NP(y + z) // 2, 2**z)
    r6 = min(one(y, z), one(z, y))
    r6pp = min(N.NU(x + y) * M(z), N.NU(x + z) * M(y)) + N.NP(y + z) * 2**x
    return min(r6, r6pp)


def row_even(N, cl):
    """the number of the clause (Rows) of R's Statement 4 for a first split cl of an even m."""
    m = sum(cl)
    assert m % 2 == 0
    cl = sorted(cl, reverse=True)
    base = N.NP(m)
    if len(cl) == 1 or (len(cl) == 2 and cl[1] == 1):
        return base
    if len(cl) == 2:
        a, c = cl
        if a % 2 == 0:
            return base + (Z(a) + N.O(a)) * (Z(c) + N.O(c)) - Z(a) * Z(c)
        return base + N.PP(a, c)
    x, y, z = cl
    if z == 1:
        return base + 2 * (N.NU(x + 1) // 2) * (N.NU(y + 1) // 2)
    odd = [r for r in cl if r % 2 == 1]
    if not odd:
        r2 = (Z(x) + N.O(x)) * (Z(y) + N.O(y)) * (Z(z) + N.O(z)) - Z(x) * Z(y) * Z(z)
        return base + E_sum(x, y, z, 2) + S_bound(N, x, y, z) + r2
    assert len(odd) == 2
    ev = [r for r in cl if r % 2 == 0][0]
    y, z = odd
    return base + II_mixed(N, ev, y, z) + Z(ev) * N.PP(y, z) + N.O(ev) * N.O(y) * N.O(z)


def row_odd(N, cl):
    """(row's number, number of (O6) with Remark O7) of R's Statement 2 for a first split of an odd m."""
    m = sum(cl)
    assert m % 2 == 1
    cl = sorted(cl, reverse=True)
    base = N.NU(m)
    if len(cl) == 1 or (len(cl) == 2 and cl[1] == 1):
        return base, base
    if len(cl) == 2:
        a, c = cl
        num = base + N.b(a) * N.b(c)
        o6 = num
        e, o = (a, c) if a % 2 == 0 else (c, a)
        if e in (2, 4):
            o6 = min(o6, base + N.b(e) * N.os(o))
        return num, o6
    x, y, z = cl
    odd = [r for r in cl if r % 2 == 1]
    if len(odd) == 3:
        S = S_bound(N, x, y, z)
        III = N.b(x) * N.b(y) * N.b(z)
        num = base + E_sum(x, y, z, 1) + S + III
        o6 = base + E_sum(x, y, z, 3) + S + III
        if z == 1:
            r5 = 2 * (N.NU(x + 1) // 2) * (N.NU(y + 1) // 2)
            num = min(num, base + r5)
            o6 = base + min(S, r5 - 2 * comb(x, (x + 1) // 2) * comb(y, (y + 1) // 2))
        return num, o6
    assert len(odd) == 1
    xo = odd[0]
    ye, ze = [r for r in cl if r % 2 == 0]
    num = base + II_mixed(N, xo, ye, ze) + N.b(xo) * N.b(ye) * N.b(ze)
    if xo == 1:
        r5 = 2 * (N.NU(ye + 1) // 2) * (N.NU(ze + 1) // 2)
        num = min(num, base + r5)
    return num, num


# ---------------------------------------------------------------- the families of part 3.4
@lru_cache(maxsize=None)
def Rm(m, t):
    assert 0 <= t <= m - 1
    return Fr(M(m - t) * 2**t, M(m))


@lru_cache(maxsize=None)
def c_(r):
    return Fr(M(r), 2**r)


def beta(t): return Fr(TB[t], 2**t)
def zeta(t): return Fr(Z(t), 2**t)
def sig(t): return Fr(TOS[t], 2**t)
def pi_(t): return Fr(TNP[t], 2**t)
def n_(t): return Fr(TNU[t], 2**t)
def omega(t): return beta(t) - zeta(t)
def q_(t): return (WB * (beta(t) + sig(t)) + VB * (beta(t) - sig(t))) / 2


def Sbar(y, z, m, nu):
    tauY = nu * Rm(m, z) * Fr(TNP[y + z], 2**(z + 1))
    tauZ = nu * Rm(m, y) * Fr(TNP[y + z], 2**(y + 1))
    sX = nu * min(c_(z) * Rm(m, z), c_(y) * Rm(m, y))
    sY = min(tauY, nu * c_(z) * Rm(m, z), pi_(y + z) * Rm(m, y + z))
    sZ = min(tauZ, nu * c_(y) * Rm(m, y), pi_(y + z) * Rm(m, y + z))
    D = nu * min(Rm(m, z), Rm(m, y))
    return min(sX + sY + sZ + min(tauY, tauZ, D), tauY + sX + sZ, tauZ + sX + sY)


def Abar(y, z, m):
    kz = min(Fr(1), Fr(2 * M(z) + TNP[y + z], 2**(z + 1)))
    ky = min(Fr(1), Fr(2 * M(y) + TNP[y + z], 2**(y + 1)))
    return min(ubar(m - z) * kz * Rm(m, z), ubar(m - y) * ky * Rm(m, y))


def Bbar(x, z, m, nu):
    return min(n_(x + z) * Rm(m, x + z) + nu * Rm(m, x),
               ubar(m - z) * Rm(m, z) * min(Fr(1), Fr(TNU[x + z], 2**(z + 1))))


def fam_even():
    out = []
    for c in range(2, 201, 2): out.append(('F2', (c,)))
    for c in range(3, 200, 2): out.append(('F3', (c,)))
    for y in range(2, 199, 2):
        for z in range(2, y + 1, 2):
            if y + z <= 200: out.append(('F4', (y, z)))
    for y in range(3, 198, 2):
        for z in range(3, y + 1, 2):
            if y + z <= 200: out.append(('F6a', (y, z)))
    for x in range(2, 197, 2):
        for z in range(3, 198, 2):
            if x + z <= 199: out.append(('F6b', (x, z)))
    return out


def fam_odd():
    out = []
    for c in range(2, 201, 2): out.append(('G2e', (c,)))
    for c in range(3, 200, 2): out.append(('G2o', (c,)))
    for y in range(3, 198, 2):
        for z in range(3, y + 1, 2):
            if y + z <= 200: out.append(('G3', (y, z)))
    for y in range(2, 199, 2):
        for z in range(2, y + 1, 2):
            if y + z <= 200: out.append(('G4a', (y, z)))
    for x in range(3, 198, 2):
        for z in range(2, 197, 2):
            if x + z <= 199: out.append(('G4b', (x, z)))
    return out


def F_even(kind, fam, m, nu=NU_):
    assert m % 2 == 0
    if kind == 'F2':
        c, = fam
        return nu + (Fr(5, 4) * beta(c) - zeta(c)) * Rm(m, c)
    if kind == 'F3':
        c, = fam
        return nu + q_(c) * Rm(m, c)
    if kind == 'F4':
        y, z = fam
        return nu + (zeta(y + z) - 2 * zeta(y) * zeta(z) + Fr(5, 4) * beta(y) * beta(z)) * Rm(m, y + z) + Sbar(y, z, m, nu)
    if kind == 'F6a':
        y, z = fam
        # PP of two table classes, as R defines it
        Oa, Oc, sa, sc = TB[y], TB[z], TOS[y], TOS[z]
        pp = (2 * Oa * Oc - (Oa - sa) * (Oc - sc)) // 2
        return nu + Abar(y, z, m) + (Fr(pp, 2**(y + z)) + Fr(1, 4) * beta(y) * beta(z)) * Rm(m, y + z)
    if kind == 'F6b':
        x, z = fam
        return nu + Bbar(x, z, m, nu) + (zeta(x) * q_(z) + WB * omega(x) * beta(z)) * Rm(m, x + z)
    raise ValueError(kind)


def F_odd(kind, fam, m, nu=NU_):
    """(F for the number, F for the number of (O6))."""
    assert m % 2 == 1
    u = ubar(m)
    if kind == 'G2e':
        c, = fam
        f = u + WB * beta(c) * Rm(m, c)
        g = u + VB * beta(c) * Rm(m, c) if c in (2, 4) else f
        return f, g
    if kind == 'G2o':
        c, = fam
        f = u + Fr(5, 4) * beta(c) * Rm(m, c)
        return f, f
    if kind == 'G3':
        y, z = fam
        S = Sbar(y, z, m, nu)
        f = u + (zeta(y + z) + WB * beta(y) * beta(z)) * Rm(m, y + z) + S
        g = u + (zeta(y + z) - 2 * c_(y) * c_(z) + WB * beta(y) * beta(z)) * Rm(m, y + z) + S
        return f, g
    if kind == 'G4a':
        y, z = fam
        f = u + Abar(y, z, m) + WB * beta(y) * beta(z) * Rm(m, y + z)
        return f, f
    if kind == 'G4b':
        x, z = fam
        f = u + Bbar(x, z, m, nu) + Fr(5, 4) * beta(x) * beta(z) * Rm(m, x + z)
        return f, f
    raise ValueError(kind)


def fam_row(fam, m):
    return tuple(sorted((m - sum(fam),) + tuple(fam), reverse=True))


def dec(fr, places=6):
    """a fraction as a decimal rounded UP at `places` (for printing only)."""
    q = 10**places
    n = -((-fr.numerator * q) // fr.denominator)
    return '%d.%0*d' % (n // q, places, n % q)
