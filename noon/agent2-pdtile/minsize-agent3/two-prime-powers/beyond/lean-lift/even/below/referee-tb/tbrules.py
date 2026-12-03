# tbrules.py : referee tb's own writing of R's Statements 2 and 4 (with rule D, Remark O7) as a recursion.
# Written from R's text (result.final.md, part 2) only; exact integers.
import re
from math import comb
from fractions import Fraction

BASE = '/home/agent3/lean/lift-check/even/'
T24 = BASE + 'round24e/t24/result.final.md'
RTXT = BASE + 'below/r/result.final.md'
JTXT = BASE + 'below/j/result.final.md'


def rd(p):
    with open(p, encoding='utf-8') as f:
        return f.read()


def nums(s):
    return [int(x) for x in re.findall(r'\d+', s)]


def read_t24():
    s = rd(T24)
    i = s.index('**Given** (by name and place')
    par = s[i:s.index('\n', i)]
    def seg(a, z):
        j = par.index(a) + len(a)
        return par[j:par.index(z, j)]
    b = nums(seg('**b(r)** =', 'for r = 1, …, 23'))
    assert len(b) == 23, len(b)
    NP = nums(seg('**NP(r)** =', 'for r = 2, 4, …, 24'))
    assert len(NP) == 12
    NU = nums(seg('**NU(r)** =', 'for r = 1, 3, …, 23'))
    assert len(NU) == 12
    o = nums(seg('**os(r)** =', 'for r = 3, 5, …, 15'))
    assert len(o) == 7
    o17 = nums(seg('os(17) =', 'and os(19)'))
    o19 = nums(seg('and os(19) =', '(T22'))
    o21 = nums(seg('os(21) =', '(trivial'))
    assert len(o17) == len(o19) == len(o21) == 1
    bd = {r: b[r - 1] for r in range(1, 24)}
    NPd = {2 * k + 2: NP[k] for k in range(12)}
    NUd = {2 * k + 1: NU[k] for k in range(12)}
    osd = {2 * k + 3: o[k] for k in range(7)}
    osd[17], osd[19], osd[21] = o17[0], o19[0], o21[0]
    return bd, NPd, NUd, osd


