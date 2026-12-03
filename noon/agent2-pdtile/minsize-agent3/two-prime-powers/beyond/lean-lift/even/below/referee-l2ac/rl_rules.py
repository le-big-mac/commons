# Referee's own row functions, written from R's final text (Statements 4, 2, 1, Remark O7, clause (Halves)),
# before opening the author's programs or outputs.  Exact integers only.
from math import comb

MAXN = 1300
Mv = [comb(r, r // 2) for r in range(MAXN + 1)]
_rows = {}


def crow(x):
    r = _rows.get(x)
    if r is None:
        r = [comb(x, k) for k in range(x + 1)]
        _rows[x] = r
    return r


def M(r):
    return Mv[r] if r <= MAXN else comb(r, r // 2)


def Z(r):
    if r % 2:
        return 0
    return Mv[r] if r <= MAXN else comb(r, r // 2)


class Numbers:
    """NP for even sizes, NUo for odd sizes, b for all sizes, os for odd sizes."""

    def __init__(self):
        self.NP = {}
        self.NUo = {}
        self.b = {}
        self.os = {}

    def P(self, r):          # NP of an even size
        assert r % 2 == 0 and r >= 2
        return self.NP[r]

    def NU(self, r):
        if r % 2:
            return self.NUo[r]
        return Z(r) + self.NP[r]

    def B(self, r):
        return self.b[r]

    def O(self, r):
        if r % 2:
            return self.b[r]
        return self.b[r] - Z(r)

    def OS(self, r):
        assert r % 2 == 1 and r >= 3
        o = self.os[r]
        O = self.b[r]
        return o if o <= O else O    # clause (os): if a given os is larger, O takes its place


def PP(N, a, c):
    Oa, Oc = N.O(a), N.O(c)
    sa, sc = N.OS(a), N.OS(c)
    return (2 * Oa * Oc - (Oa - sa) * (Oc - sc)) // 2      # the whole expression rounded down


def E_sum(x, y, z, smin):
    """sum over s of the parity of the classes, |s| >= smin (s != 0 for even), of the product of the three binomials."""
    cx, cy, cz = crow(x), crow(y), crow(z)
    par = x % 2
    lo = min(x, y, z)
    tot = 0
    s = smin if (smin % 2) == par else smin + 1
    if s == 0:
        s = 2
    while s <= lo:
        tot += cx[(x + s) // 2] * cy[(y + s) // 2] * cz[(z + s) // 2]
        s += 2
    return 2 * tot      # s and -s give the same product


def S_bound(N, x, y, z):
    """bound for S' with three classes of one parity: (R4), (R4'), rule D ((D3) of Statement 1)."""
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


def R6_both(N, x, y, z):
    """bound for II with X of one parity, Y and Z of the other: the smaller of (R6) and (R6'')."""
    NUxy, NUxz, NPyz = N.NU(x + y), N.NU(x + z), N.P(y + z)
    My, Mz = M(y), M(z)
    h = NPyz // 2
    r6a = NUxy * min(NUxz // 2, Mz + h, 1 << z)
    r6b = NUxz * min(NUxy // 2, My + h, 1 << y)
    r6 = min(r6a, r6b)
    r6pp = min(NUxy * Mz, NUxz * My) + (NPyz << x)
    return min(r6, r6pp)


def R5(N, a, c):
    return 2 * (N.NU(a + 1) // 2) * (N.NU(c + 1) // 2)


def splits(m):
    """every first split of m: one, two or three classes, in falling order."""
    yield (m,)
    for c in range(1, m // 2 + 1):
        yield (m - c, c)
    for z in range(1, m // 3 + 1):
        for y in range(z, (m - z) // 2 + 1):
            yield (m - y - z, y, z)


# ---- the cover, written apart from the row functions ----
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


# ---- rows ----
def row_even(N, m, sp):
    """(kind, number): the bound of (Rows) for the bad signings outside F_0."""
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
    # one even class X, two odd classes Y, Z (each at least three)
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
    """(kind, number, number of (O6))."""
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
            assert e == 2 * crow(a)[(a + 1) // 2] * crow(c)[(c + 1) // 2]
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


# ---- the numbers ----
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


def base_numbers():
    """the numbers below 18, and NP (even) and NU (odd) of 18..200 from the third column of T200's file."""
    N = Numbers()
    for r in range(1, 18):
        N.b[r] = T24_B[r]
    for r, v in T24_NP.items():
        N.NP[r] = v
    for r, v in T24_NU.items():
        N.NUo[r] = v
    for r, v in LOW_OS.items():
        N.os[r] = v
    head, tab = read_tsv()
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
    return N, head, tab


def table_numbers():
    """base numbers plus b and os of 18..200 from the file (columns 4 and 8)."""
    N, head, tab = base_numbers()
    for r, c in tab.items():
        N.b[r] = int(c[3])
        if r % 2:
            N.os[r] = int(c[7])
    return N, head, tab


NU_NUM, NU_DEN = 16281, 10 ** 6


def add_hypothesis(N, top, nu_num=NU_NUM, nu_den=NU_DEN, u_const_num=190110, u_const_den=10 ** 6, u_c=(85, 100),
                   Ubar=(1, 4), Wbar=(3, 4), Vbar=(11, 20)):
    """the hypothesis numbers of the text's part 1 for 201 <= r <= top."""
    for r in range(201, top + 1):
        if r % 2 == 0:
            z = Z(r)
            N.NP[r] = (nu_num * z) // nu_den
            N.b[r] = z + (Ubar[0] * z) // Ubar[1]
        else:
            m_ = M(r)
            # u(r) = u_const + c/r
            num = u_const_num * u_c[1] * r + u_c[0] * u_const_den
            den = u_const_den * u_c[1] * r
            N.NUo[r] = (num * m_) // den
            N.b[r] = (Wbar[0] * m_) // Wbar[1]
            N.os[r] = (Vbar[0] * m_) // Vbar[1]
    return N
