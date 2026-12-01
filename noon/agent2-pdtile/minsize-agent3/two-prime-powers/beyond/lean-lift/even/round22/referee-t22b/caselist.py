# Referee's own case lists for Lemmas L193, L175, S7, L157, written from the text of the proofs (not from tables22.py),
# and the sharper numbers of part E.  Pure arithmetic.
from math import comb
from itertools import combinations_with_replacement

b = [0, 0, 2, 2, 6, 8, 22, 28, 78, 96, 292, 344, 1078, 1260, 4046, 4654, 15218, 17394, 57604, 65526]


def splits(r):
    out = [(r,)]
    for a in range(r - 1, 0, -1):
        c = r - a
        if a >= c: out.append((a, c))
    for a in range(r, 0, -1):
        for c in range(a, 0, -1):
            e = r - a - c
            if 0 < e <= c: out.append((a, c, e))
    return out


def m(s):
    if len(s) == 1: return 0
    p = 1
    for c in s: p *= b[c]
    return p


assert len(splits(7)) == 8 and len(splits(15)) == 27 and len(splits(17)) == 33 and len(splits(19)) == 40 and len(splits(5)) == 5
print("3-splits of 7:", splits(7))
# the largest products
for r, main in ((15, (13, 1, 1)), (17, (15, 1, 1)), (19, (17, 1, 1))):
    lst = sorted(((m(s), s) for s in splits(r)), reverse=True)
    print("m(C) for %d elements: largest" % r, lst[:4], "; at the main split:", m(main))
print()
# ---- L193
i193 = 16668 + 544
print("L193 (i):", i193, " (ii): max(65526 + %d, 2*57346) = max(%d, %d) = %d ; row %d ; with 705432: %d" % (
    i193, 65526 + i193, 2 * 57346, max(65526 + i193, 2 * 57346), max(65526 + i193, 2 * 57346) + 8206,
    max(65526 + i193, 2 * 57346) + 8206 + 705432))
# ---- L175
mC17 = max(m(s) for s in splits(17) if s != (15, 1, 1))
c175 = {
    "(3,1,1) jK<jC": 8 * 4448,
    "(3,1,1) jK=jC, C (15,1,1)": 2 * 4448 + 3 * 2 * comb(15, 8) + 6 * 136,
    "(3,1,1) jK=jC, C other": 2 * 4448 + 6 * 15344,
    "(3,1,1) jK>jC": 2 * 17394 + 6 * mC17,
    "(3,2) jK>=jC": 2 * 17394 + 4 * mC17,
    "(3,2) jK<jC": 2 * 4448 + 4 * 17394,
    "other 3-split of the five": 2 * 17394,
}
print("L175: 2*C(15,8) =", 2 * comb(15, 8), "; m(C) <=", mC17, "; 3*12870 + 6*136 =", 3 * 12870 + 6 * 136)
for k, v in c175.items(): print("   ", k, v)
print("   L175:", max(c175.values()), "; row", max(c175.values()) + 8206, "; with 705432:", max(c175.values()) + 8206 + 705432)
# ---- S7
ii = {(7,): 0, (6, 1): 0, (5, 2): 4, (4, 3): 0, (5, 1, 1): 2 * comb(5, 3), (4, 2, 1): 0, (3, 3, 1): 2 * 3 * 3, (3, 2, 2): 2}
iii = {(7,): 0, (6, 1): 0, (5, 2): b[5] * b[2], (4, 3): b[4] * b[3], (5, 1, 1): 0, (4, 2, 1): 0, (3, 3, 1): 0, (3, 2, 2): b[3] * b[2] * b[2]}
print("S7: ii", ii); print("S7: iii", iii)
# ---- L157
mC15 = max(m(s) for s in splits(15))
II13 = 2 * comb(13, 7) + 34
print("L157: m(C) <=", mC15, "; (13,1,1): 2*C(13,7) =", 2 * comb(13, 7), ", II(C) <=", II13)
for IIC, label in ((4384, "statements alone (4384)"), (2796, "given T15's column II (2796)")):
    tab = {}
    for s in splits(7):
        lt = iii[s] * 4654 + (28 - iii[s]) * 1202
        gt = 8 * 4654 + (ii[s] + iii[s]) * mC15
        # equal levels: C not (13,1,1) and C = (13,1,1)
        eq_other = 8 * 1202 + ii[s] * IIC + iii[s] * mC15
        if s == (5, 1, 1): eq_main = 8 * 1202 + 10 * 3432 + 20 * 34
        elif s == (3, 3, 1): eq_main = 8 * 1202 + 9 * 3432 + 18 * 34
        else: eq_main = 8 * 1202 + ii[s] * II13
        eq_text = 8 * 1202 + ii[s] * max(IIC, II13 if s not in ((5, 1, 1), (3, 3, 1)) else 0) + iii[s] * mC15  # the text's mixed form
        tab[s] = (lt, max(eq_other, eq_main), gt, eq_text, eq_main)
    print("  ", label)
    for s in splits(7): print("     ", s, "jK<jC %6d   jK=jC %6d (the text's form %6d; C = (13,1,1): %6d)   jK>jC %6d" % (tab[s][0], tab[s][1], tab[s][3], tab[s][4], tab[s][2]))
    print("      largest:", max(max(t[0], t[1], t[2]) for t in tab.values()), " with the text's mixed form:", max(max(t[0], t[3], t[2]) for t in tab.values()))
print("   rows: 97296 + 8206 =", 97296 + 8206, "; + 705432 =", 97296 + 8206 + 705432)
print()
# ---- part E (the referee's, unrefereed)
print("E1  L157, case jK<jC with |bad(K) not in III(K)| <= |N(K) u II(K)| <= 8 + ii (8 for (5,2), where II lies in N):")
e1 = {}
for s in splits(7):
    oth = min(28 - iii[s], 8 + (0 if s == (5, 2) else ii[s]))
    e1[s] = iii[s] * 4654 + oth * 1202
    print("     ", s, e1[s])
print("    case at most", max(e1.values()), "; second form of L157 then max(%d, 87632, 65536) =" % max(e1.values()), max(max(e1.values()), 87632, 65536))
print("E2  L193 by the level of the three: jT<jC: 2*16668 =", 2 * 16668, "; jT>jC: 2*m(C) <=", 2 * max(m(s) for s in splits(19)),
      "; jT=jC, C (17,1,1): 48620 + 2*544 =", 2 * comb(17, 9) + 2 * 544, "; jT=jC, C other: 2*57346 =", 2 * 57346,
      "from statements, 2*39018 =", 2 * 39018, "given the column II of the proof of T19's Lemma S19")
print("    so, given that column:", max(2 * 16668, 2 * max(m(s) for s in splits(19)), 2 * comb(17, 9) + 2 * 544, 2 * 39018), "; row", max(2 * 16668, 2 * max(m(s) for s in splits(19)), 2 * comb(17, 9) + 2 * 544, 2 * 39018) + 8206)
print("E3  L175 given the column II of the proof of T17's Lemma S17 (largest 10398, at (13,3,1)): equal levels",
      2 * 4448 + 6 * 10398, "; the lemma:", max(v for k, v in c175.items() if "C other" not in k), "or", 2 * 4448 + 6 * 10398, "->",
      max(max(v for k, v in c175.items() if "C other" not in k), 2 * 4448 + 6 * 10398))
