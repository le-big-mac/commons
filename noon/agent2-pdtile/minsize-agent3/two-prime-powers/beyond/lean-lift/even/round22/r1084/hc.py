"""R1084: the arithmetic of the proofs, formed again and held against the tables of t_pairs.py and the numbers of the text."""
from math import comb
import t_pairs as T
NB = {1: 0, 2: 2, 3: 2, 4: 6, 5: 8, 6: 22, 7: 28, 8: 78, 9: 96}
O10 = T.O10
out = []
# (C2): |O(Y)| * 252 + z * 38
c2 = {(4, 2, 2): 8 * 252 + 24 * 38, (6, 2): 4 * 252 + 16 * 38, (5, 3): 8 * 252 + 6 * 38,
      (6, 1, 1): max(o * 252 + (8 - o) * 38 for o in range(9)), (4, 3, 1): 6 * 252, (3, 3, 2): 6 * 252 + 4 * 38}
assert c2 == T.C2TAB, c2
out.append('(C2) by the 3-split of Y: ' + ', '.join('%s: %d' % kv for kv in c2.items()))
# (C3): 8 * m_X + 70 * |O*(X)|, with the two 3-splits treated apart
c3 = {}
for sp, o in O10.items():
    if sp == (10,): continue
    m = 1
    for s in sp: m *= NB[s]
    c3[sp] = 8 * m + 70 * o
