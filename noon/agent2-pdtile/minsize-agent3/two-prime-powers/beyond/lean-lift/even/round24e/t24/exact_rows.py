"""T24: Remark X24 and the count from below, from the definition (fast24).  ASSERTED: the best multiset of twenty-four
elements has 3206110 bad signings; reduced modulo 1925 it has |N'| = 30928 = all its bad signings outside F_0 (3-split (24));
lifted to Z_5775 with the classes (23,1) and (21,2,1) modulo 3 it has exactly 30928 bad signings outside F_0; nine times
the record of eighteen with four equal and two equal elements has first split (18,4,2), |E| = 350064 and |III \\ F_0| = 107808."""
import fast24, tlib24
REC24 = [45270, 45826, 45826, 117603, 117603, 123045, 144075, 159401, 159401, 167160, 176247, 185604, 185604, 210579, 210579, 237630, 254022, 260715, 261378, 261378, 284727, 303312, 378282, 396867]
p = fast24.pieces(REC24, 467775)
print('the best multiset on Z_467775: %d bad signings = 2704156 + E %d + the rest of II outside F_0 %d + III outside F_0 %d + N\' %d; first split %s' % (p['bad'], p['E'], p['IIrest'], p['IIIF'], p['Np'], p['split']))
assert p['bad'] == 3206110 == 2704156 + p['E'] + p['IIrest'] + p['IIIF'] + p['Np'] and p['split'] == (20, 2, 2)
B0 = sorted(x % 1925 for x in REC24); p = fast24.pieces(B0, 1925)
print('reduced modulo 1925: 3-split %s; bad outside F_0 %d; N\' %d' % (p['split'], p['bad'] - p['F0'], p['Np'])); assert p['split'] == (24,) and p['bad'] - p['F0'] == p['Np'] == 30928
for cls, want in (([0] * 23 + [1], (23, 1)), ([0] * 21 + [1, 1, 2], (21, 2, 1))):
    B = [tlib24.crt([(3, c), (1925, x)]) for c, x in zip(cls, B0)]; p = fast24.pieces(B, 5775)
    print('on Z_5775 with the classes %s modulo 3: 3-split %s; bad outside F_0 %d; N\' %d; II %d; III %d' % (want, p['split'], p['bad'] - p['F0'], p['Np'], p['II'], p['III']))
    assert p['split'] == want and p['bad'] - p['F0'] == p['Np'] == 30928 and p['III'] == 0 and p['IIoutN'] == 0
A0 = [558, 558, 646, 646, 1355, 1355, 1463, 1463, 1555, 1555, 1599, 1599, 1924, 1924, 2037, 2037, 2381, 2381]
B = [9 * a for a in A0] + [1] * 4 + [2] * 2; p = fast24.pieces(B, 25515)
print('nine times the record of eighteen (Z_2835, 57604) with four elements 1 and two elements 2, on Z_25515: first split %s; %d bad signings; the pieces (they overlap by %d): 2704156 of sum 0, E %d, the rest of II outside F_0 %d, III outside F_0 %d (outside N\' too: %d), N\' %d' % (p['split'], p['bad'], p['F0'] + p['E'] + p['IIrest'] + p['IIIF'] + p['Np'] - p['bad'], p['E'], p['IIrest'], p['IIIF'], p['IIIo'], p['Np']))       # the line changed after the reports (the first referee's R1, the second's change 7): as returned it had "=" and "+", which is false where the pieces overlap
assert p['split'] == (18, 4, 2) and p['E'] == 350064 and p['IIIF'] == 107808
# Remark L996': the family on Z_5775 (as tests24.py's fam996 builds it; this copy is the one that the trial run printed)
import numpy as np, lib24t
F = [29] * 9 + [1602] + [1954] * 9 + [2229, 3054, 3351, 5100, 5628]
p = fast24.pieces(F, 5775, want_sets=True); s = p['sets']; sizes = [len(q) for q in p['parts']]; ix = [i for i in range(3) if sizes[i] == 6][0]; iy, iz = [i for i in range(3) if i != ix]
X = [F[i] for i in p['parts'][ix]]; Y = [F[i] for i in p['parts'][iy]]; Zc = [F[i] for i in p['parts'][iz]]
IIe = 2 * int((s['II'] & (s['cs'][iy] == s['cs'][iz])).sum())
print('the family of Remark L996\' on Z_5775: first split %s; |II| = %d, of them with equal sums of the two classes of nine %d; III %d; N\' %d; all bad %d; X modulo 5: %s, modulo 7: %s; Y, Z modulo 5: %s, %s, modulo 7: %s, %s; by the least divisor: %s' % (
    p['split'], p['II'], IIe, p['III'], p['Np'], p['bad'], sorted(x % 5 for x in X), sorted(x % 7 for x in X), sorted(set(y % 5 for y in Y)), sorted(set(y % 5 for y in Zc)), sorted(set(y % 7 for y in Y)), sorted(set(y % 7 for y in Zc)), p['first']))
