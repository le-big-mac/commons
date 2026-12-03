# Referee's own row functions (second form: any size; hypothesis numbers formed on demand), written from R's
# final text (Statements 4, 2, 1, Remark O7, clause (Halves)) and the text's part 1.  Exact integers only.
from math import comb

_M = {}
_band = {}


def M(r):
    v = _M.get(r)
    if v is None:
        v = comb(r, r // 2)
        _M[r] = v
    return v


def Z(r):
    return 0 if r % 2 else M(r)


def band(x, n):
    """L[j] = C(x, ceil(x/2) + j) for j = 0..n."""
    L = _band.get(x)
    if L is None:
        L = [comb(x, (x + 1) // 2)]
        _band[x] = L
    while len(L) <= n:
        k = (x + 1) // 2 + len(L) - 1
        L.append(L[-1] * (x - k) // (k + 1))
    return L


class Numbers:
    """table numbers in dicts for the sizes up to 200; hypothesis numbers of the text's part 1 above 200."""

    def __init__(self, nu=(16281, 10 ** 6), u0=(190110, 10 ** 6), uc=(85, 100), Ubar=(1, 4), Wbar=(3, 4),
                 Vbar=(11, 20), hyp_from=201):
        self.NP = {}
        self.NUo = {}
        self.b = {}
        self.os = {}
        self.nu, self.u0, self.uc, self.Ubar, self.Wbar, self.Vbar = nu, u0, uc, Ubar, Wbar, Vbar
        self.hyp_from = hyp_from
        self.c = {}

    def P(self, r):          # NP of an even size
        assert r % 2 == 0 and r >= 2
        if r >= self.hyp_from:
            k = ('P', r)
            v = self.c.get(k)
            if v is None:
                v = (self.nu[0] * Z(r)) // self.nu[1]
                self.c[k] = v
            return v
        return self.NP[r]

    def NU(self, r):
        if r % 2 == 0:
            return Z(r) + self.P(r)
        if r >= self.hyp_from:
            k = ('U', r)
            v = self.c.get(k)
            if v is None:
                num = self.u0[0] * self.uc[1] * r + self.uc[0] * self.u0[1]
                den = self.u0[1] * self.uc[1] * r
                v = (num * M(r)) // den
                self.c[k] = v
            return v
        return self.NUo[r]

    def B(self, r):
        if r >= self.hyp_from:
            k = ('B', r)
            v = self.c.get(k)
            if v is None:
                if r % 2 == 0:
                    z = Z(r)
                    v = z + (self.Ubar[0] * z) // self.Ubar[1]
                else:
                    v = (self.Wbar[0] * M(r)) // self.Wbar[1]
                self.c[k] = v
            return v
        return self.b[r]

    def O(self, r):
        if r % 2:
            return self.B(r)
        return self.B(r) - Z(r)

    def OS(self, r):
        assert r % 2 == 1 and r >= 3
        if r >= self.hyp_from:
            o = (self.Vbar[0] * M(r)) // self.Vbar[1]
        else:
            o = self.os[r]
        O = self.B(r)
        return o if o <= O else O    # clause (os): if a given os is larger, O takes its place


def PP(N, a, c):
    Oa, Oc = N.O(a), N.O(c)
    sa, sc = N.OS(a), N.OS(c)
    return (2 * Oa * Oc - (Oa - sa) * (Oc - sc)) // 2      # the whole expression rounded down


def E_sum(x, y, z, smin):
    """sum over the s of the parity of the classes with |s| >= smin (and s != 0) of the product of three binomials."""
    par = x % 2
    assert y % 2 == par and z % 2 == par
    lo = min(x, y, z)
    j0 = 0
    while par + 2 * j0 < smin or par + 2 * j0 == 0:
        j0 += 1
    jmax = (lo - par) // 2
    if jmax < j0:
        return 0
    bx, by, bz = band(x, jmax), band(y, jmax), band(z, jmax)
    tot = 0
    for j in range(j0, jmax + 1):
        tot += bx[j] * by[j] * bz[j]
    return 2 * tot      # s and -s give the same product


def S_bound(N, x, y, z):
    Pxy, Pxz, Pyz = N.P(x + y), N.P(x + z), N.P(y + z)
    tX = (Pxy * Pxz) // 2
    tY = (Pxy * Pyz) // 2
    tZ = (Pxz * Pyz) // 2
    Mx, My, Mz = M(x), M(y), M(z)
    uX = min(tX, Pxy * Mz, Pxz * My)
    uY = min(tY, Pxy * Mz, Pyz * Mx)
    uZ = min(tZ, Pxz * My, Pyz * Mx)
    delta = min(Pxy << z, Pxz << y, Pyz << x)
    return min(tX + tY + tZ,
               uX + uY + uZ + min(tX, tY, tZ, delta),
               tX + uY + uZ, tY + uX + uZ, tZ + uX + uY)


def R6_both(N, x, y, z, parts=False):
    NUxy, NUxz, NPyz = N.NU(x + y), N.NU(x + z), N.P(y + z)
    My, Mz = M(y), M(z)
    h = NPyz // 2
    r6a = NUxy * min(NUxz // 2, Mz + h, 1 << z)
    r6b = NUxz * min(NUxy // 2, My + h, 1 << y)
    r6 = min(r6a, r6b)
    r6pp = min(NUxy * Mz, NUxz * My) + (NPyz << x)
    if parts:
        return r6, r6pp
    return min(r6, r6pp)


def R5(N, a, c):
    return 2 * (N.NU(a + 1) // 2) * (N.NU(c + 1) // 2)


def splits(m):
    yield (m,)
    for c in range(1, m // 2 + 1):
        yield (m - c, c)
    for z in range(1, m // 3 + 1):
        for y in range(z, (m - z) // 2 + 1):
            yield (m - y - z, y, z)


def cover_even(sp):
    k = len(sp)
    t = []
    t.append(k == 1 or (k == 2 and min(sp) == 1))
    t.append(k == 2 and all(v % 2 == 0 for v in sp))
    t.append(k == 2 and all(v % 2 == 1 and v >= 3 for v in sp))
    t.append(k == 3 and all(v % 2 == 0 for v in sp))
    t.append(k == 3 and any(v == 1 for v in sp))
    t.append(k == 3 and sum(1 for v in sp if v % 2 == 0) == 1 and all(v >= 3 for v in sp if v % 2 == 1))
    return t


def cover_odd(sp):
    k = len(sp)
    t = []
    t.append(k == 1 or (k == 2 and min(sp) == 1))
    t.append(k == 2 and min(sp) >= 2)
    t.append(k == 3 and all(v % 2 == 1 and v >= 3 for v in sp))
    t.append(k == 3 and sum(1 for v in sp if v % 2 == 1) == 1 and all(v >= 3 for v in sp if v % 2 == 1))
    t.append(k == 3 and any(v == 1 for v in sp))
    return t


def row_even(N, m, sp):
    NPm = N.P(m)
    k = len(sp)
    if k == 1 or (k == 2 and sp[1] == 1):
        return 'one', NPm
    if k == 2:
        a, c = sp
        if a % 2 == 0:
            return 'ee', NPm + N.B(a) * N.B(c) - Z(a) * Z(c)
        return 'oo', NPm + PP(N, a, c)
    x, y, z = sp
    if z == 1:
        return 'ac1', NPm + R5(N, x, y)
    if x % 2 == 0 and y % 2 == 0 and z % 2 == 0:
        e = E_sum(x, y, z, 2)
        s = S_bound(N, x, y, z)
        r2 = N.B(x) * N.B(y) * N.B(z) - Z(x) * Z(y) * Z(z)
        return 'eee', NPm + e + s + r2
    if x % 2 == 0:
        X, Y, Zc = x, y, z
    elif y % 2 == 0:
        X, Y, Zc = y, x, z
    else:
        X, Y, Zc = z, x, y
    ii = R6_both(N, X, Y, Zc)
    iii = Z(X) * PP(N, Y, Zc) + N.O(X) * N.O(Y) * N.O(Zc)
    return 'eoo', NPm + ii + iii


def row_odd(N, m, sp):
    NUm = N.NU(m)
    k = len(sp)
    if k == 1 or (k == 2 and sp[1] == 1):
        return 'one', NUm, NUm
    if k == 2:
        a, c = sp
        num = NUm + N.B(a) * N.B(c)
        o6 = num
        ev, od = (a, c) if a % 2 == 0 else (c, a)
        if ev in (2, 4) and od >= 3:        # Remark O7
            o7 = NUm + N.B(ev) * N.OS(od)
            if o7 < o6:
                o6 = o7
        return 'two', num, o6
    x, y, z = sp
    if z == 1:
        a, c = x, y
        r5 = R5(N, a, c)
        if a % 2 == 1:      # a, c odd: (O3) holds beside (O5)
            e = E_sum(a, c, 1, 1)
            s = S_bound(N, a, c, 1)
            num = NUm + min(r5, e + s)
            o6 = NUm + min(s, r5 - e)
        else:               # a, c even: (O4) holds beside (O5), X the class of one element
            ii = R6_both(N, 1, a, c)
            num = NUm + min(r5, ii)
            o6 = num
        return 'ac1', num, o6
    if x % 2 == 1 and y % 2 == 1 and z % 2 == 1:
        e = E_sum(x, y, z, 1)
        e3 = E_sum(x, y, z, 3)
        s = S_bound(N, x, y, z)
        iii = N.B(x) * N.B(y) * N.B(z)
        return 'ooo', NUm + e + s + iii, NUm + e3 + s + iii
    if x % 2 == 1:
        X, Y, Zc = x, y, z
    elif y % 2 == 1:
        X, Y, Zc = y, x, z
    else:
        X, Y, Zc = z, x, y
    ii = R6_both(N, X, Y, Zc)
    iii = N.B(X) * N.B(Y) * N.B(Zc)
    num = NUm + ii + iii
    return 'oee', num, num


T24_B = [None, 0, 2, 2, 6, 8, 22, 28, 78, 96, 292, 344, 1078, 1260, 4046, 4654, 15218, 17394]
T24_NP = dict(zip(range(2, 26, 2), [0, 0, 0, 0, 2, 8, 34, 136, 544, 2178, 8206, 30928]))
T24_NU = dict(zip(range(1, 25, 2), [0, 0, 2, 8, 26, 92, 330, 1202, 4448, 16668, 62838, 240278]))
LOW_OS = {3: 0, 5: 2, 7: 8, 9: 30, 11: 124, 13: 626, 15: 3538, 17: 13072}

TSV = '/home/agent3/lean/lift-check/even/below/t200/numbers-200-circ.tsv'


def read_tsv(path=TSV):
    out = {}
    with open(path) as f:
        lines = f.read().split('\n')
    head = lines[0]
    for ln in lines[2:]:
        if not ln.strip():
            continue
        c = ln.split('\t')
        out[int(c[0])] = c
    return head, out


def table_numbers(path=TSV, **kw):
    """the numbers below 18; NP (even), NU (odd), b, os of 18..200 from T200's file (columns 3, 4, 8)."""
    N = Numbers(**kw)
    for r in range(1, 18):
        N.b[r] = T24_B[r]
    N.NP.update(T24_NP)
    N.NUo.update(T24_NU)
    N.os.update(LOW_OS)
    head, tab = read_tsv(path)
    for r, c in tab.items():
        v = int(c[2])
        if r % 2 == 0:
            if r <= 24:
                assert N.NP[r] == v
            N.NP[r] = v
        else:
            if r <= 23:
                assert N.NUo[r] == v
            N.NUo[r] = v
        N.b[r] = int(c[3])
        if r % 2:
            N.os[r] = int(c[7])
    return N, head, tab


def dec6(num, den, mode='near'):
    """decimal at six places by integers: nearest, up or down."""
    if mode == 'near':
        n = (2 * num * 10 ** 6 + den) // (2 * den)
    elif mode == 'up':
        n = -((-num * 10 ** 6) // den)
    else:
        n = (num * 10 ** 6) // den
    return '%d.%06d' % (n // 10 ** 6, n % 10 ** 6)
