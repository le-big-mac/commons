# tail_lib.py -- the rules of R (Statements 4, 2, 1) as row functions in exact integers, the numbers of T200's table
# (sizes up to 200) and the hypothesis numbers (sizes above 200).  Written from R's statements; nothing is typed that
# a text gives: the numbers below 18 are read from T200's file inputs200.out, the sizes 18..200 from its numbers file.
import ast, math, re, hashlib
from fractions import Fraction
from functools import lru_cache

BELOW = '/home/agent3/lean/lift-check/even/below'
SHA = {'circ': '6768bf6d79fdb8c1c68516be8b24f9890af8559b3599db53f44b1d89b31631b3',
       'star': 'aec8fde1a8c082778c691358c5937bcfaf8eaadec3a7a7b93b1ca7c3495d12c2'}


@lru_cache(maxsize=None)
def M(r):
    return math.comb(r, r // 2)


def Z(r):
    return M(r) if r % 2 == 0 else 0


_rows = {}


def binrow(r, k):
    """[C(r, ceil(r/2) + j) for j = 0..k] (k <= floor(r/2)), by recurrence from M(r)."""
    lst = _rows.get(r)
    if lst is None:
        lst = [math.comb(r, (r + 1) // 2)]
        _rows[r] = lst
    h = (r + 1) // 2
    while len(lst) <= k:
        j = len(lst) - 1
        lst.append(lst[-1] * (r - h - j) // (h + j + 1))
    return lst


class Numbers:
    """b(r), os(r) [odd r], NP(r) [even r], NU(r); table up to 200, hypothesis above (if hyp is given)."""

    def __init__(self, which='circ', hyp=None):
        self.which = which
        self.hyp = hyp          # dict with keys nu, U, W, V (Fractions) and u = (a, c): ubar(r) = a + c/r
        self.b, self.os, self.NP, self.NUo = {}, {}, {}, {}
        txt = open(BELOW + '/t200/inputs200.out', encoding='utf-8').read().split('\n')
        gb = ast.literal_eval(txt[0][len('T24 Given b '):])
        gnp = ast.literal_eval(txt[1][len('NP '):])
        gnu = ast.literal_eval(txt[2][len('NU '):])
        gos = ast.literal_eval(txt[3][len('os '):])
        assert txt[0].startswith('T24 Given b ') and txt[1].startswith('NP ') and txt[2].startswith('NU ') and txt[3].startswith('os ')
        for r in range(1, 18):
            self.b[r] = gb[r]
        for r in range(2, 17, 2):
            self.NP[r] = gnp[r]
        for r in range(1, 18, 2):
            self.NUo[r] = gnu[r]
        for r in range(3, 14, 2):
            self.os[r] = gos[r]
        raw = open(BELOW + '/t200/numbers-200-%s.tsv' % which, 'rb').read()
        assert hashlib.sha256(raw).hexdigest() == SHA[which]
        lines = raw.decode('utf-8').rstrip('\n').split('\n')
        m15 = re.findall(r'os\(15\) = (\d+) at .*? and os\(17\) = (\d+) ', lines[0])
        assert len(m15) == 1
        self.os[15], self.os[17] = int(m15[0][0]), int(m15[0][1])
        assert lines[1].startswith('size\tparity\t')
        seen = []
        for l in lines[2:]:
            f = l.split('\t')
            r = int(f[0])
            seen.append(r)
            if f[1] == 'even':
                assert r % 2 == 0
                self.NP[r] = int(f[2]); self.b[r] = int(f[3])
            else:
                assert f[1] == 'odd' and r % 2 == 1
                self.NUo[r] = int(f[2]); self.b[r] = int(f[3]); self.os[r] = int(f[7])
        assert seen == list(range(18, 201))
        self.tablemax = 200

    # ---- the hypothesis numbers for sizes above 200 (integers: the floor of constant times M) ----
    def _fill(self, r):
        h = self.hyp
        assert h is not None and r > self.tablemax, r
        if r % 2 == 0:
            z = M(r)
            self.NP[r] = h['nu'].numerator * z // h['nu'].denominator
            self.b[r] = z + h['U'].numerator * z // h['U'].denominator
        else:
            mm = M(r)
            a, c = h['u']
            ub = a + c / r
            self.NUo[r] = ub.numerator * mm // ub.denominator
            self.b[r] = h['W'].numerator * mm // h['W'].denominator
            self.os[r] = h['V'].numerator * mm // h['V'].denominator

    def gb(self, r):
        if r not in self.b:
            self._fill(r)
        return self.b[r]

    def gos(self, r):
        if r not in self.os:
            self._fill(r)
        return self.os[r]

    def gNP(self, r):
        assert r % 2 == 0
        if r not in self.NP:
            self._fill(r)
        return self.NP[r]

    def gNU(self, r):
        if r % 2 == 0:
            return M(r) + self.gNP(r)
        if r not in self.NUo:
            self._fill(r)
        return self.NUo[r]

    def gO(self, r):
        return self.gb(r) - Z(r)


def sprime(Pxy, Pxz, Pyz, x, y, z):
    """The bound for S' of (R4), (R4'), rule D ((D3) of R's Statement 1), halves rounded down."""
    tX = Pxy * Pxz // 2; tY = Pxy * Pyz // 2; tZ = Pxz * Pyz // 2
    Mx, My, Mz = M(x), M(y), M(z)
    uX = min(tX, Pxy * Mz, Pxz * My)
    uY = min(tY, Pxy * Mz, Pyz * Mx)
    uZ = min(tZ, Pxz * My, Pyz * Mx)
    delta = min(Pxy << z, Pxz << y, Pyz << x)
    return min(tX + tY + tZ, uX + uY + uZ + min(tX, tY, tZ, delta), tX + uY + uZ, tY + uX + uZ, tZ + uX + uY)


def two_mixed(NUxy, NUxz, NPyz, x, y, z):
    """II for one class X whose parity differs from Y, Z: the smaller of (R6) and (R6'')."""
    r6 = min(NUxy * min(NUxz // 2, M(z) + NPyz // 2, 1 << z), NUxz * min(NUxy // 2, M(y) + NPyz // 2, 1 << y))
    r6pp = min(NUxy * M(z), NUxz * M(y)) + (NPyz << x)
    return min(r6, r6pp)


def esum(x, y, z, j0):
    """2 * sum over j >= j0 of C(x, hx+j) C(y, hy+j) C(z, hz+j), h = ceil(size/2); z the smallest class."""
    k = z // 2
    rx, ry, rz = binrow(x, k), binrow(y, k), binrow(z, k)
    s = 0
    for j in range(j0, k + 1):
        s += rx[j] * ry[j] * rz[j]
    return 2 * s


def PP(N, a, c):
    Oa, Oc, sa, sc = N.gb(a), N.gb(c), N.gos(a), N.gos(c)
    assert sa <= Oa and sc <= Oc
    return (2 * Oa * Oc - (Oa - sa) * (Oc - sc)) // 2


# ---------------- single rows, even m (the number is for the bad signings outside F_0) ----------------
def even_row(N, sp):
    """sp: a first split of an even m, classes in falling order.  Returns (kind, number)."""
    m = sum(sp)
    assert m % 2 == 0
    npm = N.gNP(m)
    if len(sp) == 1 or (len(sp) == 2 and sp[1] == 1):
        return 'E1', npm
    if len(sp) == 2:
        a, c = sp
        if a % 2 == 0:
            return 'E2', npm + N.gb(a) * N.gb(c) - M(a) * M(c)
        return 'E3', npm + PP(N, a, c)
    x, y, z = sp
    if z == 1:
        return 'E5', npm + 2 * (N.gNU(x + 1) // 2) * (N.gNU(y + 1) // 2)
    if x % 2 == 0 and y % 2 == 0 and z % 2 == 0:
        e = esum(x, y, z, 1)
        s = sprime(N.gNP(x + y), N.gNP(x + z), N.gNP(y + z), x, y, z)
        iii = N.gb(x) * N.gb(y) * N.gb(z) - M(x) * M(y) * M(z)
        return 'E4', npm + e + s + iii
    # one even class and two odd classes of at least three
    ev = [t for t in sp if t % 2 == 0]
    od = [t for t in sp if t % 2 == 1]
    assert len(ev) == 1 and len(od) == 2 and od[1] >= 3
    X, (Y, Zc) = ev[0], od
    ii = two_mixed(N.gNU(X + Y), N.gNU(X + Zc), N.gNP(Y + Zc), X, Y, Zc)
    iii = M(X) * PP(N, Y, Zc) + N.gO(X) * N.gb(Y) * N.gb(Zc)
    return 'E6', npm + ii + iii


# ---------------- single rows, odd m: (kind, row's number, number of (O6)) ----------------
def odd_row(N, sp):
    m = sum(sp)
    assert m % 2 == 1
    num = N.gNU(m)
    if len(sp) == 1 or (len(sp) == 2 and sp[1] == 1):
        return 'O1', num, num
    if len(sp) == 2:
        a, c = sp
        v = num + N.gb(a) * N.gb(c)
        w = v
        for (p, q) in ((a, c), (c, a)):          # Remark O7: a class of two or four elements beside an odd class
            if q in (2, 4) and p % 2 == 1 and p >= 3:
                w = min(w, num + N.gb(q) * N.gos(p))
        return 'O2', v, w
    x, y, z = sp
    if z == 1:
        a, c = x, y
        r5 = 2 * (N.gNU(a + 1) // 2) * (N.gNU(c + 1) // 2)
        if a % 2 == 1:
            e = 2 * binrow(a, 0)[0] * binrow(c, 0)[0]
            s = sprime(N.gNP(a + c), N.gNP(a + 1), N.gNP(c + 1), a, c, 1)
            return 'O5', num + min(r5, e + s), num + min(s, r5 - e)
        ii = two_mixed(N.gNU(1 + a), N.gNU(1 + c), N.gNP(a + c), 1, a, c)
        v = num + min(r5, ii)
        return 'O5', v, v
    if x % 2 == 1 and y % 2 == 1 and z % 2 == 1:
        s = sprime(N.gNP(x + y), N.gNP(x + z), N.gNP(y + z), x, y, z)
        iii = N.gb(x) * N.gb(y) * N.gb(z)
        return 'O3', num + esum(x, y, z, 0) + s + iii, num + esum(x, y, z, 1) + s + iii
    od = [t for t in sp if t % 2 == 1]
    ev = [t for t in sp if t % 2 == 0]
    assert len(od) == 1 and len(ev) == 2 and od[0] >= 3
    X, (Y, Zc) = od[0], ev
    ii = two_mixed(N.gNU(X + Y), N.gNU(X + Zc), N.gNP(Y + Zc), X, Y, Zc)
    v = num + ii + N.gb(X) * N.gb(Y) * N.gb(Zc)
    return 'O4', v, v


def splits(m):
    """Every first split of m: (m), two classes a >= c >= 1, three classes x >= y >= z >= 1."""
    yield (m,)
    for c in range(1, m // 2 + 1):
        yield (m - c, c)
    for z in range(1, m // 3 + 1):
        for y in range(z, (m - z) // 2 + 1):
            yield (m - y - z, y, z)


def parity_ok(sp):
    """A first split of m has none or two classes of odd size (m even), one or three (m odd)."""
    nodd = sum(1 for t in sp if t % 2 == 1)
    return nodd in ((0, 2) if sum(sp) % 2 == 0 else (1, 3))


def heavy(sp):
    """Heavy: all classes but the largest have together at most 200 elements (one class: heavy)."""
    return sum(sp[1:]) <= 200


def size_rows(N, m):
    """All rows of size m: yields (split, kind, number, os-number or None)."""
    for sp in splits(m):
        if not parity_ok(sp):
            continue
        if m % 2 == 0:
            k, v = even_row(N, sp)
            yield sp, k, v, None
        else:
            k, v, w = odd_row(N, sp)
            yield sp, k, v, w


HYP = {'nu': Fraction(16281, 1000000), 'U': Fraction(1, 4), 'W': Fraction(3, 4), 'V': Fraction(11, 20),
       'u': (Fraction(190110, 1000000), Fraction(85, 100))}
# for part (D) only: another constant c in ubar(r) = 0.190110 + c/r, given as 100 c in the environment variable UBARC
import os as _os
if _os.environ.get('UBARC'):
    HYP['u'] = (HYP['u'][0], Fraction(int(_os.environ['UBARC']), 100))


def c_(r):
    return Fraction(M(r), 2 ** r)


def R(m, t):
    assert 0 <= t <= m - 1
    return Fraction(M(m - t) * 2 ** t, M(m))
