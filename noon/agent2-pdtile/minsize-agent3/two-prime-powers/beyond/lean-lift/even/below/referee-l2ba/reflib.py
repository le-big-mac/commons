# reflib.py -- referee's own reading: the table up to 200, the numbers of 3.0 above 200,
# R's rules (Statements 4 and 2 with Remark O7) as integer formulas written from R's words,
# and the family functions of the text's part 3.2 written from the text's table.
import ast
from math import comb
from fractions import Fraction as Fr

T200 = '/home/agent3/lean/lift-check/even/below/t200/'
NU_BAR = Fr(16281, 10**6)
UB, WB, VB = Fr(1, 4), Fr(3, 4), Fr(11, 20)


def ubar(r):
    assert r % 2 == 1 and r >= 201
    return Fr(190110, 10**6) + Fr(85, 100) / r


class Num:
    def __init__(self, maxsize, which='circ', nu=NU_BAR, U=UB, W=WB, V=VB):
        self.nu, self.U, self.W, self.V = nu, U, W, V
        n = maxsize + 2
        self.M = [comb(r, r // 2) for r in range(n + 1)]
        self.Z = [self.M[r] if r % 2 == 0 else 0 for r in range(n + 1)]
        b = {}; NP = {}; NU = {}; os_ = {}
        lines = open(T200 + 'inputs200.out').read().split('\n')
        got = {}
        for ln in lines:
            for key in ('T24 Given b ', 'NP ', 'NU ', 'os '):
                if ln.startswith(key + '{'):
                    assert key not in got
                    got[key] = ast.literal_eval(ln[len(key):])
        assert len(got) == 4
        for r in range(1, 18):
            b[r] = got['T24 Given b '][r]
            if r % 2 == 0:
                NP[r] = got['NP '][r]
            else:
                NU[r] = got['NU '][r]
        for r in range(3, 14, 2):
            os_[r] = got['os '][r]
        os_[15], os_[17] = 3538, 13072          # typed from T200's theorem, (I*) (b), last sentence
        rows = [ln.split('\t') for ln in open(T200 + 'numbers-200-%s.tsv' % which).read().split('\n')[2:] if ln.strip()]
        assert [int(f[0]) for f in rows] == list(range(18, 201))
        for f in rows:
            r = int(f[0])
            if r % 2 == 0:
                assert f[1] == 'even'
                NP[r] = int(f[2]); b[r] = int(f[3])
            else:
                assert f[1] == 'odd'
                NU[r] = int(f[2]); b[r] = int(f[3]); os_[r] = int(f[7])
        O = {}
        for r in range(1, 201):
            if r % 2 == 0:
                NU[r] = self.Z[r] + NP[r]
                O[r] = b[r] - self.Z[r]
                assert O[r] >= 0
            else:
                O[r] = b[r]
                if r >= 3:
                    assert os_[r] <= O[r]
        self.tab_b = dict(b); self.tab_os = dict(os_)
        for r in range(201, n + 1):
            if r % 2 == 0:
                NP[r] = (nu * self.Z[r]).__floor__()
                NU[r] = self.Z[r] + NP[r]
                O[r] = (U * self.Z[r]).__floor__()
                b[r] = self.Z[r] + O[r]
            else:
                NU[r] = (ubar(r) * self.M[r]).__floor__()
                O[r] = (W * self.M[r]).__floor__()
                b[r] = O[r]
                os_[r] = (V * self.M[r]).__floor__()
        self.b, self.O, self.os, self.NP, self.NU = b, O, os_, NP, NU
        self._rows = {}

    def brow(self, r):
        c = self._rows.get(r)
        if c is None:
            c = [1]
            for k in range(r):
                c.append(c[-1] * (r - k) // (k + 1))
            self._rows[r] = c
        return c

    # ---- pieces of the rules
    def PP(self, a, c):
        O, os_ = self.O, self.os
        assert a % 2 == 1 and c % 2 == 1 and os_[a] <= O[a] and os_[c] <= O[c]
        num = 2 * O[a] * O[c] - (O[a] - os_[a]) * (O[c] - os_[c])
        return num // 2

    def Eq(self, sizes, smin):
        """the signings with three equal class sums s, |s| >= smin, s of the parity of the sizes"""
        x, y, z = sizes
        rx, ry, rz = self.brow(x), self.brow(y), self.brow(z)
        tot = 0
        for s in range(-min(sizes), min(sizes) + 1):
            if (s - x) % 2 or abs(s) < smin or s == 0:
                continue
            tot += rx[(x + s) // 2] * ry[(y + s) // 2] * rz[(z + s) // 2]
        return tot

    def Sp(self, x, y, z):
        """the bound for S' of (D3): (R4), (R4'), rule D; three classes of one parity"""
        NP, M = self.NP, self.M
        P = {('x', 'y'): NP[x + y], ('x', 'z'): NP[x + z], ('y', 'z'): NP[y + z]}
        size = {'x': x, 'y': y, 'z': z}

        def pair(a, c):
            return P[tuple(sorted((a, c)))]
        t = {}; u = {}
        for cl in 'xyz':
            o1, o2 = [k for k in 'xyz' if k != cl]
            t[cl] = (pair(cl, o1) * pair(cl, o2)) // 2
            u[cl] = min(t[cl], pair(cl, o1) * M[size[o2]], pair(cl, o2) * M[size[o1]])
        delta = min(pair('x', 'y') * 2**z, pair('x', 'z') * 2**y, pair('y', 'z') * 2**x)
        cands = [t['x'] + t['y'] + t['z'], u['x'] + u['y'] + u['z'] + min(t['x'], t['y'], t['z'], delta)]
        for cl in 'xyz':
            o1, o2 = [k for k in 'xyz' if k != cl]
            cands.append(t[cl] + u[o1] + u[o2])
        return min(cands)

    def IImix(self, x, y, z):
        """(R6) and (R6''): x the class whose parity differs from that of y and z"""
        NU, NP, M = self.NU, self.NP, self.M
        assert (x - y) % 2 == 1 and (y - z) % 2 == 0
        r6 = min(NU[x + y] * min(NU[x + z] // 2, M[z] + NP[y + z] // 2, 2**z),
                 NU[x + z] * min(NU[x + y] // 2, M[y] + NP[y + z] // 2, 2**y))
        r6pp = min(NU[x + y] * M[z], NU[x + z] * M[y]) + NP[y + z] * 2**x
        return min(r6, r6pp)

    def R5(self, a, c):
        return 2 * (self.NU[a + 1] // 2) * (self.NU[c + 1] // 2)

    # ---- rows (without NP(m), NU(m))
    def even_row(self, sp):
        Z, O = self.Z, self.O
        sp = sorted(sp, reverse=True)
        assert sum(sp) % 2 == 0
        if len(sp) == 1:
            return 'R1', 0
        if len(sp) == 2:
            a, c = sp
            if c == 1:
                return 'R1', 0
            if a % 2 == 0:
                return 'R2', (Z[a] + O[a]) * (Z[c] + O[c]) - Z[a] * Z[c]
            assert c >= 3
            return 'R3', self.PP(a, c)
        if sp[2] == 1:
            return 'R5', self.R5(sp[0], sp[1])
        odd = [r for r in sp if r % 2 == 1]
        if not odd:
            x, y, z = sp
            r2 = (Z[x] + O[x]) * (Z[y] + O[y]) * (Z[z] + O[z]) - Z[x] * Z[y] * Z[z]
            return 'R4', self.Eq(sp, 2) + self.Sp(x, y, z) + r2
        assert len(odd) == 2 and min(odd) >= 3
        x = [r for r in sp if r % 2 == 0][0]
        y, z = odd
        return 'R6', self.IImix(x, y, z) + Z[x] * self.PP(y, z) + O[x] * O[y] * O[z]

    def odd_row(self, sp):
        b, os_ = self.b, self.os
        sp = sorted(sp, reverse=True)
        assert sum(sp) % 2 == 1
        if len(sp) == 1:
            return 'O1', 0, 0
        if len(sp) == 2:
            a, c = sp
            if c == 1:
                return 'O1', 0, 0
            n = b[a] * b[c]
            ev, od = (a, c) if a % 2 == 0 else (c, a)
            if ev in (2, 4):
                return 'O2', n, b[ev] * os_[od]
            return 'O2', n, n
        odd = [r for r in sp if r % 2 == 1]
        if sp[2] == 1:
            a, c = sp[0], sp[1]
            r5 = self.R5(a, c)
            if a % 2 == 1:
                e = self.Eq(sp, 1)
                assert e == 2 * comb(a, (a + 1) // 2) * comb(c, (c + 1) // 2)
                s = self.Sp(a, c, 1)
                return 'O5', min(r5, e + s), min(s, r5 - e), s
            n = min(r5, self.IImix(1, a, c))
            return 'O5', n, n
        if len(odd) == 3:
            x, y, z = sp
            s = self.Sp(x, y, z)
            bbb = b[x] * b[y] * b[z]
            return 'O3', self.Eq(sp, 1) + s + bbb, self.Eq(sp, 3) + s + bbb
        assert len(odd) == 1
        x = odd[0]
        y, z = [r for r in sp if r % 2 == 0]
        n = self.IImix(x, y, z) + b[x] * b[y] * b[z]
        return 'O4', n, n


def splits(m):
    yield (m,)
    for c in range(1, m // 2 + 1):
        yield (m - c, c)
    for z in range(1, m // 3 + 1):
        for y in range(z, (m - z) // 2 + 1):
            yield (m - y - z, y, z)


# ------------------------------------------------------------------ the family functions (text, 3.2)
class Fam:
    def __init__(self, T, m):
        assert m > 600
        self.T, self.m = T, m
        self.R = [Fr(T.M[m - s] * 2**s, T.M[m]) for s in range(201)]

    # small-letter constants of part 1
    def beta(self, s): return Fr(self.T.b[s], 2**s)
    def zeta(self, s): return Fr(self.T.Z[s], 2**s)
    def mu(self, s): return Fr(self.T.NU[s], 2**s)
    def pi(self, s): return Fr(self.T.NP[s], 2**s)
    def c(self, s): return Fr(self.T.M[s], 2**s)
    def osq(self, s): return Fr(self.T.os[s], 2**s)
    def u(self, s): return ubar(self.m - s)

    def Sbar(self, y, z):
        T, R, nu = self.T, self.R, T_nu(self)
        t = y + z
        NPt = T.NP[t]
        aX = nu * min(self.c(z) * R[z], self.c(y) * R[y])
        tauY = nu * R[z] * Fr(NPt, 2**(z + 1))
        tauZ = nu * R[y] * Fr(NPt, 2**(y + 1))
        aY = min(tauY, nu * self.c(z) * R[z], self.pi(t) * R[t])
        aZ = min(tauZ, nu * self.c(y) * R[y], self.pi(t) * R[t])
        d = nu * min(R[z], R[y])
        return min(aX + aY + aZ + min(tauY, tauZ, d), tauY + aX + aZ, tauZ + aX + aY)

    def A(self, y, z):
        T, R = self.T, self.R
        t = y + z
        k = lambda s: min(Fr(1), (T.M[s] + Fr(T.NP[t], 2)) / 2**s)
        return min(self.u(z) * k(z) * R[z], self.u(y) * k(y) * R[y])

    def J(self, x, z):
        T, R, nu = self.T, self.R, T_nu(self)
        t = x + z
        NUt = T.NU[t]
        return min(self.u(z) * min(Fr(1), Fr(NUt, 2**(z + 1))) * R[z],
                   self.mu(t) * R[t] + Fr(NUt, 2**(x + 1)) * nu * R[x],
                   min(self.u(z) * self.c(z) * R[z], self.mu(t) * R[t]) + nu * R[x])

    def F(self, kind, par):
        """(F for the row, F for os or None); with the row's own NP(m) or NU(m) inside"""
        T, R = self.T, self.R
        nu, U, W, V = T.nu, T.U, T.W, T.V
        be, ze, mu, pi = self.beta, self.zeta, self.mu, self.pi
        if kind == 'Eb':
            c, = par
            return nu + ((1 + U) * be(c) - ze(c)) * R[c], None
        if kind == 'Ec':
            c, = par
            return nu + ((W + V) * be(c) + (W - V) * self.osq(c)) / 2 * R[c], None
        if kind == 'Ed':
            y, z = par; t = y + z
            return nu + (ze(t) - 2 * ze(y) * ze(z) + (1 + U) * be(y) * be(z)) * R[t] + self.Sbar(y, z), None
        if kind == 'Ee':
            c, = par
            if c % 2 == 1:
                return nu + self.u(c) * mu(c + 1) * R[c], None
            return nu + (1 + nu) * mu(c + 1) * R[c], None
        if kind == 'Ef':
            y, z = par; t = y + z
            pp = Fr(T.PP(y, z), 2**t)
            return nu + self.A(y, z) + (pp + U * be(y) * be(z)) * R[t], None
        if kind == 'Eg':
            x, z = par; t = x + z
            return nu + self.J(x, z) + (ze(x) * ((W + V) * be(z) + (W - V) * self.osq(z)) / 2
                                        + (be(x) - ze(x)) * W * be(z)) * R[t], None
        u0 = ubar(self.m)
        if kind == 'Ob':
            c, = par
            if c % 2 == 0:
                n = u0 + W * be(c) * R[c]
                return n, (u0 + V * be(c) * R[c] if c in (2, 4) else n)
            n = u0 + (1 + U) * be(c) * R[c]
            return n, n
        if kind == 'Oc':
            y, z = par; t = y + z
            rest = self.Sbar(y, z) + W * be(y) * be(z) * R[t]
            return u0 + ze(t) * R[t] + rest, u0 + (ze(t) - 2 * self.c(y) * self.c(z)) * R[t] + rest
        if kind == 'Od1':
            y, z = par; t = y + z
            n = u0 + self.A(y, z) + W * be(y) * be(z) * R[t]
            return n, n
        if kind == 'Od2':
            x, z = par; t = x + z
            n = u0 + self.J(x, z) + (1 + U) * be(x) * be(z) * R[t]
            return n, n
        if kind == 'Oe':
            c, = par
            if c % 2 == 1:
                return u0 + (1 + nu) * mu(c + 1) * R[c], u0 + (pi(c + 1) + nu * mu(c + 1)) * R[c]
            n = u0 + self.u(c) * mu(c + 1) * R[c]
            return n, n
        raise ValueError(kind)


def T_nu(fam):
    return fam.T.nu


def families(parity):
    """(kind, parameters) as the text's two tables list them"""
    if parity == 0:
        for c in range(2, 201, 2):
            yield 'Eb', (c,)
        for c in range(3, 200, 2):
            yield 'Ec', (c,)
        for y in range(2, 199, 2):
            for z in range(2, y + 1, 2):
                if y + z <= 200:
                    yield 'Ed', (y, z)
        for c in range(1, 200):
            yield 'Ee', (c,)
        for y in range(3, 198, 2):
            for z in range(3, y + 1, 2):
                if y + z <= 200:
                    yield 'Ef', (y, z)
        for x in range(2, 198, 2):
            for z in range(3, 198, 2):
                if x + z <= 199:
                    yield 'Eg', (x, z)
    else:
        for c in range(2, 201):
            yield 'Ob', (c,)
        for y in range(3, 198, 2):
            for z in range(3, y + 1, 2):
                if y + z <= 200:
                    yield 'Oc', (y, z)
        for y in range(2, 199, 2):
            for z in range(2, y + 1, 2):
                if y + z <= 200:
                    yield 'Od1', (y, z)
        for x in range(3, 198, 2):
            for z in range(2, 198, 2):
                if x + z <= 199:
                    yield 'Od2', (x, z)
        for c in range(1, 200):
            yield 'Oe', (c,)


def fam_split(m, kind, par):
    if kind in ('Ee', 'Oe'):
        return tuple(sorted((m - 1 - par[0], par[0], 1), reverse=True))
    if len(par) == 1:
        return (m - par[0], par[0])
    return tuple(sorted((m - sum(par), par[0], par[1]), reverse=True))


def up6(fr):
    q = -((-fr.numerator * 10**6) // fr.denominator)
    return '%d.%06d' % (q // 10**6, q % 10**6)
