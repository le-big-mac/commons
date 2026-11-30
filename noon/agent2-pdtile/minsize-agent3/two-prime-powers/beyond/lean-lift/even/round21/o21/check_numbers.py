"""Role O21.  The sums and differences that the text states in words, asserted."""
from math import comb
import tab21
assert 2 * comb(19, 10) == 184756 and 2 * comb(17, 9) == 48620 and 2 * 3 * comb(13, 7) == 10296 and 2 * 126 * 3 == 756
assert 38610 + 13006 + 932 + 254 + 20 + 6 == 52828 and 184756 + 52828 + 2178 == 239762 == tab21.CASE_NOT5
assert 48620 + 9320 + 932 + 254 + 20 + 6 == 59152 and 184756 + 59152 + 1052 == 244960 == tab21.CASE_5NOT7_OTHER
assert 48620 + 10296 + 932 + 254 + 20 + 6 == 60128 and 184756 + 60128 + 876 == 245760 == tab21.CASE_5_133
assert 48620 + 10398 + 932 + 254 + 20 + 6 == 60230 and 184756 + 60230 + 1052 == 246038 == tab21.CASE_5NOT7
assert 48620 + 13006 + 932 + 254 + 20 + 6 == 62838 == tab21.N21 and 932 + 92 + 26 + 2 == 1052 and 756 + 92 + 26 + 2 == 876
assert 248462 - 245760 == 2702 and 245760 - 245720 == 40 and (932 - 924) + (254 - 252) + (92 - 70) + (26 - 20) + 2 == 40 and 246038 - 245760 == 278
assert 245760 - 239762 == 5998 and 248462 - 239762 == 8700 and 239762 - 2178 + 3102 == 240686
assert 184756 + 48620 + 10296 + 924 + 252 + 20 + 6 + 756 + 70 + 20 == 245720
assert 48620 + 12870 + 924 + 252 + 20 + 6 == 62692
N, II, III = tab21.row((15, 3, 3)); assert N + II + III == 215998
assert N + (II - 2 * 8 * 544 + 2 * 8 * 2412) + III == 245886 and N + (II - 2 * 8 * 544 + 2 * 8 * 1312) + III == 228286
N, II, III = tab21.row((18, 3)); assert N + II + III == 178046 and N + 57898 * 2 == 178634
N, II, III = tab21.row((17, 3, 1)); assert N + II + III == 210330
assert 6 * 2 ** 6 == 384 and 2 * 6 * 2 ** 5 == 384 and 2 * 2 ** 6 * 2 == 256 and 2 ** 7 * 2 == 256 and 2 * 3 ** 7 + 2 == 4376
assert [tab21.T7_21_first[k] for k in tab21.UPPER7] == [2310, 3400, 1320, 780] and [tab21.T7_21[k] for k in tab21.UPPER7] == [2694, 3784, 1576, 1036]
assert [tab21.N5[r] for r in range(2, 16)] == [0, 3, 1, 10, 3, 35, 10, 127, 35, 466, 126, 1733, 462, 6503]
assert [tab21.NANY[r] for r in range(2, 12)] == [0, 3, 1, 10, 4, 35, 13, 127, 46, 466]
assert 2 ** 21 == 2097152 and 248462 * 1048576 == 124231 * 2097152
assert len(tab21.SPLITS) == 48 and max(sum(tab21.row(s)) for s in tab21.SPLITS if s != (19, 1, 1)) == 215998
print('all the sums and differences of the text hold')
# Corollary P
assert 62838 - 48620 == 14218 and 184756 + 14218 + 128 == 199102 and 215998 - 48620 == 167378 and 215998 - 13006 == 202992
assert 184756 + 38610 + 1212 + 2178 == 226756 and 92 + 26 + 2 == 120 and 184756 + 48620 + 1212 + 120 == 234708 and 932 + 254 + 20 + 6 == 1212
assert 234708 - 234668 == 40 and 199102 - 198828 == 274 and 62838 - 62692 == 146 and 13006 + 1212 == 14218
assert max(sum(tab21.row(s)) - 48620 for s in tab21.SPLITS if s != (19, 1, 1)) == 167378 and max(sum(tab21.row(s)) - 13006 for s in tab21.SPLITS if s != (19, 1, 1)) == 202992
print('and those of Corollary P')
assert 184756 + 14218 + 1052 == 200026