out.append('(C3) crude, 8 m_X + 70 |O*(X)|: ' + ', '.join('%s: %d' % kv for kv in c3.items()))
assert c3[(7, 3)] == 448 + 2520 and c3[(6, 2, 2)] == 704 + 2660
c3[(7, 3)] = max(70 * 36, 24 * 36 + 8 * 56)
i = 30 * 70 + 8 * 4 * 20; ii = 30 * 70 + 8 * 70 + 8 * 4 * 8
MY = {(4, 2, 2): (24, 8), (5, 3): (6, 8), (6, 2): (40, 4), (3, 3, 2): (4, 6), (4, 3, 1): (0, 6)}
iii = {sp: 2100 + 8 * M + 80 * o for sp, (M, o) in MY.items()}
iii[(6, 1, 1)] = max(2100 + 8 * (8 - o) + 80 * o for o in range(9))
assert iii == T.SUB622, iii
c3[(6, 2, 2)] = max(i, ii, max(iii.values()))
assert c3 == T.C3TAB, c3
assert (i, ii) == (2740, 2916)
out.append('(C3) (7,3): %d; (6,2,2): (i) %d, (ii) %d, (iii) %s; so %d' % (c3[(7, 3)], i, ii, ', '.join('%s: %d' % kv for kv in iii.items()), c3[(6, 2, 2)]))
c3p = 2 * 254 + 4 * 156 + 4 * 38 + 48
assert c3p == 1332
best0 = max(70 * 38, max(c2.values()), max(c3.values())); best2 = max(70 * 38 + 48, max(c2.values()) + 64, max(c3.values()) + 48, c3p)
assert (best0, best2) == (2932, 2992)
out.append("(C3') %d; the largest number with N'(X) empty: %d; with |N'(X)| <= 2: %d" % (c3p, best0, best2))
E = sum(comb(10, (10 + s) // 2) * comb(8, (8 + s) // 2) * comb(4, (4 + s) // 2) for s in (-4, -2, 2, 4))
assert E == 100800 and comb(22, 11) == 705432
S = 34 * 4 + 34 * comb(8, 4) + max(8 * comb(10, 6), 6 * comb(10, 5)); R4 = 34 * 8 // 2 + min(544 * 34 // 2, 544 * 6, 34 * 70) + min(544 * 8 // 2, 544 * 6, 8 * 252)
assert (S, R4) == (4196, 4532)
row = E + 6 * best2 + S + 8206
assert row == 131154 and 836930 - 705432 == 131498 and 131498 - row == 344 and 705432 + row == 836586
assert E + 6 * best2 + R4 + 8206 == 131490 and E + 6 * best0 + S + 8206 == 130794 and 131498 - E - 6 * best2 - S == 8550
out.append('|E| = %d; |S\'| <= %d (Remark R4\': %d); the row: %d + %d + %d + 8206 = %d = 131498 - %d; in all %d; (V1) %d; (V2) %d' % (E, S, R4, E, 6 * best2, S, row, 131498 - row, 705432 + row, E + 6 * best2 + R4 + 8206, E + 6 * best0 + S + 8206))
out.append('Remark E: 2 * %d = %d; Remark L: 100800 + 17592 + 288 + 8204 = %d, + 8206 = %d outside F_0; with F_0: %d, %d' % (best2, 2 * best2, 100800 + 17592 + 288 + 8204, 100800 + 17592 + 288 + 8206, 705432 + 100800 + 17592 + 288 + 8204, 705432 + 100800 + 17592 + 288 + 8206))
# Lemma S1084+: the weights 70, 56, 28 (m = 2, 1, 0 signs -u of eta' on Z)
w44 = {}
for p in range(5):
    for q in range(5 - p):
        w44[(p, q)] = 70 * p * q + 56 * (p * (4 - q) + (4 - p) * q) + 28 * (4 - p) * (4 - q)
        assert w44[(p, q)] == 448 + 112 * (p + q) - 14 * p * q
w6 = [70 * comb(p, 2) + 56 * p * (6 - p) + 28 * comb(6 - p, 2) for p in range(5)]
assert max(w44.values()) == 896 and w44[(4, 0)] == 896 and w6 == [420, 560, 686, 798, 896]
WA = max(30 * 70, 56 + 2 * max(w44.values()), 56 + 2 * max(w6), 56 + 20 * 70); WAn = max(22 * 70, 56 + 2 * 896, 56 + 20 * 70)
assert (WA, WAn) == (2100, 1848) and 136 + WA + 1680 == 3916 and 136 + WAn + 1680 == 3664
assert E + 6 * best2 + 3916 + 8206 == 130874 == 131498 - 624 and E + 6 * best2 + 3664 + 8206 == 130622
out.append('Lemma S1084+: the weight of N_5 for (4,4,2,2,2), each u, by (p, q): %s; for (6,2,2,2,2) by p: %s; Wt(A) <= %d (%d given Remark N14\'); |S\'| <= 3916 (3664); (V4) 130874 (130622)' % (', '.join('%s: %d' % kv for kv in sorted(w44.items())), w6, WA, WAn))
print('\n'.join(out)); print('all assertions of hc.py hold')
# the sums of Remark L
assert 1792 + 6848 == 8640 and 288 + 8206 == 8494 and 4196 + 8206 == 12402 and 3664 + 8206 == 11870
assert 705432 + 100800 + 8640 == 814872 and 705432 + 100800 + 17592 + 1792 + 6848 == 832464 and 705432 + 100800 + 288 + 8204 == 814724 and 17952 - 17592 == 360
print('Remark L: 1792 + 6848 = 8640; 288 + 8206 = 8494; 4196 + 8206 = 12402; 3664 + 8206 = 11870; 705432 + 100800 + 8640 = 814872; 705432 + 100800 + 17592 + 1792 + 6848 = 832464: the sums hold')
assert 100800 + 4532 + 6 * 3504 + 8206 == 134562 and 6 * 3504 == 21024 and 6 * 2932 == 17592 and 6 * 2992 == 17952 and 2928 + 2 * (8 + 24) == 2992
print('the row by the Rules with T20\'s Lemma P108: 100800 + 4532 + 21024 + 8206 = 134562 (the plan\'s number)')
assert 832464 + 2 == 832466 and 832316 + 2 == 832318 and 6848 + 2 == 6850 and 705432 + 100800 + 17592 + 1792 + 6850 == 832466 and 705432 + 100800 + 17592 + 288 + 8206 == 832318
print('with 11: 832464 + 2 = 832466, 832316 + 2 = 832318; the assertions added after the first run of hc.py hold too')
assert 1800 + 6848 == 8648 and 1800 + 6850 == 8650 and 705432 + 100800 + 8648 == 814880 and 705432 + 100800 + 17592 + 1800 + 6848 == 832472 and 705432 + 100800 + 17592 + 1800 + 6850 == 832474 and 1848 - 1800 == 48 and 814880 - 814872 == 8
print('the multiset (c): 705432 + 100800 + 17592 + 1800 + 6848 = 832472, with 6850: 832474; 1800 + 6848 = 8648; 705432 + 100800 + 8648 = 814880: the sums hold')
assert 100800 + 17712 + 4532 + 8206 == 131250 == 131498 - 248 and 100800 + 17712 + 4196 + 8206 == 130914 == 131498 - 584 and 100800 + 17712 + 3916 + 8206 == 130634 == 131498 - 864 and 100800 + 17712 + 3664 + 8206 == 130382 == 131498 - 1116
assert 6 * 2952 == 17712 and 705432 + 130914 == 836346 and 705432 + 130382 == 835814 and 705432 + 100800 + 17952 + 8128 == 832312 and 705432 + 100800 + 17712 + 8128 == 832072 and 100800 + 17952 + 8128 == 126880 and 100800 + 17712 + 8128 == 126640 and 131498 - 130622 == 876
assert 705432 + 100800 + 17952 + 8650 == 832834 and 705432 + 100800 + 17712 + 8650 == 832594 and 32 + 448 + 448 == 928 and 32 + 1848 + 1848 == 3728 and 2 * (252 * 2 + 210 * 2) == 1848 and 2 * (210 * 4) == 1680 and 960 + 180 * 4 == 1680 and 960 + 180 * 3 == 1500 and 17952 - 17712 == 240 and 2016 + 912 + 24 == 2952 and 8 * 254 + 912 == 2944 and 1792 + 6336 == 8128 and 2032 + 960 == 2992 and 2 * 2952 == 5904
print('after the reports: 100800 + 17712 + 4532 + 8206 = 131250; + 4196: 130914; + 3916: 130634; + 3664: 130382; in all 836346 and 835814; on moduli 3^k 5: 832312 and 832072; the sums of the added statements hold')