assert p['split'] == (9, 9, 6) and p['II'] == IIe == 141120 == 109368 + 31752 and p['first'].get(15) == 109368 and p['first'].get(21) == 31752
# Lemma L213 (ii), its count a + 2o met exactly with o > 0: C = three classes of seven modulo 27 (inside one class modulo 9), T = {1, 10, 19}, on Z_27
from math import comb
C = [0] * 7 + [9] * 7 + [18] * 7; Tt = [1, 10, 19]; p = fast24.pieces(C + Tt, 27)
a_ = 2 * comb(7, 4) ** 3; o_ = 2 * (comb(7, 5) ** 3 + comb(7, 6) ** 3 + 1)
print('Lemma L213 (ii) on Z_27, C = seven times each of 0, 9, 18 and T = {1, 10, 19}: first split %s; |III \\ F_0| = %d; a = %d (bad signings of C of sum +-3), o = %d (the others), a + 2o = %d' % (p['split'], p['IIIF'], a_, o_, a_ + 2 * o_))
pc = fast24.pieces(C, 27)
assert p['split'] == (21, 3) and pc['bad'] == a_ + o_ and p['IIIF'] == a_ + 2 * o_
# Remark L996', with 11 and 13 as well: on Z_15015 the class of six is (2,1,1,1,1) modulo 5 and six single elements modulo 7, 11, 13; the classes of nine lie in the class of the two modulo 5,
# in the seventh class modulo 7, are (5,1,1,1,1) modulo 11 and (3,1,1,1,1,1,1) modulo 13 (their single elements in classes that the class of six does not meet)
G = [tlib24.crt([(3, 0), (5, [0, 0, 1, 2, 3, 4][i]), (7, i + 1), (11, i + 1), (13, i + 1)]) for i in range(6)]
for c in (1, 2): G += [tlib24.crt([(3, c), (5, 0), (7, 0), (11, 0 if k < 5 else k + 2), (13, 0 if k < 3 else k + 4)]) for k in range(9)]
p = fast24.pieces(G, 15015, want_sets=True); s = p['sets']; sizes = [len(q) for q in p['parts']]; ix = [i for i in range(3) if sizes[i] == 6][0]; iy, iz = [i for i in range(3) if i != ix]
IIe = 2 * int((s['II'] & (s['cs'][iy] == s['cs'][iz])).sum())
print('the family with 11 and 13 on Z_15015: %s; first split %s; |II| = %d, of them with equal sums of the two classes of nine %d; III %d; N\' %d; all bad %d; by the least divisor: %s' % (sorted(G), p['split'], p['II'], IIe, p['III'], p['Np'], p['bad'], p['first']))
assert p['split'] == (9, 9, 6) and p['II'] == IIe == 109368 + 31752 + 200 + 18 and p['II'] <= 186268 and IIe <= 151452
# Lemma L195, the kind of its top case (K (3,1,1), equal split levels, C not (17,1,1)) on a built multiset: C = (13,3,3) and K = (3,1,1), both at level 2, on Z_9
C = [0] * 13 + [3] * 3 + [6] * 3; K = [1, 1, 1, 4, 7]; p = fast24.pieces(C + K, 9)
s1 = 2 * comb(13, 7) * 9; s3 = 2 * comb(13, 8)
print('Lemma L195 on Z_9, C = thirteen times 0, three times 3, three times 6, K = {1, 1, 1, 4, 7}: first split %s; |III \\ F_0| = %d = 3*%d + 6*%d (the signings of II(C) of sum +-3 with three partners, the %d of sum +-9 with six); the case allows %d' % (p['split'], p['IIIF'], s1, s3, s3, 2 * 16668 + 6 * 57346))
assert p['split'] == (19, 5) and p['IIIF'] == 3 * s1 + 6 * s3 <= 377412
# the hand numbers of "On Remark L996'" and of the proof of Lemma L996
print('by hand in part 2: 3*126*126 + 84*84 = %d; twice: %d; 2*126*126 = %d; 1202*272 = %d; 1202*126 = %d; 544*64 = %d; PP(9,9) = 96*96 - 66*66/2 = %d; 20*7038 + 2*96*96 = %d' % (3 * 126 * 126 + 84 * 84, 2 * (3 * 126 * 126 + 84 * 84), 2 * 126 * 126, 1202 * 272, 1202 * 126, 544 * 64, 96 * 96 - 66 * 66 // 2, 20 * 7038 + 2 * 96 * 96))
assert 2 * (3 * 126 * 126 + 84 * 84) == 109368 and 2 * 126 * 126 == 31752 and comb(9, 5) == 126 and comb(9, 3) == 84
# the row (18,4,2): the best multiset of pairs known, outside F_0
import r1842
p = r1842.check(r1842.BEST, 8505)
print('the best multiset of pairs known in the row (18,4,2), on Z_8505: %d bad signings, %d outside F_0; the row allows %d (Lemma R1842) and %d (Remark R1842\' (iii)); above the count: %d and %d' % (p['bad'], p['bad'] - p['F0'], 501868, 495676, 501868 - (p['bad'] - p['F0']), 495676 - (p['bad'] - p['F0'])))
assert p['bad'] == 3194388
# Remark L996' on the least modulus: Z_105 (the multiset that the second run of tests24.py l996 printed)
H = [3, 9, 21, 27, 57, 75] + [32] * 9 + [67] * 9; p = fast24.pieces(H, 105)
print('the family of Remark L996\' on Z_105, [3, 9, 21, 27, 57, 75, nine times 32, nine times 67]: first split %s; |II| = %d; III %d; N\' %d; all bad %d = 2704156 + %d; by the least divisor: %s' % (p['split'], p['II'], p['III'], p['Np'], p['bad'], p['bad'] - p['F0'], p['first']))
assert p['split'] == (9, 9, 6) and p['II'] == 141120 and p['first'] == {1: 2704156, 15: 109368, 21: 31752}
# Remark R1842' (iii): its number is attained as a piece: three times W18's class with |Z(C)| = 8468 (Z_405), with four elements 1 and two elements 2, on Z_1215
W = [(3 * c) % 1215 for c in r1842.C8468] + [1] * 4 + [2] * 2; p = r1842.check(W, 1215)
print('three times W18\'s class of eighteen with four elements 1 and two elements 2, on Z_1215: ' + r1842.show(W, 1215, p))
assert p['IIIo'] == 12 * 8468 == 101616 and p['zX'] == 8468
# the proof of Lemma L996 (b), read exactly on the family of Z_15015: the sum over the signings tau of N(X u Y) of the number of signings of Z with the sum that tau gives to Y
XY = G[:15]; pxy = fast24.pieces(XY, 15015, want_sets=True); sY = fast24.class_sums([list(range(6, 15))], 15)[0]; Nxy = pxy['sets']['Np']
fine = 2 * sum(int((Nxy & (np.abs(sY) == t)).sum()) * comb(9, (9 + t) // 2) for t in (1, 3, 5, 7, 9))
print('the family on Z_15015: |N(X u Y)| = %d (T15\'s Proposition B\': at most 1202); the signings of N(X u Y) by the absolute sum of their part on Y: %s; the sum of C(9, (9 + |sum|)/2) over them: %d; the exact |II| is %d, %d less; (b) has 1202*126 = %d' % (
    pxy['Np'], {t: 2 * int((Nxy & (np.abs(sY) == t)).sum()) for t in (1, 3, 5, 7, 9)}, fine, 109368 + 31752 + 200 + 18, fine - (109368 + 31752 + 200 + 18), 1202 * 126))
assert pxy['F0'] == 0 and pxy['Np'] == 1202 and 109368 + 31752 + 200 + 18 <= fine <= 1202 * 126
