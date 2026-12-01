"""Role O23.  The sums and numbers that the text states in words, asserted against tab23.py."""
from math import comb
import tab23 as t
assert [t.OM5[u] for u in range(1, 19)] == [0, 2, 0, 6, 2, 20, 6, 70, 20, 254, 70, 932, 252, 3466, 924, 13006, 3432, 49164]
assert [t.N5[r] for r in range(2, 18)] == [0, 3, 1, 10, 3, 35, 10, 127, 35, 466, 126, 1733, 462, 6503, 1716, 24582]
assert [t.OMANY[u] for u in range(1, 15)] == [0, 2, 0, 6, 2, 20, 8, 70, 26, 254, 92, 932, 330, 3466]
assert [t.NANY[r] for r in range(2, 14)] == [0, 3, 1, 10, 4, 35, 13, 127, 46, 466, 165, 1733]
assert 252 + 2 == 254 and 924 + 8 == 932 and 3432 + 34 == 3466 and 12870 + 136 == 13006 and 48620 + 544 == 49164 == comb(18, 9) + 544
assert [t.nosingle7_23(s) for s in ((3,) * 7, (4,) + (3,) * 6, (5,) + (3,) * 6, (4, 4) + (3,) * 5)] == [4376, 4380, 14590, 4392]
assert t.nosingle11((2,) * 11) == 2050 and t.nosingle11((3,) + (2,) * 10) == 2
assert max(t.UPPER7.values()) == 4480 and sorted(k for k, v in t.UPPER7.items() if v == 4480) == [((8, 5, 2, 2, 2, 2, 2), 0), ((11, 2, 2, 2, 2, 2, 2), 0)]
assert all(v == 0 for k, v in t.UPPER7.items() if 1 in k[0])
assert max(t.T7_23[k] for k, v in t.UPPER7.items() if v) == 21456 and max(v for k, v in t.T7_23.items() if 1 not in k[0]) == 30000
assert (t.MAX5, t.SEC5) == (184756, 145860) == (2 * comb(19, 10), 2 * comb(17, 9) * 3) and (t.MAX7, t.SEC7) == (49164, 39018)
assert (t.MAX11, t.MAX13, t.MAX17, t.MAX19, t.MAX23) == (3466, 932, 70, 20, 2) and t.REST == 4490
assert t.E7_HEAVY == 48620 == 2 * comb(17, 9) and t.X23 == 705432 == 2 * comb(21, 11)
assert (t.N23_H5H7, t.N23_H5, t.N23_NOT5, t.N23) == (237866, 228264, 199514, 237866) and t.N23_CRUDE == 238410
assert [t.pure7(s) for s in ((17, 1, 1, 1, 1, 1, 1), (15, 3, 1, 1, 1, 1, 1), (13, 5, 1, 1, 1, 1, 1), (11, 7, 1, 1, 1, 1, 1), (9, 9, 1, 1, 1, 1, 1))] == [48620, 38610, 34320, 32340, 31752]
assert t.THIRD7H == 34320 and max(v for k, v in t.T7H.items() if not (k[1] == 0 and 1 in k[0])) == 30000
assert t.PURE7_22 == 512 and t.LIVE7_22 == 3 and t.N7_19 == 3466 and (t.D11, t.D13, t.D17, t.D19) == (330, 92, 8, 2) and t.DREST == 432
assert t.D22_E5 == 3 * 512 + 3466 + 432 == 5434 and 3 * 512 + 3466 == 5002
assert t.pure7((11, 3, 1, 1, 1, 1, 1)) == 2772 == 2 * 3 * comb(11, 6) and t.D22_153 == 3204
assert t.CASE_NOT5_0 == 904946 == 705432 + 145860 + 49164 + 4490
assert t.CASE_O3_OTHER == 934432 == 705432 + 184756 + 34320 + 4490 + 5434
assert t.CASE_O3_153 == 936492 == 705432 + 184756 + 38610 + 4490 + 3204 == 705432 + 227856 + 3204
assert t.PURE5_22 == 7692 and t.TMAX_22 == 2240 and t.N5_22 == 9932 and t.PL7_22 == 4380 and t.N22C == 23504 == 9932 + 3 * 4380 + 432
assert sorted(k for k, v in t.TB_22.items() if v == 2240) == [(8, 5, 5, 2, 2), (11, 5, 2, 2, 2)]
assert max(v for k, v in t.T7_22.items() if 1 in k[0]) == 3466 == t.T7_22[((13, 4, 1, 1, 1, 1, 1), 0)]
ns = sorted((v for k, v in t.T7_22.items() if 1 not in k[0]), reverse=True); assert ns[:5] == [4380, 1208, 1188, 1020, 936]
assert t.CASE_NOT5_0 + t.N22C == 928450 and 947098 - 904946 == 42152 and 936492 - 904946 == 31546 and 947100 - 936492 == 10608
assert t.TOP_ROW == (798668, (19, 3, 1)) and len(t.ROWS) == 55 and len(t.SPLITS) == 56
assert t.msum(17, 3, 3) == 476476 and t.row((17, 3, 3)) == (237866, 483010, 69576) and 476476 + 2 * 8 * 2178 == 511324 and 237866 + 511324 + 69576 == 818766
assert t.row((19, 3, 1)) == (237866, 560802, 0) and 2 * ((184756 + 2178) // 2) * 3 == 560802
assert all(sum(t.row(s)) <= 798668 for s in t.ROWS)
# rows in which the values of eighteen, nineteen, twenty and twenty-one elements enter through b(r)
assert sorted(s for s in t.ROWS if len(s) >= 2 and min(s) >= 2 and 18 in s) == [(18, 3, 2), (18, 5)]
assert sorted(s for s in t.ROWS if len(s) >= 2 and min(s) >= 2 and 19 in s) == [(19, 2, 2), (19, 4)]
assert sorted(s for s in t.ROWS if len(s) >= 2 and min(s) >= 2 and 20 in s) == [(20, 3)] and sorted(s for s in t.ROWS if len(s) >= 2 and min(s) >= 2 and 21 in s) == [(21, 2)]
# the two multisets by the least divisor
assert 705432 + 184756 + 48620 + 3432 + 924 + 70 + 20 + 2 + 3432 + 252 + 70 + 70 + 6 + 14 == 947100
assert 705432 + 184756 + 38610 + 3432 + 924 + 70 + 20 + 2 + 2772 + 252 + 70 + 6 == 936346
assert 184756 + 48620 + 3432 + 924 + 70 + 20 + 2 + 14 == 237838
assert 936492 - 936346 == 146 == (3466 - 3432) + (932 - 924) + (330 - 252) + (92 - 70) + (8 - 6) + (2 - 0)
print('all the sums and numbers of the text hold')
# Corollary P23 (by modulus)
rows_ii_iii = max(t.row(s)[1] + t.row(s)[2] for s in t.ROWS); assert rows_ii_iii == 560802
assert 705432 + (184756 + 4490) + 432 == 895110 and 705432 + (145860 + 4490) + (9932 + 432) == 866146 and (184756 + 4490) + rows_ii_iii == 750048
assert 705432 + (48620 + 4490) + 432 == 758974 and 705432 + (39018 + 4490) + (3 * 512 + 432) == 750908 and (49164 + 4490) + rows_ii_iii == 614456
assert 9932 + 432 == 10364 and 3 * 512 + 432 == 1968
assert 705432 + 184756 + 3432 + 924 + 70 + 20 + 2 + 252 + 70 + 6 == 894964 and 895110 - 894964 == 146
assert 705432 + 48620 + 3432 + 924 + 70 + 20 + 2 + 70 == 758570 and 758974 - 758570 == 404
assert 237866 - 237838 == 28
print('the sums of Corollary P23 hold')
assert 3 * 7692 + 3 * 4380 + 432 == 36648 and 904946 + 36648 == 941594          # the first form of Lemma N22c (part 7)
# the referee's change 3: the rows with T18's and T20's own proved numbers, and what the row (21,2) needs
assert 237866 + 8 * 57898 == 701050 and 237866 + 251352 + 4 * 57898 == 720810 and 237866 + 2 * 220314 == 678494 and 237866 + 2 * 280401 == 798668
assert sorted(s for s in t.ROWS if len(s) == 3 and s[2] == 2 and t.row(s)[1] == 251352) == sorted((21 - y, y, 2) for y in range(2, 11)) and len(range(2, 11)) == 9
print('the sums of the report\'s change 3 hold')
# the replacements of the second looks: the numbers that are a referee's, recomputed
assert 237866 + 2 * 220294 == 678454
assert 705432 + (39018 + 4490) + 514 == 749454 == 750908 - 1968 + 514 and 705432 + (145860 + 4490) + 7694 == 863476 == 866146 - 10364 + 7694
assert 512 + 3432 + 432 == 4376 == 5400 - 2 * 512 and 705432 + 184756 + 34320 + 4490 + 4376 == 933374 == 934398 - 1024
print('the numbers of the replacements of the second looks hold')
