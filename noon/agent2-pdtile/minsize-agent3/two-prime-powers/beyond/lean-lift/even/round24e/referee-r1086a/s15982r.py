# Second look: Statement S15982 and Theorem R1086+, by a program of my own, from the statements.
# (1) the largest double sum over the pure signings of a large union of sixteen (three lists) and of a full union
#     of fourteen (two lists), over all ways to lay Z (six) and the rest: by the formula of Lemma S1086 (c) AND by
#     going through all signings of the union (the set with five equal class sums +-2, weight p(8 or 10, sum on Z));
# (2) the table over all placements of the thirteen heavy lists with the numbers of Lemma S1086 (c) as returned
#     and with those of Statement S15982 for a union inside one class;
# (3) the sums of Theorem R1086, of Remark V (V2), (V5) and of Theorem R1086+ with N24's numbers.
import itertools
from math import comb
import numpy as np


def p(k, s):
    if (k + s) % 2 or abs(s) > k:
        return 0
    return comb(k, (k + s) // 2)


def vecs(total, cap):
    """all integer vectors 0 <= v <= cap with the given sum"""
    out = []

    def rec(i, left, cur):
        if i == len(cap):
            if left == 0:
                out.append(tuple(cur))
            return
        for a in range(0, min(cap[i], left) + 1):
            rec(i + 1, left - a, cur + [a])
    rec(0, total, [])
    return out


def dsum(kW, kZ, m):
    """sum over u = +-1 and (z_c) of prod_c p(kZ_c, z_c) p(kW_c, z_c + 2u) * p(m, sum z_c)"""
    tot = 0
    for u in (1, -1):
        # polynomial in the sum of z: dictionary sum -> number
        d = {0: 1}
        for c in range(5):
            nd = {}
            for z in range(-kZ[c], kZ[c] + 1):
                w = p(kZ[c], z) * p(kW[c], z + 2 * u)
                if w:
                    for s0, v in d.items():
                        nd[s0 + z] = nd.get(s0 + z, 0) + v * w
            d = nd
        tot += sum(v * p(m, s0) for s0, v in d.items())
    return tot


def npure(kW, kZ):
    tot = 0
    for u in (1, -1):
        v = 1
        for c in range(5):
            v *= sum(p(kZ[c], z) * p(kW[c], z + 2 * u) for z in range(-kZ[c], kZ[c] + 1))
        tot += v
    return tot


def brute(kW, kZ, m):
    """the same sum from the definition: all signings of the union (W then Z in each class), those with five equal
    class sums +-2 of (eps on W, minus eps on Z), each with the weight p(m, sum of eps on Z)"""
    size = sum(kW) + sum(kZ)
    cls, isz = [], []
    for c in range(5):
        cls += [c] * (kW[c] + kZ[c])
        isz += [0] * kW[c] + [1] * kZ[c]
    cls, isz = np.array(cls), np.array(isz)
    idx = np.arange(1 << size, dtype=np.int64)
    S = np.stack([1 - 2 * ((idx >> i) & 1) for i in range(size)], axis=1)     # eta' = (eps on W, -eps on Z)
    cs = np.stack([S[:, cls == c].sum(axis=1) for c in range(5)], axis=1)
    pure = (np.abs(cs[:, 0]) == 2) & (cs == cs[:, :1]).all(axis=1)
    sz = S[pure][:, isz == 1].sum(axis=1)            # sum of eta' on Z = - sum of eps on Z
    return int(sum(p(m, int(s)) for s in sz)), int(pure.sum())


print('(1) the largest double sums')
for (name, lists, tot, m, kz) in (('sixteen (X u Z), weight p(8, .)', [(4, 4, 4, 2, 2), (6, 4, 2, 2, 2), (8, 2, 2, 2, 2)], 16, 8, 6),
                                  ('fourteen (Y u Z), weight p(10, .)', [(4, 4, 2, 2, 2), (6, 2, 2, 2, 2)], 14, 10, 6)):
    best = (0, None, None)
    ncase = 0
    nbrute = 0
    for L in lists:
        for kZ in vecs(kz, L):
            kW = tuple(a - b for a, b in zip(L, kZ))
            v = dsum(kW, kZ, m)
            ncase += 1
            # the definition, for every case
            b, npu = brute(kW, kZ, m)
            nbrute += 1
            assert b == v, (L, kZ, v, b)
            assert npu == npure(kW, kZ) == {(4, 4, 4, 2, 2): 128, (6, 4, 2, 2, 2): 120, (8, 2, 2, 2, 2): 112, (4, 4, 2, 2, 2): 32, (6, 2, 2, 2, 2): 30}[L]
            if v > best[0]:
                best = (v, L, kZ)
    print('   %s: %d ways to lay Z in the lists %s; formula = count over all signings in each of the %d; largest %d for the list %s with k_Z = %s' % (
        name, ncase, lists, nbrute, best[0], best[1], best[2]))
    if tot == 16:
        assert best[0] == 6720
        print('   ASSERTED: 6720; with 8*70: %d; 96*70 = %d' % (6720 + 560, 96 * 70))
    else:
        assert best[0] == 6300
        print('   ASSERTED: 6300; with 2*45: %d; 22*252 = %d' % (6300 + 90, 22 * 252))
assert 6720 + 560 == 7280 and 6300 + 90 == 6390 and 136 * 34 // 2 == 2312 and 7280 + 6390 + 2312 == 15982
print('   ASSERTED: 7280 + 6390 + 2312 = 15982')

LISTS = [(6, 6, 4, 4, 4), (8, 4, 4, 4, 4), (10, 4, 4, 4, 2), (6, 6, 6, 4, 2), (8, 6, 4, 4, 2), (12, 4, 4, 2, 2), (10, 6, 4, 2, 2),
         (14, 4, 2, 2, 2), (16, 2, 2, 2, 2), (8, 6, 6, 2, 2), (8, 8, 4, 2, 2), (12, 6, 2, 2, 2), (10, 8, 2, 2, 2)]
N24 = [30928, 30784, 29800, 29056, 28936, 28552, 28216, 27616, 26984, 27256, 27144, 27096, 26696]
N24_NOPROP = {(12, 4, 4, 2, 2): 28584, (14, 4, 2, 2, 2): 27904, (16, 2, 2, 2, 2): 27368, (12, 6, 2, 2, 2): 27126}
N24_RETURNED = {(14, 4, 2, 2, 2): 27952, (16, 2, 2, 2, 2): 27432}
E = 2 * (210 * 56 * 15 + 120 * 28 * 6 + 45 * 8 * 1)
assert E == 393840


def kind(v, total):
    nz = [a for a in v if a]
    if len(nz) == 1:
        return 'inclass'
    if len(nz) == 5 and all(a % 2 == 0 for a in v):
        return 'full'
    return 'neither'


def table(wide, n16=96, n14=22):
    """largest SX + SY + SZ by list; wide = True: Statement S15982 for a union inside one class"""
    res = {}
    nplace = 0
    maxSX = maxSY = maxSZ = 0
    for L in LISTS:
        best = (0, None)
        cnt = 0
        for kZ in vecs(6, L):
            r1 = tuple(a - b for a, b in zip(L, kZ))
            for kY in vecs(8, r1):
                kX = tuple(a - b for a, b in zip(r1, kY))
                cnt += 1
                a16 = tuple(a + b for a, b in zip(kX, kZ))
                a14 = tuple(a + b for a, b in zip(kY, kZ))
                k16, k14 = kind(a16, 16), kind(a14, 14)
                if k16 == 'full':
                    n5x = npure(kX, kZ)
                    SX = dsum(kX, kZ, 8) + 8 * 70
                    nux = n5x + 8
                elif k16 == 'inclass':
                    SX = max(7280, n16 * 70) if wide else 136 * 70
                    nux = 136
                else:
                    SX = n16 * 70
                    nux = n16
                if k14 == 'full':
                    n5y = npure(kY, kZ)
                    SY = dsum(kY, kZ, 10) + 2 * 45
                    nuy = n5y + 2
                elif k14 == 'inclass':
                    SY = (max(6390, n14 * 252) if wide else 34 * 252)
                    nuy = 34
                else:
                    SY = n14 * 252
                    nuy = n14
                SZ = nux * nuy // 2
                if k16 == 'full' and k14 == 'full':
                    P55 = 0
                    for u in (1, -1):
                        for u2 in (1, -1):
                            v = 1
                            for c in range(5):
                                v *= sum(p(kZ[c], z) * p(kX[c], z + 2 * u) * p(kY[c], z + 2 * u2) for z in range(-kZ[c], kZ[c] + 1))
                            P55 += v
                    SZ = min(SZ, P55 + 8 * 17 + 2 * 68)
                maxSX, maxSY, maxSZ = max(maxSX, SX), max(maxSY, SY), max(maxSZ, SZ)
                if SX + SY + SZ > best[0]:
                    best = (SX + SY + SZ, (kX, kY, kZ, k16, k14, SX, SY, SZ))
        nplace += cnt
        res[L] = (best[0], cnt, best[1])
    return res, nplace, (maxSX, maxSY, maxSZ)


print('(2) the table over all placements')
T0, np0, mx0 = table(False)
T1, np1, mx1 = table(True)
assert np0 == np1 == 182141
print('   placements in all: %d; by list: %s' % (np0, [T0[L][1] for L in LISTS]))
print('   Lemma S1086 (d) as returned, largest SX + SY + SZ by list: %s' % [T0[L][0] for L in LISTS])
assert [T0[L][0] for L in LISTS] == [14232, 14232, 14646, 14646, 14646, 14646, 14646, 18024, 18086, 14646, 14646, 14646, 14646]
print('   with Statement S15982 for a union inside one class:        %s' % [T1[L][0] for L in LISTS])
assert [T1[L][0] for L in LISTS] == [14232, 14232, 14646, 14646, 14646, 14646, 14646, 15846, 15846, 14646, 14646, 14646, 14646]
print('   largest SX, SY, SZ over all placements: as returned %s, with S15982 %s' % (mx0, mx1))
assert mx1[0] <= 7280 and mx1[1] <= 6390 and mx1[2] <= 2312 and max(T1[L][0] for L in LISTS) <= 15982
for L in ((14, 4, 2, 2, 2), (16, 2, 2, 2, 2)):
    print('   %s: as returned %s; with S15982 %s' % (L, T0[L][2], T1[L][2]))
print('   ASSERTED: the thirteen numbers of (d) as returned; 15846 for the two lists with S15982; SX <= 7280, SY <= 6390, SZ <= 2312, sum <= 15982 on every placement')

print('(3) the sums')


def rowsums(III, T, n24, S_notheavy):
    by = [E + III + T[L][0] + n for L, n in zip(LISTS, n24)]
    return by, E + III + S_notheavy + 17440


def show(name, III, T, n24, S_notheavy, want_by=None, want_max=None, want_nh=None):
    by, nh = rowsums(III, T, n24, S_notheavy)
    mx = max(by)
    print('   %s: by list %s; largest %d under %s; not heavy %d; the row %d' % (name, by, mx, LISTS[by.index(mx)], nh, max(mx, nh)))
    if want_by is not None:
        assert by == want_by, (name, by)
    if want_max is not None:
        assert max(mx, nh) == want_max, (name, mx, nh)
    if want_nh is not None:
        assert nh == want_nh, (name, nh)
    return by, nh


show('Theorem R1086 (i), (ii)', 61472, T0, N24, 20400,
     [500472, 500328, 499758, 499014, 498894, 498510, 498174, 500952, 500382, 497214, 497102, 497054, 496654], 500952, 493152)
show('Theorem R1086 (iii), N-prime(X) empty', 60176, T0, N24, 20400, None, 499656, None)
by, nh = show('Theorem R1086+ (ii), with S15982', 61472, T1, N24, 15982, None, 500472, 488734)
assert by[7] == 498774 and by[8] == 498142 and LISTS[by.index(max(by))] == (6, 6, 4, 4, 4)
by, nh = show('Theorem R1086+ (iii), with (once)', 61376, T0, N24, 20400, None, 500856, None)
assert LISTS[by.index(max(by))] == (14, 4, 2, 2, 2)
show('Theorem R1086+ (iv), with both', 61376, T1, N24, 15982,
     [500376, 500232, 499662, 498918, 498798, 498414, 498078, 498678, 498046, 497118, 497006, 496958, 496558], 500376, 488638)
show('Theorem R1086+ (v), N-prime(X) empty, with S15982', 60176, T1, N24, 15982, None, 499176, None)
assert 501954 - 500376 == 1578 and 2704156 + 500376 == 3204532 and 2704156 + 500952 == 3205108
# without Remark N14' (30 for 22)
T0b, _, _ = table(False, 96, 30)
T1b, _, _ = table(True, 96, 30)
by, nh = show("without Remark N14' (30 for 22), as returned", 61472, T0b, N24, 20400, None, 503000, None)
by, nh = show("without Remark N14', with both arguments", 61376, T1b, N24, 15982 + (7560 - 6390), None, 502904, None)
assert T1b[(6, 6, 4, 4, 4)][0] == 7280 + 7560 + 1920 == 16760
by2, nh2 = show("without Remark N14', with S15982 alone", 61472, T1b, N24, 15982 + (7560 - 6390), None, 503000, None)
print('      lists above 501954 without the remark (both arguments): %s' % [L for L, v in zip(LISTS, by) if v > 501954])
# without N24's two propositions
n24np = [N24_NOPROP.get(L, n) for L, n in zip(LISTS, N24)]
n24ret = [N24_RETURNED.get(L, N24_NOPROP.get(L, n)) for L, n in zip(LISTS, N24)]
by, nh = show("(V5) without N24's Propositions T24 and P24, as returned", 61472, T0, n24np, 20400, None, 501240, None)
assert [by[LISTS.index(L)] for L in ((12, 4, 4, 2, 2), (14, 4, 2, 2, 2), (16, 2, 2, 2, 2), (12, 6, 2, 2, 2))] == [498542, 501240, 500766, 497084]
by, nh = show("(V5) with N24's numbers as N24 was returned", 61472, T0, n24ret, 20400, None, 501288, None)
for nm, III, n24x in (('(ii)', 61472, n24np), ('(iv)', 61376, n24np), ('(v)', 60176, n24np), ('(ii), N24 as returned', 61472, n24ret), ('(iv), N24 as returned', 61376, n24ret)):
    by, nh = rowsums(III, T1, n24x, 15982)
    assert LISTS[by.index(max(by))] == (6, 6, 4, 4, 4) and max(by) == {61472: 500472, 61376: 500376, 60176: 499176}[III]
    print("   form %s without the two propositions: largest %d, under (6,6,4,4,4); the four lists: %s" % (
        nm, max(by), [by[LISTS.index(L)] for L in ((12, 4, 4, 2, 2), (14, 4, 2, 2, 2), (16, 2, 2, 2, 2), (12, 6, 2, 2, 2))]))
print('   ASSERTED: every sum named above')

print('(4) two further sums (second look)')
# the form for N-prime(X) empty without Remark N14-prime: is it above 501954 ?
by, nh = show("form (v) (N-prime(X) empty, S15982) WITHOUT Remark N14'", 60176, T1b, N24, 15982 + (7560 - 6390), None, 501704, None)
assert max(by) < 501954
by, nh = show("Theorem R1086 (iii) (N-prime(X) empty, as returned) WITHOUT Remark N14'", 60176, T0b, N24, 20400, None, 501704, None)
# without Remark N16-prime (118 for 96), with the arguments; a union in one class then takes max(7280, 118*70)
T1c, _, _ = table(True, 118, 22)
T0c, _, _ = table(False, 118, 22)
show("without Remark N16' (118 for 96), as returned", 61472, T0c, N24, 20400, None, 501906, None)
show("without Remark N16', with S15982 alone", 61472, T1c, N24, max(7280, 118 * 70) + 6390 + 2312, None, 501906, None)
show("without Remark N16', with both arguments", 61376, T1c, N24, max(7280, 118 * 70) + 6390 + 2312, None, 501810, None)
print('   ASSERTED: 501704 (so the form for N-prime(X) empty does not need Remark N14-prime), 501906, 501810')
