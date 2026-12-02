# Second look: every sum of Theorem R1266+ (Statement 9), of Lemma S1266 (b') and of Lemma S1266+ (d), list by list,
# from the lemmas' numbers; the bound for two large unions by list from the enumeration of the triples of vectors.
from math import comb
E = sum(comb(12, (12 + s) // 2) * comb(6, (6 + s) // 2) ** 2 for s in range(-6, 7, 2) if s); III = 64096; MAIN = 501954
assert E == 392480
NL = {(4,4,4,4,2): (544, 32), (6,4,4,2,2): (512, 32), (6,6,2,2,2): (482, 32), (8,4,2,2,2): (480, 32), (10,2,2,2,2): (484, 64)}
NB = {(6,6,4,4,4): 30928, (8,4,4,4,4): 30784, (10,4,4,4,2): 29800, (6,6,6,4,2): 29056, (8,6,4,4,2): 28936,
      (12,4,4,2,2): 28552, (10,6,4,2,2): 28216, (14,4,2,2,2): 27616, (16,2,2,2,2): 26984, (8,6,6,2,2): 27256,
      (8,8,4,2,2): 27144, (12,6,2,2,2): 27096, (10,8,2,2,2): 26696}
OLD = dict(NB); OLD.update({(12,4,4,2,2): 28584, (14,4,2,2,2): 27904, (16,2,2,2,2): 27368, (12,6,2,2,2): 27126})
TOPN = {(6,6,4,4,4): 360, (8,4,4,4,4): 288}
def comps(n, k):
    if k == 1:
        yield (n,); return
    for a in range(n + 1):
        for r in comps(n - a, k - 1): yield (a,) + r
def p(k, s): return 0 if (abs(s) > k or (k + s) % 2) else comb(k, (k + s) // 2)
both = {}; onefeas = {}
C6 = list(comps(6, 5))
key = lambda v: tuple(sorted(v, reverse=True))
for kX in comps(12, 5):
    lst = [(kY, key(tuple(a + b for a, b in zip(kX, kY)))) for kY in C6]
    for kY, lY in lst:
        for kZ, lZ in lst:
            s = key(tuple(a + b + c for a, b, c in zip(kX, kY, kZ)))
            if s not in NB: continue
            if lY in NL and lZ in NL:
                ff = 0
                for u in (1, -1):
                    t = 1
                    for c in range(5): t *= sum(p(kX[c], v) * p(kY[c], v - 2 * u) * p(kZ[c], v - 2 * u) for v in range(-12, 13))
                    ff += t
                b = ff + 20 * (NL[lY][1] + NL[lZ][1]) + 4 * (NL[lY][0] + NL[lZ][0])
                both[s] = max(both.get(s, 0), b)
            elif lY in NL:          # exactly one union large, with the list lY: which lists L occur under s
                onefeas.setdefault(s, set()).add(lY)
rows = []
print("list s | two large unions (c) | one large, by its list L: 24 n + 4 n_L (lists L that occur) | none large 28 n | largest |S'| | NB(s) | sum")
allc = []
for s in NB:
    n = TOPN.get(s, 456)
    one = {L: 24 * n + 4 * NL[L][0] for L in NL}
    occ = onefeas.get(s, set())
    S = max(both[s], max(one.values()), 28 * n)
    rows.append((s, S, E + III + S + NB[s]))
    for L in NL: allc.append((E + III + one[L] + NB[s], s, 'one large ' + str(L), L in occ))
    allc.append((E + III + both[s] + NB[s], s, 'two large', True)); allc.append((E + III + 28 * n + NB[s], s, 'none large', True))
    print("%-16s %6d | %s | %6d | %6d | %6d | %7d" % (s, both[s], ", ".join("%s%s %d" % (str(L).replace(' ', ''), '' if L in occ else ' (does not occur)', one[L]) for L in NL), 28 * n, S, NB[s], E + III + S + NB[s]))
d = {s: t for s, S, t in rows}
assert d[(6,6,4,4,4)] == 498320 == E + III + 10816 + 30928 and d[(8,4,4,4,4)] == 496448 == E + III + 9088 + 30784
assert d[(10,4,4,4,2)] == 499496 == E + III + 13120 + 29800 == max(d.values())
assert 24 * 360 + 4 * 544 == 10816 == 20 * 360 + 4 * 544 + 4 * 360 and 24 * 288 + 4 * 544 == 9088 and 28 * 360 == 10080 and 28 * 288 == 8064
assert both[(6,6,4,4,4)] == 7680 == both[(8,4,4,4,4)] and both[(10,4,4,4,2)] == 9344
assert [24 * 456 + 4 * NL[L][0] for L in NL] == [13120, 12992, 12872, 12864, 12880] and 28 * 456 == 12768
assert E + III + 13120 + 17440 == 487136 < 499496 and E + III + 13120 + 24868 < 499496
assert 2704156 + 499496 == 3203652 and MAIN - 499496 == 2458 and comb(24, 12) == 2704156
allc.sort(reverse=True)
print("the largest sums by list and case:"); [print("   ", c) for c in allc[:6]]
assert allc[0][:3] == (499496, (10,4,4,4,2), 'one large (4, 4, 4, 4, 2)')
assert allc[1][0] == 499368, allc[1]
# without Lemma S1266+ (Theorem R1266 with (b')): 500624 and 500496
alt = []
for s in NB:
    for L in NL: alt.append((E + III + 24 * 456 + 4 * NL[L][0] + NB[s], s, L))
    alt.append((E + III + both[s] + NB[s], s, 'two')); alt.append((E + III + 28 * 456 + NB[s], s, 'none'))
alt.sort(reverse=True); assert alt[0][0] == 500624 and alt[1][0] == 500496, alt[:3]
# with N24's four numbers without its two propositions: the three sums and 499368 do not move
d2 = {}
for s in OLD:
    n = TOPN.get(s, 456); d2[s] = E + III + max(both[s], 24 * n + 4 * 544, 28 * n) + OLD[s]
assert max(d2.values()) == 499496 and sorted(d2.values())[-2] < 499368
print("ASSERTED: 498320, 496448, 499496 (the largest, at (10,4,4,4,2) with one union (4,4,4,4,2) and the other not large), 499368 for every other case, 3203652, 2458; 10816, 9088, 10080, 8064; 12768, 13120, 12992, 12872, 12864, 12880; 500624 and 500496 without the added lemma; nothing moves with N24's older four numbers")