def jnp(m):
    # J's (J3): 2*floor(0.0046355 * 2^(m-1)), in integers
    return 2 * ((46355 * 2 ** (m - 1)) // 10 ** 7)


def read_j():
    s = rd(JTXT)
    i = s.index('| **2·⌊0.0046355·2^(m−1)⌋** |')
    line = s[i:s.index('\n', i)]
    v = [int(x.replace('*', '')) for x in re.findall(r'\*\*(\d+)\*\*', line)]
    return v


def read_ru():
    s = rd(RTXT)
    i = s.index('U(m) for m = 5, 7, …, 39 (`psi3_r.py`, exact fractions):')
    j = s.index('(from', i)
    v = nums(s[s.index(':', i + 50):j])
    k = s.index('patterns)', j)
    c = nums(s[j:k])
    return v, c


# ---------- U(m) from R's Statement 3 ----------
def primes_upto(n):
    return [p for p in range(5, n + 1) if all(p % d for d in range(2, int(p ** 0.5) + 1))]


def cstar(r):
    if r <= 0:
        return Fraction(1, 2)
    return Fraction(comb(r, r // 2), 2 ** r)


def patterns(m):
    # all patterns prime to 3 with need(e) <= m ; need >= q so q <= m
    ps = primes_upto(m)
    out = []
    def rec(idx, cur):
        if cur:
            q = max(p for p, j in cur)
            s = max((j - 1) * (p - 1) for p, j in cur)
            need = q + 2 * s
            if len(cur) >= 2 and s == 0:
                need = q + 1
            if need <= m:
                out.append((tuple(cur), q, s))
        for i in range(idx, len(ps)):
            p = ps[i]
            j = 1
            while True:
                # necessary: q >= p and s >= (j-1)(p-1): need >= p + 2 (j-1)(p-1)
                if p + 2 * (j - 1) * (p - 1) > m:
                    break
                rec(i + 1, cur + [(p, j)])
                j += 1
    rec(0, [])
    return out


def U(m):
    tot = Fraction(0)
    pats = patterns(m)
    for cur, q, s in pats:
        kap = s + q - 1
        kp = kap if len(cur) == 1 else kap + 1
        tot += Fraction(2, 2 ** kp) * cstar(m - 2 * kp + 2)
    val = (2 ** m) * tot
    return val.numerator // val.denominator, len(pats)


# ---------- the rules ----------
def Z(r):
    return comb(r, r // 2) if r % 2 == 0 else 0


def M(r):
    return comb(r, r // 2)


def splits(m):
    out = [(m,)]
    for c in range(1, m // 2 + 1):
        out.append((m - c, c))
    for z in range(1, m // 3 + 1):
        for y in range(z, (m - z) // 2 + 1):
            x = m - y - z
            out.append((x, y, z))
    return out


class Tab:
    """holds the numbers; guard: while size 'cur' is formed only smaller b, os; NP, NU up to cur"""
    def __init__(self, b, NP, NUodd, os_):
        self.b = dict(b); self.NP = dict(NP); self.NUo = dict(NUodd); self.os = dict(os_)
        self.cur = None
        self.took = set()

    def B(self, r):
        assert self.cur is None or r < self.cur, ('b', r, self.cur)
        self.took.add(('b', r))
        return self.b[r]

    def O(self, r):
        return self.B(r) - Z(r)

    def OS(self, r):
        assert r % 2 == 1
        assert self.cur is None or r < self.cur, ('os', r, self.cur)
        self.took.add(('os', r))
        return self.os[r]

    def P(self, r):
        assert self.cur is None or r <= self.cur, ('P', r, self.cur)
        if r % 2 == 0:
            self.took.add(('NP', r))
            return self.NP[r]
        self.took.add(('NU', r))
        return self.NUo[r]

    def NPe(self, r):
        assert r % 2 == 0
        return self.P(r)

    def NU(self, r):
        if r % 2 == 0:
            return Z(r) + self.P(r)
        return self.P(r)


def Ecount(x, y, z, cond):
    tot = 0
    for s in range(-min(x, y, z), min(x, y, z) + 1):
        if (x + s) % 2 or (y + s) % 2 or (z + s) % 2:
            continue
        if not cond(s):
            continue
        tot += comb(x, (x + s) // 2) * comb(y, (y + s) // 2) * comb(z, (z + s) // 2)
    return tot


def sprime(T, x, y, z, useD=True, useR4p=True):
    # classes X,Y,Z of one parity; P of the three pair sizes
    pxy, pxz, pyz = T.P(x + y), T.P(x + z), T.P(y + z)
    tX = (pxy * pxz) // 2
    tY = (pxy * pyz) // 2
    tZ = (pxz * pyz) // 2
    uX = min(tX, pxy * M(z), pxz * M(y))
    uY = min(tY, pxy * M(z), pyz * M(x))
    uZ = min(tZ, pxz * M(y), pyz * M(x))
    cands = {'R4a': tX + tY + tZ, 'R4b': uX + uY + uZ + min(tX, tY, tZ)}
    if useR4p:
        cands["R4'"] = min(tX + uY + uZ, tY + uX + uZ, tZ + uX + uY)
    if useD:
        delta = min(pxy * 2 ** z, pxz * 2 ** y, pyz * 2 ** x)
        cands['D'] = uX + uY + uZ + delta
    best = min(cands.values())
    # name: the first of the order R4a, R4b, R4', D that attains it
    for k in ('R4a', 'R4b', "R4'", 'D'):
        if k in cands and cands[k] == best:
            return best, k


def r6(T, x, y, z):
    # X of one parity, Y, Z of the other; (R6): min over the two orders of (Y,Z)
    def one(y, z):
        return T.NU(x + y) * min(T.NU(x + z) // 2, M(z) + T.P(y + z) // 2, 2 ** z)
    return min(one(y, z), one(z, y))


def r6pp(T, x, y, z):
    return min(T.NU(x + y) * M(z), T.NU(x + z) * M(y)) + T.P(y + z) * 2 ** x


def r5(T, a, c):
    return 2 * (T.NU(a + 1) // 2) * (T.NU(c + 1) // 2)


def PP(T, a, c):
    Oa, Oc, sa, sc = T.O(a), T.O(c), T.OS(a), T.OS(c)
    assert sa <= Oa and sc <= Oc
    # floor(Oa*Oc - (Oa-sa)(Oc-sc)/2)
    return (2 * Oa * Oc - (Oa - sa) * (Oc - sc)) // 2


def even_row(T, sp, m, opt):
    """number of bad signings outside F_0 at most; returns (number, parts dict)"""
    npm = T.NPe(m)
    k = len(sp)
    if k == 1 or (k == 2 and sp[1] == 1):
        return npm, dict(rule='R1', E=0, II=0, III=0)
    if k == 2:
        a, c = sp
        if a % 2 == 0:
            III = T.B(a) * T.B(c) - Z(a) * Z(c)
            return npm + III, dict(rule='R2', E=0, II=0, III=III)
        III = PP(T, a, c)
        return npm + III, dict(rule='R3', E=0, II=0, III=III)
    x, y, z = sp
    if z == 1:
        II = r5(T, x, y)
        return npm + II, dict(rule='R5', E=0, II=II, III=0)
    odd = [t for t in sp if t % 2]
    if not odd:
        E = Ecount(x, y, z, lambda s: s != 0)
        S, by = sprime(T, x, y, z, opt.get('D', True), opt.get('R4p', True))
        III = T.B(x) * T.B(y) * T.B(z) - Z(x) * Z(y) * Z(z)
        return npm + E + S + III, dict(rule='R4', E=E, II=S, III=III, by=by)
    assert len(odd) == 2
    ev = [t for t in sp if t % 2 == 0][0]
    yy, zz = odd
    a6 = r6(T, ev, yy, zz)
    II = a6
    by = 'R6'
    if opt.get('R6pp', True):
        b6 = r6pp(T, ev, yy, zz)
        if b6 < a6:
            II, by = b6, 'R6"'
    III = Z(ev) * PP(T, yy, zz) + T.O(ev) * T.O(yy) * T.O(zz)
    return npm + II + III, dict(rule='R6', E=0, II=II, III=III, by=by)


def odd_row(T, sp, m, opt):
    """returns (row number, os number, parts)"""
    num = T.P(m)  # NU(m)
    k = len(sp)
    if k == 1 or (k == 2 and sp[1] == 1):
        return num, num, dict(rule='O1')
    if k == 2:
        a, c = sp
        row = num + T.B(a) * T.B(c)
        osn = row
        if opt.get('O7', True):
            for (big, small) in ((a, c), (c, a)):
                if small in (2, 4) and big % 2 == 1 and big >= 3:
                    osn = min(osn, num + T.B(small) * T.OS(big))
        return row, osn, dict(rule='O2')
    x, y, z = sp
    odd = [t for t in sp if t % 2]
    if len(odd) == 3:
        E = Ecount(x, y, z, lambda s: True)
        E3 = Ecount(x, y, z, lambda s: abs(s) >= 3)
        S, by = sprime(T, x, y, z, opt.get('D', True), opt.get('R4p', True))
        III = T.B(x) * T.B(y) * T.B(z) if z > 1 else 0
        row = num + E + S + III
        osn = num + E3 + S + III
        if z == 1:
            R5 = r5(T, x, y)
            row = min(row, num + R5)
            osn = num + min(S, R5 - 2 * comb(x, (x + 1) // 2) * comb(y, (y + 1) // 2))
            return row, osn, dict(rule='O5/O3')
        return row, osn, dict(rule='O3', by=by)
    assert len(odd) == 1
    xo = odd[0]
    ye, ze = [t for t in sp if t % 2 == 0]
    a6 = r6(T, xo, ye, ze)
    II = a6
    if opt.get('R6pp', True):
        II = min(II, r6pp(T, xo, ye, ze))
    III = T.B(xo) * T.B(ye) * T.B(ze) if xo > 1 else 0
    row = num + II + III
    if z == 1:
        assert xo == 1
        row = min(row, num + r5(T, x, y))
        return row, row, dict(rule='O5/O4')
    return row, row, dict(rule='O4')


def form(T, m, opt=None):
    opt = opt or {}
    T.cur = m
    T.took = set()
    rows = []
    for sp in splits(m):
        if m % 2 == 0:
            n, parts = even_row(T, sp, m, opt)
            rows.append((sp, n, None, parts))
        else:
            n, o, parts = odd_row(T, sp, m, opt)
            assert o <= n, (sp, o, n)
            rows.append((sp, n, o, parts))
    took = set(T.took)
    T.cur = None
    return rows, took
