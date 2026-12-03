# l2lib.py -- the table up to 200 (T200's file), the hypothesised numbers above 200,
# the Rules of R's Statements 4 and 2 as integer formulas, and the family functions
# (exact fractions) for the heavy rows of a size above 600.
import re, ast
from math import comb, isqrt
from fractions import Fraction as Fr

T200 = '/home/agent3/lean/lift-check/even/below/t200/'


class Tab:
    pass


def load(which='circ', nu=Fr(16281, 10**6), Ubar=Fr(1, 4), Wbar=Fr(3, 4), Vbar=Fr(11, 20),
         uA=Fr(190110, 10**6), uB=Fr(85, 100), maxsize=602, hyp=True):
    """numbers of the sizes 1..200 from T200's file `numbers-200-<which>.tsv` (and, below 18,
    from the lines of its `inputs200.out`); for 201..maxsize the integer parts of the
    hypothesised bounds."""
    T = Tab()
    T.nu, T.Ubar, T.Wbar, T.Vbar, T.uA, T.uB = nu, Ubar, Wbar, Vbar, uA, uB
    N = maxsize + 2
    T.N = N
    T.M = [comb(r, r // 2) for r in range(N + 1)]
    T.Z = [T.M[r] if r % 2 == 0 else 0 for r in range(N + 1)]
    b = [None] * (N + 1); O = [None] * (N + 1); os_ = [None] * (N + 1)
    NP = [None] * (N + 1); NU = [None] * (N + 1)
    txt = open(T200 + 'inputs200.out').read()

    def grab(pat):
        mm = re.findall(pat, txt, re.M)
        assert len(mm) == 1, (pat, len(mm))
        return ast.literal_eval(mm[0])
    b24 = grab(r'^T24 Given b (\{[^}]*\})$')
    np24 = grab(r'^NP (\{[^}]*\})$')
    nu24 = grab(r'^NU (\{[^}]*\})$')
    os24 = grab(r'^os (\{[^}]*\})$')
    # the lists as T200's theorem prints them ("Given" (4)) and R's exact odd values
    assert [np24[r] for r in range(2, 25, 2)] == [0, 0, 0, 0, 2, 8, 34, 136, 544, 2178, 8206, 30928]
    assert [nu24[r] for r in range(1, 24, 2)] == [0, 0, 2, 8, 26, 92, 330, 1202, 4448, 16668, 62838, 240278]
    assert [os24[r] for r in range(3, 14, 2)] == [0, 2, 8, 30, 124, 626]
    assert [b24[r] for r in range(5, 18, 2)] == [8, 28, 96, 344, 1260, 4654, 17394]
    lines = open(T200 + 'numbers-200-%s.tsv' % which).read().split('\n')
    m15 = re.findall(r'os\(15\) = (\d+)', lines[0]); m17 = re.findall(r'os\(17\) = (\d+)', lines[0])
    assert len(m15) == 1 and len(m17) == 1
    for r in range(1, 18):
        b[r] = b24[r]
        if r % 2 == 0:
            NP[r] = np24[r]
        else:
            NU[r] = nu24[r]
    os_[1] = 0
    for r in range(3, 14, 2):
        os_[r] = os24[r]
    os_[15] = int(m15[0]); os_[17] = int(m17[0])
    assert (os_[15], os_[17]) == (3538, 13072)
    T.file = {}
    seen = 0
    for ln in lines[2:]:
        if not ln.strip():
            continue
        f = ln.split('\t')
        r = int(f[0])
        seen += 1
        if f[1] == 'even':
            assert r % 2 == 0
            NP[r] = int(f[2]); b[r] = int(f[3])
            T.file[r] = (int(f[3]), f[4], int(f[6]))
        else:
            assert f[1] == 'odd' and r % 2 == 1
            NU[r] = int(f[2]); b[r] = int(f[3]); os_[r] = int(f[7])
            T.file[r] = (int(f[3]), f[4], int(f[7]), f[8])
    assert seen == 183 and sorted(T.file) == list(range(18, 201))
    for r in range(1, 201):
        if r % 2 == 0:
            NU[r] = T.Z[r] + NP[r]
            O[r] = b[r] - T.Z[r]
            assert O[r] >= 0
        else:
            O[r] = b[r]
            assert os_[r] <= b[r]
    if hyp:
        for r in range(201, N + 1):
            if r % 2 == 0:
                NP[r] = (nu.numerator * T.Z[r]) // nu.denominator
                NU[r] = T.Z[r] + NP[r]
                O[r] = (Ubar.numerator * T.Z[r]) // Ubar.denominator
                b[r] = T.Z[r] + O[r]
            else:
                u = uA + uB / r
                NU[r] = (u.numerator * T.M[r]) // u.denominator
                b[r] = (Wbar.numerator * T.M[r]) // Wbar.denominator
                O[r] = b[r]
                os_[r] = (Vbar.numerator * T.M[r]) // Vbar.denominator
    T.b, T.O, T.os, T.NP, T.NU = b, O, os_, NP, NU
    T.C = {}
    return T


def crow(T, r):
    c = T.C.get(r)
    if c is None:
        c = [comb(r, k) for k in range(r + 1)]
        T.C[r] = c
    return c


# ---------------------------------------------------------------- the Rules, integers
def PP(T, a, c):
    O, os_ = T.O, T.os
    return (2 * O[a] * O[c] - (O[a] - os_[a]) * (O[c] - os_[c])) // 2


def Sprime(T, x, y, z):
    """the bound for S' of (R4), (R4'), rule D ((D3)); three classes of one parity; NP of the pairs"""
    NP, M = T.NP, T.M
    Pxy, Pxz, Pyz = NP[x + y], NP[x + z], NP[y + z]
    Mx, My, Mz = M[x], M[y], M[z]
    tX = (Pxy * Pxz) // 2; tY = (Pxy * Pyz) // 2; tZ = (Pxz * Pyz) // 2
    uX = min(tX, Pxy * Mz, Pxz * My)
    uY = min(tY, Pxy * Mz, Pyz * Mx)
    uZ = min(tZ, Pxz * My, Pyz * Mx)
    d = min(Pxy << z, Pxz << y, Pyz << x)
    return min(tX + tY + tZ, uX + uY + uZ + min(tX, tY, tZ, d), tX + uY + uZ, tY + uX + uZ, tZ + uX + uY)


def Esum(T, x, y, z, smin):
    """sum over the s of the parity of the sizes with |s| >= smin (s != 0) of the product of three binomials"""
    lo = min(x, y, z)
    if getattr(T, 'iterE', False):
        if smin > lo:
            return 0
        kx, ky, kz = (x + smin) // 2, (y + smin) // 2, (z + smin) // 2
        ax, ay, az = comb(x, kx), comb(y, ky), comb(z, kz)
        tot = 0
        s = smin
        while True:
            tot += ax * ay * az
            s += 2
            if s > lo:
                break
            ax = ax * (x - kx) // (kx + 1); kx += 1
            ay = ay * (y - ky) // (ky + 1); ky += 1
            az = az * (z - kz) // (kz + 1); kz += 1
        return 2 * tot
    cx, cy, cz = crow(T, x), crow(T, y), crow(T, z)
    tot = 0
    s = smin
    while s <= lo:
        tot += cx[(x + s) // 2] * cy[(y + s) // 2] * cz[(z + s) // 2]
        s += 2
    return 2 * tot


def IImixed(T, X, Y, Z):
    """(R6) and (R6''): X the class whose parity differs from that of Y and Z; the smaller of the two"""
    NU, NP, M = T.NU, T.NP, T.M
    NUxy, NUxz, NPyz = NU[X + Y], NU[X + Z], NP[Y + Z]
    r6a = NUxy * min(NUxz // 2, M[Z] + NPyz // 2, 1 << Z)
    r6b = NUxz * min(NUxy // 2, M[Y] + NPyz // 2, 1 << Y)
    r6pp = min(NUxy * M[Z], NUxz * M[Y]) + (NPyz << X)
    return min(r6a, r6b, r6pp)


def R5(T, a, c):
    return 2 * (T.NU[a + 1] // 2) * (T.NU[c + 1] // 2)


def even_row(T, sp):
    """(kind, the row's number without NP(m)) of a first split of an even size; sp sorted downwards"""
    Z, b, O = T.Z, T.b, T.O
    if len(sp) == 1 or sp[-1] == 1 and len(sp) == 2:
        return 'R1', 0
    if len(sp) == 2:
        a, c = sp
        if a % 2 == 0:
            return '2e', b[a] * b[c] - Z[a] * Z[c]
        return '2o', PP(T, a, c)
    x, y, z = sp
    if z == 1:
        return 'ac1', R5(T, x, y)
    if x % 2 == 0 and y % 2 == 0:
        return '3e', Esum(T, x, y, z, 2) + Sprime(T, x, y, z) + b[x] * b[y] * b[z] - Z[x] * Z[y] * Z[z]
    if x % 2 == 0:
        X, Y, Zz = x, y, z
    elif y % 2 == 0:
        X, Y, Zz = y, x, z
    else:
        X, Y, Zz = z, x, y
    return 'e2o', IImixed(T, X, Y, Zz) + Z[X] * PP(T, Y, Zz) + O[X] * O[Y] * O[Zz]


def odd_row(T, sp):
    """(kind, the row's number without NU(m), the number of (O6) without NU(m)); sp sorted downwards"""
    b, os_ = T.b, T.os
    if len(sp) == 1 or sp[-1] == 1 and len(sp) == 2:
        return 'O1', 0, 0
    if len(sp) == 2:
        a, c = sp
        e, o = (a, c) if a % 2 == 0 else (c, a)
        n = b[a] * b[c]
        if e in (2, 4):
            return 'O2', n, b[e] * os_[o]
        return 'O2', n, n
    x, y, z = sp
    if z == 1:
        r5 = R5(T, x, y)
        if x % 2 == 1:
            cx, cy = crow(T, x), crow(T, y)
            e1 = 2 * cx[(x + 1) // 2] * cy[(y + 1) // 2]
            s = Sprime(T, x, y, 1)
            return 'O5', min(r5, e1 + s), min(s, r5 - e1)
        n = min(r5, IImixed(T, 1, x, y))
        return 'O5', n, n
    if x % 2 == 1 and y % 2 == 1:
        s = Sprime(T, x, y, z)
        bbb = b[x] * b[y] * b[z]
        return 'O3', Esum(T, x, y, z, 1) + s + bbb, Esum(T, x, y, z, 3) + s + bbb
    if x % 2 == 1:
        X, Y, Zz = x, y, z
    elif y % 2 == 1:
        X, Y, Zz = y, x, z
    else:
        X, Y, Zz = z, x, y
    n = IImixed(T, X, Y, Zz) + b[x] * b[y] * b[z]
    return 'O4', n, n


def splits(m):
    yield (m,)
    for c in range(1, m // 2 + 1):
        yield (m - c, c)
    for z in range(1, m // 3 + 1):
        for y in range(z, (m - z) // 2 + 1):
            yield (m - y - z, y, z)


def heavy(sp):
    """a row of a size above 600 is heavy if its classes but the largest have at most 200 elements together"""
    return sum(sp[1:]) <= 200


# ---------------------------------------------------------------- the family functions, fractions
class Fam:
    """the bounds of part 3.2 for the heavy rows of the size m (m > 400), in units of M(m);
    every one is a sum of products of constants, of numbers R(m, s) and of ubar(m - s)"""

    def __init__(self, T, m, approx_bits=0):
        self.T = T; self.m = m
        Mm = comb(m, m // 2)
        self.Rt = []
        for s in range(0, 201):
            r = Fr(comb(m - s, (m - s) // 2) << s, Mm)
            if approx_bits:      # rounded UP to a dyadic number (for the tests far out only)
                q = -((-r.numerator << approx_bits) // r.denominator)
                r = Fr(q, 1 << approx_bits)
            self.Rt.append(r)
        self.cm = Fr(Mm, 1 << m) if not approx_bits else None
        self.nu, self.U, self.W, self.V = T.nu, T.Ubar, T.Wbar, T.Vbar

    def ub(self, r):
        assert r % 2 == 1 and r > 200
        return self.T.uA + self.T.uB / r

    def cc(self, r):
        return Fr(self.T.M[r], 1 << r)

    def Sbar(self, y, z):
        T, Rt, nu = self.T, self.Rt, self.nu
        t = y + z
        NPt = T.NP[t]
        cy, cz = self.cc(y), self.cc(z)
        uX = min(nu * cz * Rt[z], nu * cy * Rt[y])
        tY = nu * Rt[z] * Fr(NPt, 1 << (z + 1))
        tZ = nu * Rt[y] * Fr(NPt, 1 << (y + 1))
        pm = Fr(NPt, 1 << t) * Rt[t]
        uY = min(tY, nu * cz * Rt[z], pm)
        uZ = min(tZ, nu * cy * Rt[y], pm)
        d = min(nu * Rt[z], nu * Rt[y])
        return min(uX + uY + uZ + min(tY, tZ, d), tY + uX + uZ, tZ + uX + uY)

    # ---- even m, unit Z(m)
    def Eb(self, c):
        T = self.T
        return self.nu + self.Rt[c] * ((1 + self.U) * T.b[c] - T.Z[c]) / (1 << c)

    def Ec(self, c):
        T = self.T
        return self.nu + self.Rt[c] * ((self.W + self.V) * T.b[c] + (self.W - self.V) * T.os[c]) / (2 << c)

    def Ed(self, y, z):
        T = self.T; t = y + z
        return (self.nu + self.Rt[t] * (T.Z[t] - 2 * T.Z[y] * T.Z[z] + (1 + self.U) * T.b[y] * T.b[z]) / (1 << t)
                + self.Sbar(y, z))

    def Ee(self, c):
        T = self.T; m = self.m
        if c % 2 == 1:
            return self.nu + self.ub(m - c) * self.Rt[c] * Fr(T.NU[c + 1], 2 << c)
        return self.nu + (1 + self.nu) * self.Rt[c] * Fr(T.NU[c + 1], 2 << c)

    def capA(self, y, z):
        T = self.T; m = self.m; t = y + z
        kz = min(1, (T.M[z] + Fr(T.NP[t], 2)) / (1 << z))
        ky = min(1, (T.M[y] + Fr(T.NP[t], 2)) / (1 << y))
        return min(self.ub(m - z) * self.Rt[z] * kz, self.ub(m - y) * self.Rt[y] * ky)

    def Ef(self, y, z, withB=False):
        T = self.T; m = self.m; t = y + z
        A = self.capA(y, z)
        if withB:
            B = min(self.ub(m - z) * self.cc(z) * self.Rt[z], self.ub(m - y) * self.cc(y) * self.Rt[y]) \
                + Fr(T.NP[t], 1 << t) / Fr(comb(m, m // 2), 1 << m)
            A = min(A, B)
        return self.nu + A + self.Rt[t] * (PP(T, y, z) + self.U * T.b[y] * T.b[z]) / (1 << t)

    def IIbig(self, x, z):
        """II in a row whose largest class has the parity of z; x is the small class of the other parity"""
        T = self.T; m = self.m; t = x + z; Rt = self.Rt
        nut = Fr(T.NU[t], 1 << t)
        A1 = self.ub(m - z) * Rt[z] * min(1, Fr(T.NU[t], 2 << z))
        A2 = nut * Rt[t] + Fr(T.NU[t], 2 << x) * self.nu * Rt[x]
        B = min(self.ub(m - z) * self.cc(z) * Rt[z], nut * Rt[t]) + self.nu * Rt[x]
        return min(A1, A2, B)

    def Eg(self, x, z):
        T = self.T; t = x + z
        III = self.Rt[t] * (T.Z[x] * ((self.W + self.V) * T.b[z] + (self.W - self.V) * T.os[z]) / 2
                            + T.O[x] * self.W * T.b[z]) / (1 << t)
        return self.nu + self.IIbig(x, z) + III

    # ---- odd m, unit M(m): (the row, the os number)
    def Ob(self, c):
        T = self.T; u = self.ub(self.m)
        if c % 2 == 0:
            n = u + self.W * self.Rt[c] * Fr(T.b[c], 1 << c)
            if c in (2, 4):
                return n, u + self.V * self.Rt[c] * Fr(T.b[c], 1 << c)
            return n, n
        n = u + (1 + self.U) * self.Rt[c] * Fr(T.b[c], 1 << c)
        return n, n

    def Oc(self, y, z):
        T = self.T; t = y + z; u = self.ub(self.m)
        S = self.Sbar(y, z)
        III = self.W * self.Rt[t] * Fr(T.b[y] * T.b[z], 1 << t)
        return (u + self.Rt[t] * Fr(T.Z[t], 1 << t) + S + III,
                u + self.Rt[t] * Fr(T.Z[t] - 2 * T.M[y] * T.M[z], 1 << t) + S + III)

    def Od1(self, y, z):
        T = self.T; t = y + z
        n = self.ub(self.m) + self.capA(y, z) + self.W * self.Rt[t] * Fr(T.b[y] * T.b[z], 1 << t)
        return n, n

    def Od2(self, x, z):
        T = self.T; t = x + z
        n = self.ub(self.m) + self.IIbig(x, z) + (1 + self.U) * self.Rt[t] * Fr(T.b[x] * T.b[z], 1 << t)
        return n, n

    def Oe(self, c):
        T = self.T; m = self.m; u = self.ub(m)
        if c % 2 == 1:
            return (u + (1 + self.nu) * self.Rt[c] * Fr(T.NU[c + 1], 2 << c),
                    u + self.Rt[c] * (T.NP[c + 1] + self.nu * T.NU[c + 1]) / (2 << c))
        n = u + self.ub(m - c) * self.Rt[c] * Fr(T.NU[c + 1], 2 << c)
        return n, n


def families_even():
    for c in range(2, 201, 2):
        yield 'Eb', (c,)
    for c in range(3, 200, 2):
        yield 'Ec', (c,)
    for z in range(2, 101, 2):
        for y in range(z, 201 - z, 2):
            yield 'Ed', (y, z)
    for c in range(1, 200):
        yield 'Ee', (c,)
    for z in range(3, 101, 2):
        for y in range(z, 201 - z, 2):
            yield 'Ef', (y, z)
    for x in range(2, 197, 2):
        for z in range(3, 200 - x, 2):
            yield 'Eg', (x, z)


def families_odd():
    for c in range(2, 201):
        yield 'Ob', (c,)
    for z in range(3, 101, 2):
        for y in range(z, 201 - z, 2):
            yield 'Oc', (y, z)
    for z in range(2, 101, 2):
        for y in range(z, 201 - z, 2):
            yield 'Od1', (y, z)
    for x in range(3, 198, 2):
        for z in range(2, 200 - x, 2):
            yield 'Od2', (x, z)
    for c in range(1, 200):
        yield 'Oe', (c,)


def fam_split(m, kind, par):
    """the first split of size m that the family stands for, sorted downwards"""
    if len(par) == 1:
        c = par[0]
        if kind in ('Ee', 'Oe'):
            return tuple(sorted((m - 1 - c, c, 1), reverse=True))
        return (m - c, c)
    a, c = par
    return tuple(sorted((m - a - c, a, c), reverse=True))


def dec(fr, places=6):
    """a fraction rounded UP to `places` decimals, as a string"""
    q = -((-fr.numerator * 10**places) // fr.denominator)
    return '%d.%0*d' % (q // 10**places, places, q % 10**places)


def sqrt_up(fr, digits=15):
    """a rational number >= sqrt(fr)"""
    s = isqrt((fr.numerator * 10**(2 * digits)) // fr.denominator) + 1
    return Fr(s, 10**digits)
