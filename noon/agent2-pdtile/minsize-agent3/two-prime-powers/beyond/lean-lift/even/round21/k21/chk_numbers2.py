"""Role K21, after the referee's report.  The arithmetic of what was added after the report, asserted."""
# Proposition 5' (the referee's item 7)
assert 246246 + 944 + 258 + 26 == 247474 and 246246 + 950 + 252 + 26 == 247474 and 246246 + 950 + 258 - 2 + 26 == 247478 and 247480 - 2 == 247478
assert 11 - 12 == -1 == 1 + 5 - 7 and 9 - 12 == -3 == 1 + 3 - 7 and 924 + 20 + 6 == 950 and 924 + 20 == 944 and 252 + 6 == 258
assert 246246 + 994 + 272 + 26 == 247538 and 246246 + 1000 + 252 + 26 == 247524 and 246246 + 1000 + 272 - 2 + 26 == 247542 and 247544 - 2 == 247542
assert 11 - 8 == 3 == 1 - 5 + 7 and 9 - 8 == 1 and 924 + 70 + 6 == 1000 and 252 + 20 == 272 and 924 + 70 == 994
# Remark A' (the referee's item 8): the T-pieces have at least 3r - 1 elements; k + r = 11
for k in range(1, 12):
    r = 11 - k
    assert (k + 3 * r - 1 <= 21) == (k >= 6) and 3 * r - 1 == 32 - 3 * k and min(3 * r, 3 * (r - 1) + 2, 3 * (r - 2) + 2 + 4, 3 * (r - 3) + 2 + 4 + 6) == 3 * r - 1
assert 2 * 3 ** 5 == 486
# Remark F
assert 248462 - 245760 == 2702 and 245760 < 247170 and 246038 < 247170 and 248462 * 1048576 == 2097152 * 124231
assert 1014 + 272 - 2 == 1284 and 1014 + 278 - 8 == 1284 and 246246 + 1284 + 20 + 6 == 247556
print('every identity of chk_numbers2.py holds (Proposition 5\', Remark A\', Remark F)')
