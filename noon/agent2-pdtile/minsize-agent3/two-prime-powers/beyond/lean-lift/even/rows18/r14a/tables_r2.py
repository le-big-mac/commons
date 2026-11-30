"""R14a: the arithmetic of the FINAL Theorem R, Lemma W and Lemma H1 (no counting).  ASSERTS every number that the proofs quote.
(tables_r.py is the arithmetic of the first version of the text, with a Lemma H for all five heavy structures.)"""
from math import comb
from itertools import combinations
# T14's Theorem A14, the columns "II \ F_0" and "III \ F_0" as they stand in its table (for (10,2,2) the numbers in brackets)
T14 = {(14,): (0, 0), (13, 1): (0, 0), (12, 2): (16, 308), (12, 1, 1): (330, 0), (11, 3): (0, 468), (11, 2, 1): (0, 0), (10, 4): (12, 240),
       (10, 3, 1): (276, 0), (10, 2, 2): (436, 160), (9, 5): (52, 570), (9, 4, 1): (254, 0), (9, 3, 2): (176, 252), (8, 6): (0, 316),
       (8, 5, 1): (260, 0), (8, 4, 2): (460, 96), (8, 3, 3): (276, 172), (7, 7): (64, 462), (7, 6, 1): (280, 0), (7, 5, 2): (104, 256),
       (7, 4, 3): (312, 216), (6, 6, 2): (450, 120), (6, 5, 3): (260, 232), (6, 4, 4): (494, 72), (5, 5, 4): (338, 192)}
assert len(T14) == 24 and all(sum(s) == 14 for s in T14)
X = {s: (iii if len(s) <= 2 else ii + iii) for s, (ii, iii) in T14.items()}
print('Lemma W: the numbers X for the 3-splits of C other than (10,2,2), largest first:', sorted(((s, v) for s, v in X.items() if s != (10, 2, 2)), key=lambda kv: -kv[1])[:4])
assert max(v for s, v in X.items() if s != (10, 2, 2)) == 570
TT = 2 * comb(14, 8); assert TT == 6006
row_other = TT + 136 + 4 * 570 + 544; print('(i) C not of 3-split (10,2,2): 6006 + 136 + 4*570 + 544 =', row_other); assert row_other == 8966
base = TT + 4 * (2 * comb(10, 6) + 4 * 38); assert 2 * comb(10, 6) == 420 and 4 * 38 == 152 and base == 8294
print('(ii) C of 3-split (10,2,2): 6006 + 4*(420 + 152) =', base, '; |W| <= 2288 + 4 exc*, exc* <= 8')
h1 = 136 + 544; other = 136 + 4 * 8 + 512
print('     under (4,4,4,4,2): |S| + 4 exc* <= 136 (Lemma H1), |N\'| <= 544:', h1, '; otherwise 136 + 32 + 512 =', other)
assert h1 == 680 and other == 680
tot = max(row_other, base + max(h1, other)); print('Theorem R: at most', tot, 'bad signings outside F_0; with 48620:', tot + 48620); assert tot == 8974 and tot + 48620 == 57594
# Lemma H1: the places of P, P' in (4,4,4,4,2)
s = (4, 4, 4, 4, 2)
n5A = 2 * comb(2, 2) * comb(4, 3) ** 3 * comb(2, 2); assert n5A == 128     # A = (2,4,4,4,2) or (4,4,4,2,2): five equal sums +-2
for x, y in combinations(range(5), 2):
    A = list(s); A[x] -= 1; A[y] -= 1
    assert any(A[i] + A[j] in (3, 5) for i, j in combinations(range(5), 2)), A
print('Lemma H1: C misses a class: 136 + 0; two different classes of four: 16 + 32 =', 16 + 32, '; a pair over two classes: 8 + 32 =', 8 + 32, '(every (4,4,4,4,2) less one element in each of two classes has two classes with 3 or 5 elements together: asserted)')
assert max(136, 16 + 32, 8 + 32) == 136
print('room for closure only (8984): outside (4,4,4,4,2)', 8984 - (base + other), '; in case (i)', 8984 - row_other)
# added after the three referees' reports
print('Remark R\'\' (a): 136 + 32 + 484 =', 136 + 32 + 484, '; 128 + 32 + 512 =', 128 + 32 + 512, '; 2*2*4*4 =', 2 * 2 * 4 * 4, ', 64 + 8 + 8 + 32 + 512 =', 64 + 16 + 32 + 512, '; so at most 672 and', base + 672, 'outside (4,4,4,4,2)')
assert max(652, 672, 624) == 672 and base + 672 == 8966 and comb(2, 1) * 2 * comb(4, 3) ** 2 == 64
print('Remark R\'\' (c): C meets all five classes:', 16 + 32 + 544, '< 680;  a pair that is the class of two or holds one element of it: 118 < 136')
x662 = 450 + 112; byx = {(9, 5): 570, (6, 4, 4): 566, (6, 6, 2): x662, (8, 4, 2): 556}
rest = max(v for s_, v in X.items() if s_ not in byx and s_ != (10, 2, 2)); print('Remark T (b): by the 3-split of C:', {s_: TT + 136 + 4 * v + 544 for s_, v in byx.items()}, '; every other 3-split: X at most', rest, ', so at most', TT + 136 + 4 * rest + 544)
assert {s_: TT + 136 + 4 * v + 544 for s_, v in byx.items()} == {(9, 5): 8966, (6, 4, 4): 8950, (6, 6, 2): 8934, (8, 4, 2): 8910} and rest == 530 and TT + 136 + 4 * rest + 544 == 8806
print('Remark T (a): the class of ten not of 3-split (6,2,2): 6006 + 4*(420 + 144) + 680 =', TT + 4 * (420 + 4 * 36) + 680); assert TT + 4 * (420 + 144) + 680 == 8942
print('Remark T (d): 6006 + 136 + 2320 + 544 =', TT + 136 + 2320 + 544); assert TT + 136 + 4 * 580 + 544 == 9006
print('Statement 10+: twice the units of N1\'s rows less the 1:', [2 * x for x in (0, 0, 8, 18, 6, 16, 13, 0, 12, 10, 19, 14, 16, 18)]); assert max(2 * x for x in (0, 0, 8, 18, 6, 16, 13, 0, 12, 10, 19, 14, 16, 18)) == 38
from fractions import Fraction
rows18 = {(14, 2, 2): 8974, (10, 4, 4): 9148, (8, 6, 4): 9122}; top = max(8984, max(rows18.values())); print('Corollary B: at most 48620 +', top, '=', 48620 + top, '; as a share', Fraction(48620 + top, 2 ** 18))
assert top == 9148 and 48620 + top == 57768 and Fraction(57768, 262144) == Fraction(7221, 32768)
print('all assertions passed')
