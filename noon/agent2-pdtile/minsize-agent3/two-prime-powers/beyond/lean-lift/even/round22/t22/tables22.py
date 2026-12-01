"""T22: the rows of twenty-two elements by 3-split (Theorem A22) and the case lists of the row lemmas
L193, L175, L157, P146, P128, P1010 (and the crude triples of Remark C).  Nothing here is a proof: the program
evaluates the case lists that part 2 of result.md proves, and asserts the numbers that the text prints.
The functions Z, M, NU, PP, splits, Eq, S_R4 and row are the planner's (round22/plan/table22.py), read and held
against T20's Rules as its text states them; before anything else the same functions are run for twenty elements
and asserted against the 44 first numbers of T20's printed table.
usage: tables22.py            (prints the table and the lists; every number of the text is asserted here)"""
from math import comb

def Z(r): return comb(r, r // 2) if r % 2 == 0 else 0
def M(r): return comb(r, r // 2)

# b(r) = 2^r beta(r): all bad signings of r elements (beta(2), ..., beta(21) as the brief lists them)
b = {1: 0, 2: 2, 3: 2, 4: 6, 5: 8, 6: 22, 7: 28, 8: 78, 9: 96, 10: 292, 11: 344, 12: 1078, 13: 1260, 14: 4046, 15: 4654,
     16: 15218, 17: 17394, 18: 57604, 19: 65526, 20: 219190, 21: 248462}
O = {r: b[r] - Z(r) for r in b}                      # outside F_0 (odd r: all bad signings)
assert [O[r] for r in range(1, 22)] == [0, 0, 2, 0, 8, 2, 28, 8, 96, 40, 344, 154, 1260, 614, 4654, 2348, 17394, 8984, 65526, 34434, 248462]
NP = {2: 0, 4: 0, 6: 0, 8: 0, 10: 2, 12: 8, 14: 34, 16: 136, 18: 544, 20: 2178, 22: 8206}
NUodd = {1: 0, 3: 0, 5: 2, 7: 8, 9: 26, 11: 92, 13: 330, 15: 1202, 17: 4448, 19: 16668, 21: 62838}
os_ = {1: 0, 3: 0, 5: 2, 7: 8, 9: 30, 11: 124, 13: 626, 15: 4384, 17: 17394, 19: 65526}    # 17, 19: the trivial os = O
def NU(r): return NUodd[r] if r % 2 else Z(r) + NP[r]
def PP(a, c): return O[a] * O[c] - (O[a] - os_[a]) * (O[c] - os_[c]) // 2

def splits(m):
    out = [(m,)]
    for a in range(m - 1, 0, -1):
        if a >= m - a: out.append((a, m - a))
    for a in range(m - 2, 0, -1):
        for c in range(min(a, m - a - 1), 0, -1):
            d = m - a - c
            if c >= d >= 1: out.append((a, c, d))
    return out

def Eq(x, y, z):
    return sum(comb(x, (x + s) // 2) * comb(y, (y + s) // 2) * comb(z, (z + s) // 2)
               for s in range(-min(x, y, z), min(x, y, z) + 1) if s and (x + s) % 2 == 0 and (y + s) % 2 == 0 and (z + s) % 2 == 0)

def S_R4(x, y, z):
    """(with Remark R4', (R4) as T20 states it)"""
    def t(a, c, d): return NP[a + c] * NP[a + d] // 2
    def u(a, c, d): return min(t(a, c, d), NP[a + c] * M(d), NP[a + d] * M(c))
    tX, tY, tZ = t(x, y, z), t(y, x, z), t(z, x, y)
    uX, uY, uZ = u(x, y, z), u(y, x, z), u(z, x, y)
    r4 = min(tX + tY + tZ, uX + uY + uZ + min(tX, tY, tZ))
    r4p = min(tX + uY + uZ, tY + uX + uZ, tZ + uX + uY)
    return min(r4, r4p), r4

def row(sp, m, sharper=True):
    """(E, II other, III, N') by the Rules alone"""
    n = NP[m]
    if len(sp) == 1 or (len(sp) == 2 and sp[1] == 1): return (0, 0, 0, n)
    if len(sp) == 2:
        a, c = sp
        if a % 2 == 0: return (0, 0, (Z(a) + O[a]) * (Z(c) + O[c]) - Z(a) * Z(c), n)
        return (0, 0, PP(a, c), n)
    a, c, d = sp
    if d == 1: return (0, 2 * NU(a + 1) * NU(c + 1) // 4, 0, n)
    ev = [r for r in sp if r % 2 == 0]; od = [r for r in sp if r % 2]
    if len(ev) == 3:
        III = 1
        for r in sp: III *= Z(r) + O[r]
        return (Eq(a, c, d), S_R4(a, c, d)[0 if sharper else 1], III - Z(a) * Z(c) * Z(d), n)
    x = ev[0]; y, z = od
    def one(y, z): return NU(x + y) * min(NU(x + z) / 2, M(z) + NP[y + z] / 2, 2 ** z)
    return (0, int(min(one(y, z), one(z, y))), Z(x) * PP(y, z) + O[x] * O[y] * O[z], n)

def parts(m, k, mx=None):
    """partitions of m into exactly k parts, non-increasing"""
    mx = m if mx is None else mx
    if k == 1:
        if 1 <= m <= mx: yield (m,)
        return
    for a in range(min(m - k + 1, mx), 0, -1):
        for rest in parts(m - a, k - 1, a): yield (a,) + rest
def splits3(m): return [sp for k in (1, 2, 3) for sp in parts(m, k)]
def mprod(sp):
    """the product of the numbers of bad signings of the classes (0 for a split with one class: no level above)"""
    if len(sp) == 1: return 0
    p = 1
    for r in sp: p *= b[r]
    return p

# ---------------------------------------------------------------- the rows of two odd classes
def L193():
    i = NUodd[19] + NP[18]                      # (i): nineteen with 3-split (17,1,1), sums other than +-3
    S19 = 57346                                 # T19's Lemma S19: all bad signings, 3-split not (17,1,1)
    return i, max(b[19] + i, 2 * S19), (b[19] + i, 2 * S19)
def L175():
    N17, B17, B17o = NUodd[17], b[17], 15344    # T17: Lemma B17; Theorem 1; Theorem 1 for a 3-split other than (15,1,1)
    III17 = max(mprod(sp) for sp in splits3(17) if sp != (15, 1, 1))
    assert III17 == 9308 == mprod((15, 2))
    i17 = NP[16]                                # the 136 others of II under (15,1,1)
    cases = {'K (3,1,1), j_K < j_C': 8 * N17,
             'K (3,1,1), j_K = j_C': 2 * N17 + max(3 * 2 * comb(15, 8) + 6 * i17, 6 * B17o),
             'K (3,1,1), j_K > j_C': 2 * B17 + 6 * III17,
             'K (3,2), j_K >= j_C': 2 * B17 + 4 * III17,
             'K (3,2), j_K < j_C': 2 * N17 + 4 * B17,
             'K another 3-split': 2 * B17}
    return max(cases.values()), cases
# the class of seven by its 3-split (Lemma S7): (|II|, |III|); |N| <= 8, all bad <= 28
SEVEN = {(7,): (0, 0), (6, 1): (0, 0), (5, 2): (4, 16), (4, 3): (0, 12), (5, 1, 1): (20, 0), (4, 2, 1): (0, 0), (3, 3, 1): (18, 0), (3, 2, 2): (2, 8)}
II15 = {}                                       # T15's column II (its proof of Lemma S), formed again from its five rules
def _ii15():
    nu = {1: 0, 2: 2, 3: 0, 4: 6, 5: 2, 6: 20, 7: 8, 8: 70, 9: 26, 10: 254, 11: 92, 12: 932, 13: 330, 14: 3432 + 34}
    nup = {2: 0, 4: 0, 6: 0, 8: 0, 10: 2, 12: 8, 14: 34}
    for sp in splits3(15):
        if sp == (13, 1, 1): continue
        if len(sp) == 1 or sp[1] == 1 and len(sp) == 2: v = 0
        elif len(sp) == 2: v = nu[sp[0]] * nu[sp[1]]
        elif sp[2] == 1: v = 2 * (nu[sp[0] + 1] // 2) * (nu[sp[1] + 1] // 2)
        elif all(r % 2 for r in sp):
            v = sum(comb(sp[0], (sp[0] + s) // 2) * comb(sp[1], (sp[1] + s) // 2) * comb(sp[2], (sp[2] + s) // 2) for s in range(-sp[2], sp[2] + 1, 2))
            v += nup[sp[0] + sp[1]] * 2 ** sp[2] + nup[sp[0] + sp[2]] * 2 ** sp[1] + nup[sp[1] + sp[2]] * 2 ** sp[0]
        else:
            c = [r for r in sp if r % 2][0]; a, d = [r for r in sp if r % 2 == 0]
            v = min(nu[a + c] * 2 ** d, nu[d + c] * 2 ** a)
        II15[sp] = v
_ii15()
T15_PRINTED_II = {(13, 2): 660, (12, 3): 0, (11, 4): 552, (10, 5): 508, (9, 6): 520, (8, 7): 560, (12, 2, 1): 0, (11, 3, 1): 2796, (11, 2, 2): 1320, (10, 4, 1): 92,
                  (10, 3, 2): 1320, (9, 5, 1): 2540, (9, 4, 2): 1320, (9, 3, 3): 2564, (8, 6, 1): 104, (8, 5, 2): 1320, (8, 4, 3): 1472, (7, 7, 1): 2450, (7, 6, 2): 1320, (7, 5, 3): 2438}
for _sp, _v in T15_PRINTED_II.items(): assert II15[_sp] == _v, (_sp, II15[_sp], _v)       # the rows of T15's table that I read
assert max(II15.values()) == 2796
def L157(IIC=4384):
    """IIC: a bound for |II(C)| of a class of fifteen: 4384 (T15's Theorem 1, 3-split not (13,1,1); under (13,1,1) |II(C)| <= 3432 + 34),
    or 2796 (the column II of T15's proof of Lemma S, for the second number of the lemma)"""
    N15, B15, IIIC = NUodd[15], b[15], 2520
    assert IIIC == max(mprod(sp) for sp in splits3(15)) == mprod((13, 2))
    II13 = 2 * comb(13, 7) + NP[14]                               # |II(C)| under (13,1,1): 3432 of sum +-3 and 34 others
    out = {}
    for sp, (ii, iii) in SEVEN.items():
        n7 = 8
        lt = iii * B15 + (28 - iii) * N15                        # j_K < j_C: kappa in III(K) with any eta; the others with eta in N(C)
        gt = n7 * B15 + (ii + iii) * IIIC                         # j_K > j_C: kappa in N(K) with any eta; v >= j_K: eta in III(C)
        if sp in ((5, 1, 1), (3, 3, 1)):                          # j_K = j_C: N x N, II x II, III x III; C (13,1,1): II x II by the sum
            eq = n7 * N15 + max(ii * IIC, (ii // 2) * 2 * comb(13, 7) + ii * NP[14]) + iii * IIIC
        else:
            eq = n7 * N15 + ii * max(IIC, II13) + iii * IIIC
        out[sp] = (lt, eq, gt)
    return max(max(v) for v in out.values()), out

# ---------------------------------------------------------------- the pair lemmas
def oC_two(sp, m):
    """|O_C| by (R0), (R1), (R2) for a 3-split with two even classes; O(m) otherwise"""
    if len(sp) == 2 and sp[0] % 2 == 0 and sp[1] >= 2:
        a, c = sp
        return min(O[m], NP[m] + (Z(a) + O[a]) * (Z(c) + O[c]) - Z(a) * Z(c))
    return O[m]
def P146():
    oC, bC, nC = O[14], b[14], NP[14]
    c1 = oC * 20                                                  # O_K empty
    c2 = 2 * bC + 8 * oC + 12 * nC                                # O_K not empty, j_K <= j_C
    c3 = {sp: 2 * mprod(sp) + 20 * oC_two(sp, 14) for sp in splits3(14) if len(sp) > 1}
    return max(c1, c2, max(c3.values())), (c1, c2, c3)
S8 = {(6, 2): (4, 40), (5, 3): (8, 6), (4, 3, 1): (6, 0), (4, 2, 2): (8, 24), (3, 3, 2): (6, 4)}     # (|O_K|, M_K), T16's Lemma S8
def P128():
    oC, bC, nC = O[12], b[12], NP[12]
    c1 = oC * 70
    c2 = {sp: o * bC + oC * mk + nC * (70 - mk) for sp, (o, mk) in S8.items()}
    c2[(6, 1, 1)] = max(o * bC + oC * (8 - o) + nC * (70 - (8 - o)) for o in range(0, 9))
    c3 = {sp: 8 * mprod(sp) + 70 * oC_two(sp, 12) for sp in splits3(12) if len(sp) > 1}
    return max(c1, max(c2.values()), max(c3.values())), (c1, c2, c3)
# ten elements by 3-split: o = N1's Theorem 5 (signings of 1024 outside F_0), Mz = Lemma M10 of this text
TEN_O = {(10,): 2, (9, 1): 2, (8, 2): 18, (7, 3): 38, (6, 4): 14, (5, 5): 34, (8, 1, 1): 28, (7, 2, 1): 2, (6, 3, 1): 26, (5, 4, 1): 22, (6, 2, 2): 40, (5, 3, 2): 30, (4, 4, 2): 34, (4, 3, 3): 38}
TEN_M = {(10,): 0, (9, 1): 0, (8, 2): 140, (7, 3): 28, (6, 4): 120, (5, 5): 34, (8, 1, 1): 26, (7, 2, 1): 0, (6, 3, 1): 24, (5, 4, 1): 0, (6, 2, 2): 80, (5, 3, 2): 24, (4, 4, 2): 72, (4, 3, 3): 36}
assert set(TEN_O) == set(splits3(10)) == set(TEN_M)
def P1010():
    lt = {sp: 40 * mprod(sp) + 2 * 292 + 252 * TEN_O[sp] for sp in TEN_O if len(sp) > 1}       # j_C < j_K (C the class that splits first)
    eq = {}
    for s1 in TEN_O:
        for s2 in TEN_O:
            if len(s1) == 1 or len(s2) == 1: continue
            o1, m1, o2, m2 = TEN_O[s1], TEN_M[s1], TEN_O[s2], TEN_M[s2]
            eq[(s1, s2)] = o1 * o2 + o1 * m2 + o2 * m1 + 2 * (252 - m2) + 2 * (252 - m1)
    inf = 2 * 292 + 40 * 252                                      # one class has 3-split (10): its O lies in N'
    return max(max(lt.values()), max(eq.values()), inf), (lt, eq, inf)
def crude_triples():
    """Remark C: (8,8,6) with T20's P88' (752); (10,6,6) with T20's P106' (928); (12,6,4), (10,8,4) with T20's P126, P108"""
    return {(8, 8, 6): 752 * b[6] + 70 * 70 * O[6], (10, 6, 6): 928 * b[6] + 252 * 20 * O[6], (12, 6, 4): 6 * 3704, (10, 8, 4): 6 * 3504}

TARGET = 836930 - comb(22, 11)
LEMMA_III = {}
def rows22():
    l193 = L193()[1]; l175 = L175()[0]; l157 = L157()[0]; p146 = P146()[0]; p128 = P128()[0]; p1010 = P1010()[0]; ct = crude_triples()
    lem = {(19, 3): (l193, 'Lemma L193'), (17, 5): (l175, 'Lemma L175'), (15, 7): (l157, 'Lemma L157'),
           (14, 6, 2): (2 * p146, 'Lemma P146'), (12, 8, 2): (2 * p128, 'Lemma P128'), (10, 10, 2): (2 * p1010, 'Lemma P1010'),
           (12, 6, 4): (ct[(12, 6, 4)], "T20's Lemma P126"), (10, 8, 4): (ct[(10, 8, 4)], "T20's Lemma P108"),
           (8, 8, 6): (ct[(8, 8, 6)], "Remark C, T20's Lemma P88'"), (10, 6, 6): (ct[(10, 6, 6)], "Remark C, T20's Lemma P106'")}
    out = []
    for sp in splits(22):
        E, S, III, n = row(sp, 22)
        first = E + S + III + n
        if sp in lem:
            assert lem[sp][0] <= III, (sp, lem[sp][0], III)
            III2, why = lem[sp]
        else: III2, why = III, ''
        out.append((sp, E, S, III, III2, n, first, E + S + III2 + n, why))
    return out

if __name__ == '__main__':
    printed20 = {(20,): 2178, (19, 1): 2178, (18, 2): 20146, (17, 3): 36966, (16, 4): 16266, (15, 5): 38600, (14, 6): 22550, (13, 7): 31118,
                 (12, 8): 21582, (11, 9): 27942, (10, 10): 23938, (18, 1, 1): 18846, (17, 2, 1): 2178, (16, 3, 1): 15522, (16, 2, 2): 35538,
                 (15, 4, 1): 15184, (15, 3, 2): 24702, (14, 5, 1): 14198, (14, 4, 2): 34386, (14, 3, 3): 24842, (13, 6, 1): 16042,
                 (13, 5, 2): 23342, (13, 4, 3): 27766, (12, 7, 1): 13728, (12, 6, 2): 37090, (12, 5, 3): 25902, (12, 4, 4): 34872,
                 (11, 8, 1): 14294, (11, 7, 2): 21332, (11, 6, 3): 25368, (11, 5, 4): 28510, (10, 9, 1): 13862, (10, 8, 2): 37050,
                 (10, 7, 3): 25370, (10, 6, 4): 38006, (10, 5, 5): 29552, (9, 9, 2): 20486, (9, 8, 3): 24494, (9, 7, 4): 29526,
                 (9, 6, 5): 28270, (8, 8, 4): 37058, (8, 7, 5): 28320, (8, 6, 6): 40012, (7, 7, 6): 32586}
    assert set(printed20) == set(splits(20)) and len(splits(20)) == 44
    for sp in splits(20): assert sum(row(sp, 20, sharper=False)) == printed20[sp], sp
    print("twenty: the 44 first numbers of T20's printed table are reproduced (asserted)")
    assert len(splits(22)) == 52 and TARGET == 131498
    i193, l193, c193 = L193(); print('L193: (i) %d; (ii) max%s = %d' % (i193, c193, l193)); assert (i193, l193) == (17212, 114692)
    l175, c175 = L175(); print('L175: %d; cases %s' % (l175, c175)); assert l175 == 100960
    l157, c157 = L157(); print('L157: %d; (j_K < j_C, j_K = j_C, j_K > j_C) by the 3-split of the seven: %s' % (l157, c157)); assert l157 == 97296
    l157b, c157b = L157(2796); print("L157 given T15's column II (2796): %d; %s" % (l157b, c157b)); assert l157b == 88888
    p146, (a1, a2, a3) = P146(); print('P146: %d; O_K empty %d; j_K <= j_C %d; j_K > j_C by the 3-split of C: %s' % (p146, a1, a2, sorted(a3.items(), key=lambda kv: -kv[1])[:8])); assert p146 == 14616
    p128, (a1, a2, a3) = P128(); print('P128: %d; O_K empty %d; j_K <= j_C by the 3-split of K: %s; j_K > j_C by the 3-split of C: %s' % (p128, a1, sorted(a2.items(), key=lambda kv: -kv[1]), sorted(a3.items(), key=lambda kv: -kv[1])[:8])); assert p128 == 13276
    p1010, (lt, eq, inf) = P1010(); print('P1010: %d; j_C < j_K by the 3-split of C: %s; j_C = j_K, the largest: %s; a class without a split: %d' % (p1010, sorted(lt.items(), key=lambda kv: -kv[1])[:6], sorted(eq.items(), key=lambda kv: -kv[1])[:4], inf)); assert p1010 == 14184
    print('crude triples (Remark C): %s' % crude_triples())
    R = rows22(); opn = []; ncl = 0; ncl_rules = 0
    print("| 3-split | equal sums | II other | III | N' | row | row + 705432 | |"); print('|---|---|---|---|---|---|---|---|')
    for sp, E, S, III, III2, n, first, tot, why in R:
        st = 'closed (%d to spare)' % (TARGET - tot) if tot <= TARGET else '**open** (%d above)' % (tot - TARGET)
        ncl += tot <= TARGET; ncl_rules += first <= TARGET
        if tot > TARGET: opn.append((tot, sp))
        dag = '%d; %d †' % (III, III2) if why else '%d' % III
        rw = '%d; %d †' % (first, tot) if why else '%d' % tot
        print('| %s | %d | %d | %s | %d | %s | %d | %s%s |' % (str(sp).replace(' ', '').replace(',)', ')'), E, S, dag, n, rw, tot + comb(22, 11), st, '; † ' + why if why else ''))
    print('52 first splits; by the Rules alone %d closed; with the lemmas %d closed, %d open: %s' % (ncl_rules, ncl, len(opn), ', '.join('%s: %d' % (str(sp).replace(' ', ''), t) for t, sp in sorted(opn, reverse=True))))
    print('upper end: %d + %d = %d of %d' % (comb(22, 11), max(opn)[0], comb(22, 11) + max(opn)[0], 2 ** 22))
    assert ncl_rules == 40 and ncl == 46 and len(opn) == 6
    diff = [(sp, row(sp, 22, sharper=False)[1], row(sp, 22)[1]) for sp in splits(22) if row(sp, 22, sharper=False)[1] != row(sp, 22)[1]]
    print("R4': the rows in which (R4') lowers the column 'II other' of (R4): %s" % ', '.join('%s: %d for %d' % (str(sp).replace(' ', ''), c, a) for sp, a, c in diff))
    # the planner's printed table (round22/plan/table22.out), by the Rules alone: every row equal?
    import re
    pl = {}
    for line in open('../plan/table22.out'):
        mm = re.match(r"\| \(([0-9,]+)\) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \|", line)
        if mm: pl[tuple(int(x) for x in mm.group(1).split(',') if x)] = tuple(int(mm.group(k)) for k in range(2, 7))
    nd = sum(1 for sp, E, S, III, III2, n, first, tot, why in R if pl.get(sp) != (E, S, III, n, first))
    print("the planner's printed table by the Rules alone: %d rows read, %d differ from mine" % (len(pl), nd)); assert len(pl) == 52 and nd == 0
    # the hand check of (16,4,2)
    E = 2 * comb(16, 9) * comb(4, 3) * comb(2, 2); S = NP[18] * M(4); III = O[16] * 6 * 2
    print('(16,4,2) by hand: E = 2*C(16,9)*C(4,3)*C(2,2) = %d; S\' <= NP(18)*M(4) = %d; III <= O(16)*6*2 = %d; with 8206: %d (%d to spare)' % (E, S, III, E + S + III + 8206, TARGET - E - S - III - 8206))
    assert (E, S, III) == row((16, 4, 2), 22)[:3] and E + S + III + 8206 == 131166
