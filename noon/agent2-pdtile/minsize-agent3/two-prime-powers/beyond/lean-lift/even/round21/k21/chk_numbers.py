"""Role K21.  The arithmetic of the text, asserted."""
from math import comb, floor
C = comb
assert 2 * C(19, 10) == 184756 and 2 * C(17, 9) == 48620 and 2 * C(15, 8) == 12870
assert 184756 + 48620 + 12870 == 246246
assert C(9, 6) == 84 and C(9, 5) == 126 and 2 * 84 + 6 * 126 == 924 and 168 + 756 == 924
assert 246246 + 924 == 247170
assert 2 * C(11, 6) == 924 and C(5, 4) == 5 and C(5, 3) == 10 and 2 * 5 + 6 * 10 == 70 and 924 + 70 == 994
assert 2 * C(9, 5) == 252 and 2 * 1 + 6 * 3 == 20 and 252 + 20 == 272
assert 2 * C(5, 3) == 20 and 2 * C(3, 2) * C(3, 2) == 18 and 2 * C(3, 2) == 6 and 2 * C(2, 1) == 4
assert 994 + 272 + 20 + 6 == 1292 and 247170 + 1292 == 248462
assert 1020 + 278 + 20 + 6 == 1324 and 246246 + 1324 == 247570
assert 924 + 70 + 20 + 6 == 1020 and 252 + 20 + 6 == 278
assert 994 - 944 == 50 and 272 - 258 == 14 and 20 - 18 == 2 and 20 - 12 == 8 and 6 - 4 == 2
assert 248462 * 1048576 == 2097152 * 124231 and 2 ** 21 == 2097152
assert [20 // (q - 1) for q in (11, 13, 17, 19, 23)] == [2, 1, 1, 1, 0]
assert [2 * q - 21 for q in (11, 13, 17, 19)] == [1, 5, 13, 17] and [23 - q for q in (13, 17, 19)] == [10, 6, 4] and [21 - q for q in (11, 13, 17, 19)] == [10, 8, 4, 2]
assert 3 * 11 - 2 == 31 and 3 * 5 * 7 * 11 * 13 * 17 * 19 == 4849845
# the sums of the signs
assert sorted({abs(3 * a + 5 * b + 7 * c) for a in (1, -1) for b in (1, -1) for c in (1, -1)}) == [1, 5, 9, 15]
assert sorted({abs(11 + 3 * a + 5 * b) for a in (1, -1) for b in (1, -1)}) == [3, 9, 13, 19]
assert sorted({abs(13 + 3 * a + 5 * b) for a in (1, -1) for b in (1, -1)}) == [5, 11, 15, 21]
assert 3 + 5 - 7 == 1 and 3 - 5 + 7 == 5 and -3 + 5 + 7 == 9 and 11 + 3 - 5 == 9 and 11 - 3 + 5 == 13 and 11 - 3 - 5 == 3 and 13 + 3 - 5 == 11 and 13 - 3 + 5 == 15 and 13 - 3 - 5 == 5
assert 247448 + 1014 == 248462 and 924 + 70 + 20 == 1014 and 184756 + 48620 + 12870 + 924 + 252 + 20 + 6 == 247448
assert all(248462 - c * (c + 1) - 2 * d >= 248444 for c in range(4) for d in range(4)) and 2 * 0 + 2 * C(3, 2) + 2 * 3 == 12
assert 2 + 4 + 18 == 24 and 2 + 6 + 16 == 24 and 2 + 10 + 12 == 24 and 2 + 4 + 6 == 12
assert 247170 + 994 + 272 + 20 == 248456
print('every identity of chk_numbers.py holds')
assert 248462 - 247564 == 898 and 1020 - 6 == 1014 and 246246 + 1014 + 278 + 20 + 6 == 247564
print('and the three identities of the remark on 247564')
assert 246246 + 1014 + 272 + 20 + 6 - 2 == 247556
print('and 247556 = 246246 + 1014 + 272 + 20 + 6 - 2')
assert 1020 - 994 == 26 and 278 - 272 == 6 and 26 + 6 == 32 and 247170 + 1286 == 248456 and 1292 - 6 == 1286
assert sorted((a, b, c, d) for a in (0, 1) for b in (0, 1) for c in range(4) for d in range(4) if 2 * a + 2 * b + c * (c + 1) + 2 * d == 2) == [(0, 0, 0, 1), (0, 0, 1, 0), (0, 1, 0, 0), (1, 0, 0, 0)]
assert sorted((a, b, c, d) for a in (0, 1) for b in (0, 1) for c in range(4) for d in range(4) if 2 * a + 2 * b + c * (c + 1) + 2 * d == 4) == sorted([(0, 0, 1, 1), (0, 0, 0, 2), (1, 0, 1, 0), (1, 0, 0, 1), (0, 1, 1, 0), (0, 1, 0, 1), (1, 1, 0, 0)])
print('and the identities of Propositions T3 and 4 (the four cases of 248460, the seven of 248458)')
assert 924 + 20 + 6 == 950 and 246246 + 950 + 258 + 26 == 247480 and 924 + 70 + 6 == 1000 and 246246 + 1000 + 272 + 26 == 247544
assert 246246 + 994 + 278 + 26 == 247544 and 246246 + 1014 + 258 + 26 == 247544 and 246246 + 1014 + 272 - 2 + 26 == 247556 and 246246 + 1014 + 278 - 8 + 26 == 247556 and 2 + 4 + 2 == 8
print('and the identities of Proposition 5')
