"""R886: the arithmetic of Statement C, Lemma S886, Theorem R886, Remark V and Remark X, formed by program and asserted against the
numbers typed in the text."""
from math import comb
Z22 = comb(22, 11); REC = 836930; ROOM = REC - Z22
E = sum(comb(8, (8 + s) // 2) ** 2 * comb(6, (6 + s) // 2) for s in (-6, -4, -2, 2, 4, 6))
III = 8 * 70 * 20 + 8 * 24 * 20 + 2 * 24 * 24
R2 = 78 * 78 * 22 - 70 * 70 * 20; R4 = 136 * 34 // 2 * 2 + 34 * 34 // 2
print('signings of sum 0: %d; the record %d; outside F_0: %d' % (Z22, REC, ROOM)); assert Z22 == 705432 and ROOM == 131498
print('|E| = %d; Lemma III886: %d; the Rules: (R2) %d, (R4) %d; the row by the Rules: %d' % (E, III, R2, R4, E + R2 + R4 + 8206))
assert E == 103616 and III == 16192 and R2 == 35848 and R4 == 5202 and E + R2 + R4 + 8206 == 152872
TY = 34 * 34 // 2; assert TY == 578
d_none, d_one, d_both, large = 22 * 96 + TY, 27 * 96 + 34, 32 * 80 + 34, 2082 + TY
print('Lemma S886 (d): %d, %d, %d; (e): %d; (f): %d' % (d_none, d_one, d_both, large, max(d_none, d_one, d_both, large)))
assert (d_none, d_one, d_both, large) == (2690, 2626, 2594, 2660)
S = max(d_none, d_one, d_both, large); row = E + III + S + 8206
print('Theorem R886: %d + %d + %d + 8206 = %d; in all %d; %d to spare' % (E, III, S, row, row + Z22, ROOM - row)); assert row == 130704 and row + Z22 == 836136 and ROOM - row == 794
v1 = max(22 * 118 + TY, 27 * 118 + 34, 32 * 102 + 34, large); assert (22 * 118 + TY, 27 * 118 + 34, 32 * 102 + 34) == (3174, 3220, 3298)
print('(V1) without Remark N16\': |S\'| <= %d; row %d; %d to spare' % (v1, E + III + v1 + 8206, ROOM - (E + III + v1 + 8206))); assert v1 == 3298 and E + III + v1 + 8206 == 131312 and ROOM - 131312 == 186
v2 = max(30 * 96 + TY, 31 * 96 + 34, d_both, large); assert (30 * 96 + TY, 31 * 96 + 34) == (3458, 3010)
print('(V2) without Remark N14\': |S\'| <= %d; row %d; %d to spare' % (v2, E + III + v2 + 8206, ROOM - (E + III + v2 + 8206))); assert v2 == 3458 and E + III + v2 + 8206 == 131472 and ROOM - 131472 == 26
v3 = 30 * 118 + TY
print('(V3) without both: %d; row %d (%d too many); outside (6,4,4,4,4) with 7998: %d (%d too many)' % (v3, E + III + v3 + 8206, E + III + v3 + 8206 - ROOM, E + III + v3 + 7998, E + III + v3 + 7998 - ROOM))
assert v3 == 4118 and E + III + v3 + 8206 == 132132 and E + III + v3 + 8206 - ROOM == 634 and E + III + v3 + 7998 == 131924 and E + III + v3 + 7998 - ROOM == 426
print('(V4) outside (6,4,4,4,4): %d' % (E + III + S + 7998)); assert E + III + S + 7998 == 130496
print('(V5) with (R4) alone: %d; with (R2) alone: %d' % (E + III + R4 + 8206, E + R2 + S + 8206)); assert E + III + R4 + 8206 == 133216 and E + R2 + S + 8206 > ROOM
low = 128524; print('Remark X: between %d and %d; the multiset has %d = %d + 1684 + %d + 7032; above the plan\'s 833704 by %d; below the record by %d; under (14,2,2,2,2) at most %d' % (low, row, low + Z22, E, III, low + Z22 - 833704, REC - low - Z22, E + III + S + 7144))
assert low == E + 1684 + III + 7032 and low + Z22 == 833956 and low + Z22 - 833704 == 252 and REC - low - Z22 == 2974 and E + III + S + 7144 == 129642
print('plan: with P88\' and the trivial rest: %d' % (752 * 22 + 2 * 4900)); assert 752 * 22 + 2 * 4900 == 26344
print('all asserted')
