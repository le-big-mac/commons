"""P24: the case lists of Lemmas P166, P148, P1210 (and of Lemma M12 for the equal levels), evaluated.
Nothing here is a proof: the program evaluates the case lists that part 2 of result.md proves and asserts the numbers
that the text prints.  The numbers by 3-split of sixteen, fourteen and twelve elements are READ from the tables of
T16's Theorem A16, T14's Theorem A14 and T12's Theorem A in their final texts (the fourth column, its first number),
not typed; the numbers for ten are N1's Theorem 5 (typed from its statement, in 512ths there) and T22's Lemma M10 (b)
(typed from its statement); those for eight and six are T16's Lemma S8 and T18's Lemma K6 (typed from the statements).
usage: lists24p.py"""
import re, sys
from math import comb
EVEN = '/home/agent3/lean/lift-check/even/'
def Z(r): return comb(r, r // 2) if r % 2 == 0 else 0
b = {1: 0, 2: 2, 3: 2, 4: 6, 5: 8, 6: 22, 7: 28, 8: 78, 9: 96, 10: 292, 11: 344, 12: 1078, 13: 1260, 14: 4046, 15: 4654, 16: 15218}
O = {r: b[r] - Z(r) for r in b}
NP = {10: 2, 12: 8, 14: 34, 16: 136}
def parts(m, k, mx=None):
    mx = m if mx is None else mx
    if k == 1:
        if 1 <= m <= mx: yield (m,)
        return
    for a in range(min(m - k + 1, mx), 0, -1):
        for rest in parts(m - a, k - 1, a): yield (a,) + rest
def splits3(m): return [sp for k in (1, 2, 3) for sp in parts(m, k)]
def read_table(path, first, last, m):
    """the fourth column (first number of the cell) of the table by 3-split in lines first..last of the text"""
    out = {}
    with open(path, encoding='utf-8') as f: lines = f.read().split('\n')
    for ln in lines[first - 1:last]:
        cells = [c.strip() for c in ln.strip().strip('|').split('|')]
        mm = re.fullmatch(r'\(([0-9, ]+)\)', cells[0])
        if not mm: continue
        sp = tuple(int(x) for x in mm.group(1).split(','))
        num = re.match(r'\**([0-9]+)', cells[3]); assert num, ln
        assert sum(sp) == m and sp not in out; out[sp] = int(num.group(1))
    assert sorted(out) == sorted(splits3(m)), (m, sorted(set(splits3(m)) ^ set(out)))
    return out
o16 = read_table(EVEN + 'seventeen/t16/result.final.md', 54, 86, 16)
o14 = read_table(EVEN + 'fifteen/t14/result.final.md', 43, 69, 14)
o12 = read_table(EVEN + 'twelve/t12/result.final.md', 139, 160, 12)
assert max(o16.values()) == O[16] == 2348 and max(o14.values()) == O[14] == 614 and max(o12.values()) == O[12] == 154
assert len(o16) == 30 and len(o14) == 24 and len(o12) == 19
# ten elements: N1's Theorem 5 (signings of 1024 outside F_0) and T22's Lemma M10 (b) (signings of sum 0 bad from the split level on)
o10 = {(10,): 2, (9, 1): 2, (8, 2): 18, (7, 3): 38, (6, 4): 14, (5, 5): 34, (8, 1, 1): 28, (7, 2, 1): 2, (6, 3, 1): 26, (5, 4, 1): 22,
       (6, 2, 2): 40, (5, 3, 2): 30, (4, 4, 2): 34, (4, 3, 3): 38}
M10 = {(10,): 0, (9, 1): 0, (8, 2): 140, (7, 3): 28, (6, 4): 120, (5, 5): 34, (8, 1, 1): 26, (7, 2, 1): 0, (6, 3, 1): 24, (5, 4, 1): 0,
       (6, 2, 2): 80, (5, 3, 2): 24, (4, 4, 2): 72, (4, 3, 3): 36}
M10p = dict(M10); M10p.update({(7, 3): 20, (5, 5): 20, (5, 3, 2): 12})          # T22's Lemma M10' (added there after the reports); not used for the lemma's number
assert sorted(o10) == sorted(splits3(10)) == sorted(M10) and max(o10.values()) == O[10] == 40
# eight elements: T16's Lemma S8: (|O| at most, M at most) by 3-split; O empty for the splits not listed
S8 = {(6, 2): (4, 40), (5, 3): (8, 6), (6, 1, 1): None, (4, 3, 1): (6, 0), (4, 2, 2): (8, 24), (3, 3, 2): (6, 4)}      # (6,1,1): |O| + M <= 8
# six elements: T18's Lemma K6: (|O| at most, |Z>=| at most) by 3-split
K6 = {(6,): (0, 0), (5, 1): (0, 0), (3, 2, 1): (0, 0), (4, 2): (0, 12), (3, 3): (2, 2), (4, 1, 1): (2, 0), (2, 2, 2): (2, 8)}
assert sorted(K6) == sorted(splits3(6))
def mprod(sp):
    if len(sp) == 1: return 0
    p = 1
    for r in sp: p *= b[r]
    return p
def tIII(sp, o):
    """a bound for |III(C)| by the 3-split: the product of the numbers b of the classes ((P3); 0 with a class of one element or without a split); the argument o is not used"""
    m = mprod(sp)
    return m
# ---------------- Lemma M12: the signings of sum 0 of twelve elements that are bad from the split level on
M12 = {(12,): 0, (11, 1): 0, (10, 2): 504, (9, 3): 96, (8, 4): 420, (7, 5): 112, (6, 6): 402, (10, 1, 1): 92, (9, 2, 1): 0, (8, 3, 1): 78,
       (8, 2, 2): 282, (7, 4, 1): 0, (7, 3, 2): 42, (6, 5, 1): 80, (6, 4, 2): 240, (6, 3, 3): 120, (5, 5, 2): 96, (5, 4, 3): 128, (4, 4, 4): 216}
assert sorted(M12) == sorted(splits3(12))
# ---------------- P166
def P166():
    c1 = 20 * O[16]
    c2 = 2 * b[16] + 8 * O[16] + 12 * NP[16]
    c3 = {sp: 2 * tIII(sp, o16) + 20 * o16[sp] for sp in o16}
    return max(c1, c2, max(c3.values())), (c1, c2, c3)
def P148():
    c1 = 70 * O[14]
    c2 = {}
    for sp, v in S8.items():
        if v is None: c2[sp] = max(oo * b[14] + O[14] * (8 - oo) + NP[14] * (70 - (8 - oo)) for oo in range(1, 9))
        else: c2[sp] = v[0] * b[14] + O[14] * v[1] + NP[14] * (70 - v[1])
    c3 = {sp: 8 * tIII(sp, o14) + 70 * o14[sp] for sp in o14}
    return max(c1, max(c2.values()), max(c3.values())), (c1, c2, c3)
def P1210():
    # (i) the class of twelve splits first
    lt = {}
    for sp in o12:
        t = tIII(sp, o12); assert t <= b[12]
        lt[sp] = O[10] * t + NP[10] * (b[12] - t) + Z(10) * o12[sp]
    # (ii) the class of ten splits first or at the same level (or neither splits): by the 3-split of the class of ten
    ge = {sp: b[12] * o10[sp] + (O[12] - NP[12]) * M10[sp] + NP[12] * Z(10) for sp in o10}
    # (iii) equal finite levels, with Lemma M12: (a) + (b) + (c); the lemma's number does not need it
    eq = {}
    for sC in o12:
        if len(sC) == 1: continue
        for sK in o10:
            if len(sK) == 1: continue
            oC, oK = o12[sC], o10[sK]; y = min(NP[12], oC); x = min(NP[10], oK)
            a = oC * oK
            bb = (oC - y) * M10[sK] + y * Z(10)
            c = (oK - x) * M12[sC] + x * Z(12)
            eq[(sC, sK)] = min(a + bb + c, ge[sK])
    return max(max(lt.values()), max(ge.values())), (lt, ge, eq)
def P1210_top(sC=None):
    """Remark 9: K = (6,2,2) and j_K < j_C: type A at most 30 (924 + y) + 10 (924 + o_C); type B at most (o_C - y) 80 + 252 y"""
    oC = O[12] if sC is None else o12[sC]; y = min(NP[12], oC)
    return 30 * (Z(12) + y) + 10 * (Z(12) + oC) + (oC - y) * M10[(6, 2, 2)] + y * Z(10)
def o_R2(r):
    """T22's way: |O_C| <= O(r), and <= NP(r) + (R2) for a 3-split with two classes of even sizes; no table"""
    out = {}
    for sp in splits3(r):
        out[sp] = O[r]
        if len(sp) == 2 and sp[0] % 2 == 0: out[sp] = min(O[r], NP[r] + b[sp[0]] * b[sp[1]] - Z(sp[0]) * Z(sp[1]))
    return out
def without_tables():
    global o16, o14, o12
    keep = (o16, o14, o12); o16, o14, o12 = o_R2(16), o_R2(14), o_R2(12)
    try: return P166()[0], P148()[0], P1210()[0]
    finally: o16, o14, o12 = keep
if __name__ == '__main__':
    def top(d, k=8): return ', '.join('%s: %d' % (sp, v) for sp, v in sorted(d.items(), key=lambda t: -t[1])[:k])
    n166, (c1, c2, c3) = P166()
    print('P166: O_K empty: %d; O_K not empty, j_K <= j_C: %d; O_K not empty, j_K > j_C, by the 3-split of C: %s' % (c1, c2, top(c3, 30)))
    print('P166: the largest number: %d (asked: 58473)' % n166); assert n166 == 55384 and c1 == 46960 and c2 == 50852 and c3[(12, 2, 2)] == 55384
    n148, (c1, c2, c3) = P148()
    print('P148: O_K empty: %d; O_K not empty, j_K <= j_C, by the 3-split of K: %s; j_K > j_C, by the 3-split of C: %s' % (c1, top(c2), top(c3, 24)))
    print('P148: the largest number: %d (asked: 59085)' % n148); assert n148 == 52324 and c1 == 42980 and c2[(4, 2, 2)] == 48668 and c3[(10, 2, 2)] == 52324
    n1210, (lt, ge, eq) = P1210()
    print('P1210: j_C < j_K, by the 3-split of C: %s' % top(lt, 19))
    print('P1210: j_K <= j_C, by the 3-split of K: %s' % top(ge, 14))
    print('P1210: equal finite levels with Lemma M12, the largest: %s' % top(eq, 6))
    print('P1210: the largest number: %d (asked: 61145); with equal finite levels at most %d' % (n1210, max(eq.values())))
    assert n1210 == 56816 and lt[(8, 2, 2)] == 52820 and max(eq.values()) == 33416 and ge[(6, 2, 2)] == 56816
    # the rows
    def Eq(x, y, z): return sum(comb(x, (x + s) // 2) * comb(y, (y + s) // 2) * comb(z, (z + s) // 2) for s in (-2, 2))
    NPu = {8: 0, 10: 2, 12: 8, 14: 34, 16: 136, 18: 544, 20: 2178, 22: 8206}
    def S_R4p(x, y, z):
        def t(a, c, d): return NPu[a + c] * NPu[a + d] // 2
        def u(a, c, d): return min(t(a, c, d), NPu[a + c] * comb(d, d // 2), NPu[a + d] * comb(c, c // 2))
        tX, tY, tZ = t(x, y, z), t(y, x, z), t(z, x, y); uX, uY, uZ = u(x, y, z), u(y, x, z), u(z, x, y)
        return min(tX + tY + tZ, uX + uY + uZ + min(tX, tY, tZ), tX + uY + uZ, tY + uX + uZ, tZ + uX + uY)
    for (x, y, z), pairs, asked, wantE, wantS in (((16, 6, 2), n166, 58473, 343200, 10880), ((14, 8, 2), n148, 59085, 336336, 16520), ((12, 10, 2), n1210, 61145, 332640, 16096)):
        E, S = Eq(x, y, z), S_R4p(x, y, z); assert (E, S) == (wantE, wantS)
        for NPB, word in ((30928, 'N24'), (17440, 'B not heavy (H24)')):
            tot = E + S + 2 * pairs + NPB
            print('row %s: E %d + S\' %d + III 2*%d + N\' %d (%s) = %d; 501954 - that = %d; the row allows %d pairs' % ((x, y, z), E, S, pairs, NPB, word, tot, 501954 - tot, (501954 - E - S - NPB) // 2))
            assert tot <= 501954
        assert (501954 - E - S - 30928) // 2 == asked
    r9 = max(max(lt.values()), max(v for sp, v in ge.items() if sp != (6, 2, 2)), P1210_top())
    print('Remark 9: K = (6,2,2), j_K < j_C: at most %d; Lemma P1210 can then read %d' % (P1210_top(), r9)); assert P1210_top() == 52436 and r9 == 52820 and all(P1210_top(sp) <= 52436 for sp in o12)
    for (x, y, z), q in (((12, 10, 2), r9),): print('   the row (12,10,2) then: %d' % (Eq(x, y, z) + S_R4p(x, y, z) + 2 * q + 30928))
    w = without_tables(); print('Remark 8: without the tables (O(r) for every 3-split, NP(r) + (R2) for two classes of even sizes): %d, %d, %d; the rows then: %s' % (w + ([Eq(x, y, z) + S_R4p(x, y, z) + 2 * q + 30928 for (x, y, z), q in zip(((16, 6, 2), (14, 8, 2), (12, 10, 2)), w)],)))
    assert w == (55584, 52324, 56816) and P166()[0] == 55384
    for r, o in ((16, o16), (14, o14), (12, o12)):
        for sp in o:
            if len(sp) == 2 and sp[0] % 2 == 0: assert o[sp] <= o_R2(r)[sp] + (4 if (r, sp) == (12, (10, 2)) else 0), (sp, o[sp], o_R2(r)[sp])
    print('all assertions of lists24p.py passed')
