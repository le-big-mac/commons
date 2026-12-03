# Referee RB, second look, point 3 (b), (c): Statement 4 written from its words (revised text, part 2) with the numbers
# of T24's "Given"; the table at twenty-four against T24's printed table; the cover for every even m from 6 to 38.
import re, sys
from math import comb
from rblib import Bv, NPv, NUo, OSv, Zf, M, splits

T24 = '/home/agent3/lean/lift-check/even/round24e/t24/result.final.md'


def NP(r):
    return NPv[r]


def NU(r):
    return NUo[r] if r % 2 else Zf(r) + NPv[r]


def O(r):
    return Bv[r] - Zf(r)          # even r: b - Z; odd r: b


def os_(r):
    return min(OSv[r], O(r))      # "(if a given os(r) is larger, O(r) takes its place)"


def PP(a, c):
    # the integer part of O(a)O(c) - (O(a)-os(a))(O(c)-os(c))/2
    return (2 * O(a) * O(c) - (O(a) - os_(a)) * (O(c) - os_(c))) // 2


def Esum(x, y, z):
    return sum(comb(x, (x + s) // 2) * comb(y, (y + s) // 2) * comb(z, (z + s) // 2)
               for s in range(-min(x, y, z), min(x, y, z) + 1) if s % 2 == 0 and s != 0)


def Sprime(x, y, z, useD=False):
    pxy, pxz, pyz = NP(x + y), NP(x + z), NP(y + z)
    tX, tY, tZ = (pxy * pxz) // 2, (pxy * pyz) // 2, (pxz * pyz) // 2
    uX = min(tX, pxy * M(z), pxz * M(y))
    uY = min(tY, pxy * M(z), pyz * M(x))
    uZ = min(tZ, pxz * M(y), pyz * M(x))
    r4 = min(tX + tY + tZ, uX + uY + uZ + min(tX, tY, tZ))
    r4p = min(tX + uY + uZ, tY + uX + uZ, tZ + uX + uY)
    out = min(r4, r4p)
    if useD:
        delta = min(pxy * 2 ** z, pxz * 2 ** y, pyz * 2 ** x)
        out = min(out, uX + uY + uZ + delta)
    return out


def R2(sizes):
    p1 = p2 = 1
    for r in sizes:
        p1 *= Zf(r) + O(r)
        p2 *= Zf(r)
    return p1 - p2


def R5(a, c):
    return 2 * (NU(a + 1) // 2) * (NU(c + 1) // 2)


def R6(x, y, z):
    def one(y, z):
        return NU(x + y) * min(NU(x + z) // 2, M(z) + NP(y + z) // 2, 2 ** z)
    return min(one(y, z), one(z, y))


def R6pp(x, y, z):
    return min(NU(x + y) * M(z), NU(x + z) * M(y)) + NP(y + z) * 2 ** x


def cover(sizes):
    """the clause (Cover), sentence by sentence; returns the list of the kinds that the split falls under"""
    m = sum(sizes)
    k = len(sizes)
    kinds = []
    if sizes == (m,) or sizes == (m - 1, 1):
        kinds.append('(m), (m-1,1): (R1)')
    if k == 2 and all(c % 2 == 0 for c in sizes):
        kinds.append('two even: (R1), (R2)')
    if k == 2 and all(c % 2 == 1 and c >= 3 for c in sizes):
        kinds.append('two odd, each at least three: (R1), (R3)')
    if k == 3 and all(c % 2 == 0 for c in sizes):
        kinds.append("three even: (R4), (R4'), (R2)")
    if k == 3 and 1 in sizes:
        kinds.append('three classes, one of one element: (R5)')
    if k == 3 and sum(1 for c in sizes if c % 2 == 0) == 1 and all(c >= 3 for c in sizes if c % 2 == 1):
        kinds.append("one even, two odd each at least three: (R6), (R6'')")
    return kinds


def row(sizes, NPm, useD=False, use6pp=False):
    """(Rows): returns (equal sums, II other, III, N', row, kind)"""
    kinds = cover(sizes)
    assert len(kinds) == 1, (sizes, kinds)
    kind = kinds[0]
    if kind.startswith('(m)'):
        E = II = III = 0
    elif kind.startswith('two even'):
        E = II = 0
        III = R2(sizes)
    elif kind.startswith('two odd'):
        E = II = 0
        III = PP(*sizes)
    elif kind.startswith('three even'):
        E = Esum(*sizes)
        II = Sprime(*sizes, useD=useD)
        III = R2(sizes)
    elif kind.startswith('three classes, one of one'):
        rest = list(sizes)
        rest.remove(1)
        E = 0
        II = R5(*rest)
        III = 0
    else:
        x = [c for c in sizes if c % 2 == 0][0]
        y, z = [c for c in sizes if c % 2 == 1]
        E = 0
        II = R6(x, y, z)
        if use6pp:
            II = min(II, R6pp(x, y, z))
        III = Zf(x) * PP(y, z) + O(x) * O(y) * O(z)
    return E, II, III, NPm, E + II + III + NPm, kind


if __name__ == '__main__':
    # ---- (b) the table at twenty-four ----
    lines = open(T24).read().split('\n')
    tab = {}
    order = []
    for ln in lines:
        mt = re.match(r'^\| \((\d+(?:,\d+)*)\) \|', ln)
        if not mt:
            continue
        cells = [c.strip() for c in ln.strip().strip('|').split('|')]
        if len(cells) != 8:
            continue
        sp = tuple(int(v) for v in mt.group(1).split(','))
        if sum(sp) != 24:
            continue

        def nums_of(cell):
            return [int(v) for v in re.findall(r'\d+', cell.replace('†', ''))]
        assert sp not in tab, sp
        tab[sp] = [nums_of(c) for c in cells[1:7]] + [cells[7]]
        order.append(sp)
    print("rows read from T24's table (first cell a first split of 24, eight cells):", len(tab))
    mine = [s for s in splits(24)]
    assert sorted(mine) == sorted(tab), "the first splits differ"
    print("my first splits of 24:", len(mine), "; the same set as T24's rows (asserted)")
    assert all(v % 2 == 0 for v in Bv.values()) and all(v % 2 == 0 for v in NPv.values()) and all(v % 2 == 0 for v in NUo.values()) and all(v % 2 == 0 for v in OSv.values())
    print("every number of the Given list (b, NP, NU, os) is even (asserted)")
    bykind = {}
    ndiff = 0
    six = []
    nseventh = 0
    for sp in order:
        E, II, III, Np, rw, kind = row(sp, NPv[24])
        t = tab[sp]
        bykind[kind] = bykind.get(kind, 0) + 1
        got = [E, II, III, Np, rw]
        want = [t[0][0], t[1][0], t[2][0], t[3][0], t[4][0]]
        if got != want:
            ndiff += 1
            print("DIFFERENT:", sp, got, want)
        # the seventh column: (the last number of the row cell) + 2704156
        if t[4][-1] + 2704156 == t[5][0]:
            nseventh += 1
        else:
            print("seventh column is not the last number of 'row' + 2704156:", sp, t[4], t[5])
        # rule D and (R6'')
        ED, IID, IIID, _, rwD, _ = row(sp, NPv[24], useD=True)
        assert (ED, IID, IIID, rwD) == (E, II, III, rw), ("rule D changes", sp)
        if kind.startswith('one even'):
            E6, II6, III6, _, rw6, _ = row(sp, NPv[24], use6pp=True)
            if II6 < II:
                six.append((sp, II6, II, rw6, t[1], t[4]))
    print("rows equal in all five columns (equal sums, II other, III, N', row; first number of a cell with a dagger):", len(order) - ndiff, "of", len(order))
    assert ndiff == 0
    print("seventh column equal to (last number of 'row') + 2704156 in", nseventh, "of", len(order))
    print("rows by kind:", sorted(bykind.items()))
    print("rule D changes no row of 24 (asserted)")
    print("(R6'') smaller than (R6) in", len(six), "rows of", bykind["one even, two odd each at least three: (R6), (R6'')"])
    for s in six:
        print("   ", s[0], "(R6'')", s[1], "for", s[2], "; the row", s[3], "; T24's cells II other", s[4], "row", s[5])
    # the text's six rows
    text6 = {(13, 7, 4): (190528, 204608, 395096), (11, 9, 4): (186300, 198330, 371812), (11, 7, 6): (187276, 242220, 386108),
             (9, 9, 6): (186268, 478396, 376388), (10, 7, 7): (190496, 231296, 399952), (9, 8, 7): (186268, 233188, 380660)}
    assert {s[0]: (s[1], s[2], s[3]) for s in six} == text6
    print("these six rows and their numbers are the text's (asserted)")
    # ---- (c) the cover ----
    print()
    tot = 0
    allk = {}
    for m in range(2, 40, 2):
        ks = {}
        for sp in splits(m):
            c = cover(sp)
            assert len(c) == 1, (m, sp, c)
            ks[c[0]] = ks.get(c[0], 0) + 1
            allk[c[0]] = allk.get(c[0], 0) + (1 if 6 <= m <= 38 else 0)
            # the parity fact of the clause: none or two classes of odd size
            assert sum(1 for x in sp if x % 2) in (0, 2)
        if 6 <= m <= 38:
            tot += len(splits(m))
        print("m=%2d: %3d first splits, each under exactly one sentence of (Cover): %s" % (m, len(splits(m)), sorted(ks.values())))
    print("first splits of the even m from 6 to 38:", tot, "; every one under exactly one sentence of the clause (asserted; also for m = 2, 4)")
    print("by sentence (m = 6..38):", sorted(allk.items()))
