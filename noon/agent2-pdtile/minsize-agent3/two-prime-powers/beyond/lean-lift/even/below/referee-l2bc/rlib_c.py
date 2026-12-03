# Referee's own rule functions, written from R's Statement 4 (Rows, Cover, os, Halves), Statement 2 (O1 to O6),
# Remark O7 and Statement 1 (D3).  Integers only.
from math import comb

class Tab:
    def __init__(self, nmax):
        self.nmax = nmax
        n = nmax + 2
        self.binom = [[comb(r, k) for k in range(r + 1)] for r in range(n)]
        self.M = [comb(r, r // 2) for r in range(n)]
        self.Z = [comb(r, r // 2) if r % 2 == 0 else 0 for r in range(n)]
        self.b = [None] * n      # bound for all bad signings
        self.O = [None] * n      # bad signings outside F_0
        self.os = [None] * n     # odd sizes: bad signings with a sum other than +-3
        self.NP = [None] * n     # even sizes
        self.NU = [None] * n     # every size (even: Z + NP)
        self.P = [None] * n      # NP for even, NU for odd

    def set_even(self, r, NP, b=None, O=None):
        assert r % 2 == 0
        self.NP[r] = NP; self.NU[r] = self.Z[r] + NP; self.P[r] = NP
        if b is not None:
            self.b[r] = b; self.O[r] = b - self.Z[r]
        elif O is not None:
            self.O[r] = O; self.b[r] = self.Z[r] + O

    def set_odd(self, r, NU, b=None, os=None):
        assert r % 2 == 1
        self.NU[r] = NU; self.P[r] = NU
        if b is not None:
            self.b[r] = b; self.O[r] = b
        if os is not None:
            self.os[r] = os

    # ---- pieces -------------------------------------------------------
    def PP(self, a, c):
        Oa, Oc = self.O[a], self.O[c]
        oa, oc = min(self.os[a], Oa), min(self.os[c], Oc)   # clause (os)
        prod = (Oa - oa) * (Oc - oc)
        return Oa * Oc - (prod + 1) // 2                    # whole expression rounded down

    def Sprime(self, x, y, z):
        # three classes of one parity; pair sizes are even, P = NP there
        P, M = self.P, self.M
        pxy, pxz, pyz = P[x + y], P[x + z], P[y + z]
        tX = pxy * pxz // 2; tY = pxy * pyz // 2; tZ = pxz * pyz // 2
        a = pxy * M[z]; bb = pxz * M[y]; c = pyz * M[x]
        uX = min(tX, a, bb); uY = min(tY, a, c); uZ = min(tZ, bb, c)
        delta = min(pxy << z, pxz << y, pyz << x)
        su = uX + uY + uZ
        return min(tX + tY + tZ, su + min(tX, tY, tZ, delta), tX + uY + uZ, tY + uX + uZ, tZ + uX + uY)

    def E_even(self, x, y, z):
        bx, by, bz = self.binom[x], self.binom[y], self.binom[z]
        hx, hy, hz = x // 2, y // 2, z // 2
        tot = 0
        for k in range(1, min(hx, hy, hz) + 1):
            tot += bx[hx + k] * by[hy + k] * bz[hz + k]
        return 2 * tot

    def E_odd(self, x, y, z):
        # returns (sum over all odd s, sum over odd s with |s| >= 3)
        bx, by, bz = self.binom[x], self.binom[y], self.binom[z]
        hx, hy, hz = (x + 1) // 2, (y + 1) // 2, (z + 1) // 2
        first = bx[hx] * by[hy] * bz[hz]
        tot = 0
        for k in range(1, min(x - hx, y - hy, z - hz) + 1):
            tot += bx[hx + k] * by[hy + k] * bz[hz + k]
        return 2 * (first + tot), 2 * tot

    def R6(self, x, y, z):
        # X of one parity, Y and Z of the other
        NU, NP, M = self.NU, self.NP, self.M
        h = NP[y + z] // 2
        a = NU[x + y] * min(NU[x + z] // 2, M[z] + h, 1 << z)
        c = NU[x + z] * min(NU[x + y] // 2, M[y] + h, 1 << y)
        return min(a, c)

    def R6pp(self, x, y, z):
        NU, NP, M = self.NU, self.NP, self.M
        return min(NU[x + y] * M[z], NU[x + z] * M[y]) + (NP[y + z] << x)

    def R5(self, a, c):
        return 2 * (self.NU[a + 1] // 2) * (self.NU[c + 1] // 2)

    # ---- rows ---------------------------------------------------------
    # each returns (kind, number without NP(m)) for even m,
    # (kind, number without NU(m), os number without NU(m)) for odd m
    def even_row(self, m, sp):
        b, O, Z = self.b, self.O, self.Z
        if len(sp) == 1:
            return 'R1', 0
        if len(sp) == 2:
            a, c = sp
            if c == 1:
                return 'R1', 0
            if a % 2 == 0:
                return '2e', b[a] * b[c] - Z[a] * Z[c]
            return '2o', self.PP(a, c)
        x, y, z = sp
        if z == 1:
            return 'ac1', self.R5(x, y)
        if x % 2 == 0 and y % 2 == 0 and z % 2 == 0:
            return '3e', self.E_even(x, y, z) + self.Sprime(x, y, z) + b[x] * b[y] * b[z] - Z[x] * Z[y] * Z[z]
        # one even, two odd (each at least three)
        if x % 2 == 0:
            X, Y, Zc = x, y, z
        elif y % 2 == 0:
            X, Y, Zc = y, x, z
        else:
            X, Y, Zc = z, x, y
        assert X % 2 == 0 and Y % 2 == 1 and Zc % 2 == 1 and Y >= 3 and Zc >= 3
        return 'e2o', min(self.R6(X, Y, Zc), self.R6pp(X, Y, Zc)) + Z[X] * self.PP(Y, Zc) + O[X] * O[Y] * O[Zc]

    def odd_row(self, m, sp):
        b = self.b
        if len(sp) == 1:
            return 'O1', 0, 0
        if len(sp) == 2:
            a, c = sp
            if c == 1:
                return 'O1', 0, 0
            row = b[a] * b[c]
            ev, od = (a, c) if a % 2 == 0 else (c, a)
            if ev in (2, 4):
                return 'O2', row, b[ev] * self.os[od]      # Remark O7
            return 'O2', row, row
        x, y, z = sp
        odd = [t for t in sp if t % 2 == 1]
        if len(odd) == 3:
            Eall, E3 = self.E_odd(x, y, z)
            S = self.Sprime(x, y, z)
            if z == 1:
                r5 = self.R5(x, y)
                row = min(r5, Eall + S)        # b(1) = 0: no III
                osn = min(S, r5 - 2 * self.binom[x][(x + 1) // 2] * self.binom[y][(y + 1) // 2])
                return 'O5', row, osn
            bbb = b[x] * b[y] * b[z]
            return 'O3', Eall + S + bbb, E3 + S + bbb
        # one odd class X, two even classes
        assert len(odd) == 1
        X = odd[0]
        ev = [t for t in sp if t % 2 == 0]
        Y, Zc = ev
        o4 = min(self.R6(X, Y, Zc), self.R6pp(X, Y, Zc)) + b[X] * b[Y] * b[Zc]
        if X == 1:
            row = min(self.R5(Y, Zc), o4)
            return 'O5', row, row
        return 'O4', o4, o4

def splits(m):
    yield (m,)
    for c in range(1, m // 2 + 1):
        yield (m - c, c)
    for z in range(1, m // 3 + 1):
        for y in range(z, (m - z) // 2 + 1):
            yield (m - y - z, y, z)

# the numbers below 18, as T200's "Given" (4) takes them of T24's "Given"
B_GIVEN = [0, 2, 2, 6, 8, 22, 28, 78, 96, 292, 344, 1078, 1260, 4046, 4654, 15218, 17394]          # r = 1..17
NP_GIVEN = [0, 0, 0, 0, 2, 8, 34, 136, 544, 2178, 8206, 30928]                                      # r = 2,4,..,24
NU_GIVEN = [0, 0, 2, 8, 26, 92, 330, 1202, 4448, 16668, 62838, 240278]                              # r = 1,3,..,23
OS_GIVEN = {3: 0, 5: 2, 7: 8, 9: 30, 11: 124, 13: 626, 15: 3538, 17: 13072}

def read_t200(path):
    rows = {}
    with open(path) as f:
        head = f.readline()
        cols = f.readline()
        for line in f:
            p = line.rstrip('\n').split('\t')
            r = int(p[0])
            rows[r] = dict(parity=p[1], N=int(p[2]), b=int(p[3]), lrow=p[4], rule=p[5], lnum=int(p[6]),
                           os=int(p[7]) if p[7] else None, osrow=p[8], osrule=p[9])
    return head, rows

def load_below18(T):
    for r in range(1, 18):
        if r % 2 == 0:
            T.set_even(r, NP_GIVEN[r // 2 - 1], b=B_GIVEN[r - 1])
        else:
            T.set_odd(r, NU_GIVEN[(r - 1) // 2], b=B_GIVEN[r - 1], os=OS_GIVEN.get(r))
