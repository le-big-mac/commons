# Referee: the column III of (R2) is attained when the small classes have two or four elements:
# nine times a best multiset of the large class, the small classes of equal elements.
from cnt import *
import t_rows
from t_rows import check, FAILS, row
from climb import X16, X14
r = check([9*x for x in X14] + [1]*4 + [2]*4, 8505, "nine times T14's best fourteen with 1^4, 2^4", want=(14, 4, 4))
assert r['IIIout'] == row((14, 4, 4))['III'] == 36*614
r = check([9*x for x in X16] + [1]*4 + [2]*2, 8505, "nine times T16's best sixteen with 1^4, 2^2", want=(16, 4, 2))
assert r['IIIout'] == row((16, 4, 2))['III'] == 12*2348
r = check([9*x for x in X16] + [1]*6, 8505, "nine times T16's best sixteen with 1^6", want=(16, 6))
print('(16,6): III outside F_0', r['IIIout'], 'column', row((16, 6))['III'], '; 20 * O(16) =', 20*2348)
r = check([9*x for x in X14] + [1]*8, 8505, "nine times T14's best fourteen with 1^8", want=(14, 8))
print('(14,8): III outside F_0', r['IIIout'], 'column', row((14, 8))['III'], '; 70 * O(14) =', 70*614)
A20 = [36, 36, 59, 59, 60, 60, 94, 94, 357, 357, 993, 993, 1836, 1836, 1965, 1965, 2232, 2232, 2598, 2598]   # the best twenty known (219190 on Z_2835; the planner's pieces22.out)
for z in (1, 2836, 5671, 406, 811):
    r = check([9*x for x in A20] + [z, z], 25515, "nine times the best twenty with %d twice" % z, want=(20, 2))
    assert r['IIIout'] == row((20, 2))['III'] == 2*34434
from t_rows import crt
M3 = [2974, 2974, 2974, 2974, 4934, 4934, 9315, 9315, 9828, 9828, 9936, 9936, 10908, 10908, 12231, 12231, 12825, 12825, 13392, 13392, 14067, 14067]
B11 = [crt([(25515, x), (11, i // 2)]) for i, x in enumerate(M3)]      # every class modulo 11 has two elements
r = check(B11, 25515*11, 'the best (16,4,2) of my climb lifted to Z_280665, every class modulo 11 of two elements', want=(16, 4, 2))
A18 = [191, 191, 408, 408, 574, 574, 614, 614, 1411, 1411, 1438, 1438, 2022, 2022, 2115, 2115, 2252, 2252]   # an eighteen with 57604 on Z_2835 (T18's named2.py, "the third report's (6,6,6)")
r = check([9*x for x in A18] + [1]*4, 25515, "nine times an eighteen with 57604, with 1^4", want=(18, 4))
assert r['IIIout'] == row((18, 4))['III'] == 6*8984
r = check([9*x for x in A18] + [1, 1, 2, 2], 25515, "nine times an eighteen with 57604, with 1^2, 2^2", want=(18, 2, 2))
assert r['IIIout'] == row((18, 2, 2))['III'] == 4*8984
r = check([29440, 29440, 81220, 101320, 101320, 215005, 215005, 223045, 262130, 262130, 311265, 311265, 317500, 317500, 421420, 422235, 422235, 440650, 440650, 464020, 464020, 464020], 467775, "the author's best (16,4,2) (named_1642.py)", want=(16, 4, 2))
assert (r['bad'], r['E'], r['Sp'], r['IIIout'], r['NP']) == (830264, 91520, 0, 25632, 7680), r
print('FAILURES:', len(FAILS))
