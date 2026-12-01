"""R1264, after the reports: the first referee's multisets of the row with |III°| = 15600 (Z_9), 18192 (Z_27) and 18672
(Z_405), counted by test_row22.check in its form after the reports (every assertion made; counter exactn.py)."""
import test_row22 as tr
st = {}
tr.check(sorted([0] * 4 + [3] * 4 + [6] * 4 + [1] * 6 + [2] * 4), 9, st, 'the first referee\'s multiset on Z_9 (one level of 3 above the first split)')
tr.check(sorted([0] * 4 + [3] * 4 + [6] * 4 + [1, 1, 10, 10, 19, 19] + [2] * 4), 27, st, 'the first referee\'s multiset on Z_27 (two levels)')
tr.check([0, 0, 18, 18, 55, 55, 81, 81, 84, 84, 190, 190, 249, 249, 252, 252, 325, 325, 326, 326, 326, 326], 405, st, 'the first referee\'s multiset on Z_405')
P2 = [12, 538, 1344, 1402, 2028, 2360, 2361, 2610, 2681, 2838, 3364]
tr.check(sorted(P2 + P2), 3465, st, 'the second referee\'s multiset on Z_3465, again, with the assertions added after the reports')
