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
# ---- ADDED AFTER THE REPORTS: the arithmetic of Lemma S886+ (the second referee's E2), Statement U16 (iii') (E1), Remark V+ (E3),
# Remark E (E4, E5), Remark R and Remark M (the first referee's R1, R2 and smaller things)
CAPS = {'a': (22, 11), 'b': (34, 10), 'c': (32, 11)}                      # (largest |N'|, largest rho) of a union that is not special
def neither(n1, caps): return max((c2[1] + c3[1]) * n1 + c2[0] * c3[0] // 2 for c2 in caps.values() for c3 in caps.values())
def one(n1, caps): return 16 * n1 + max(c[1] * n1 + c[0] for c in caps.values())
d_n, d_o = neither(96, CAPS), one(96, CAPS); assert (d_n, d_o) == (2624, 2624)
assert max(20 * 96 + 578, 21 * 96 + 544, 22 * 96 + 512) == 2624 and 16 * 96 + max(11 * 96 + 32, 10 * 96 + 34) == 2624 and 16 * 96 + 11 * 96 + 22 < 2624
e_other, e_eight = 1480 + 578, 2082 + 34 * 22 // 2; assert (e_other, e_eight) == (2058, 2456)
S2 = max(d_n, d_o, 2594, e_other, e_eight); assert S2 == 2624
row2 = E + III + S2 + 8206; assert row2 == 130638 and row2 + Z22 == 836070 and ROOM - row2 == 860
print('ADDED AFTER THE REPORTS. Lemma S886+: (d) %d, %d, 2594; (e) %d, %d; (f) %d; Theorem R886+: %d, in all %d, %d to spare' % (d_n, d_o, e_other, e_eight, S2, row2, row2 + Z22, ROOM - row2))
assert 32 * 8 + 34 == 290 and E + III + 290 + 8206 == 128304 and 128524 - 128304 == 220
print('Statement U16 (iii\'): both special 32*8 + 34 = 290; B (6,4,4,4,4) with Y its class of six: at most %d, %d fewer than 128524' % (E + III + 290 + 8206, 128524 - 128304))
v1_n, v1_o = neither(118, CAPS), one(118, CAPS); assert (v1_n, v1_o) == (3108, 3218)
v1 = max(v1_n, v1_o, 32 * 102 + 34, e_eight); assert v1 == 3298 and E + III + v1 + 8206 == 131312
v1e = max(v1_n, v1_o, 290, e_eight); assert v1e == 3218 and E + III + v1e + 8206 == 131232 and ROOM - 131232 == 266
CAPS2 = {'a0': (30, 15), 'a1': (22, 11), 'b': (34, 10), 'c': (32, 11)}    # without Remark N14': a union with N_5 empty has |N'| <= 30, rho <= 15
v2_n, v2_o = neither(96, CAPS2), one(96, CAPS2); assert (v2_n, v2_o) == (3330, 3006)
e_eight2 = 2082 + 34 * 30 // 2; assert e_eight2 == 2592
v2 = max(v2_n, v2_o, 2594, e_other, e_eight2); assert v2 == 3330 and E + III + v2 + 8206 == 131344 and ROOM - 131344 == 154
v3_n, v3_o = neither(118, CAPS2), one(118, CAPS2); assert (v3_n, v3_o) == (3990, 3688)
v3b = max(v3_n, v3_o, 3298, e_other, e_eight2); assert v3b == 3990 and E + III + 3990 + 8206 == 132004 and 132004 - ROOM == 506
assert ROOM - E - III - 8206 == 3484 and neither(78, CAPS2) == 2790 and one(78, CAPS2) == 2448 and max(neither(118, CAPS), one(118, CAPS), 3298) == 3298 <= 3484
print('Remark V+: without N16\' %d (row 131312), with Fact E16 %d (row 131232, 266 to spare); without N14\' %d (row 131344, 154 to spare); without both %d (row 132004, 506 too many); the room for S\' is 3484; without both and with N_5(A_1) not empty at most %d; with N_5 not empty in both other unions at most 3298' % (v1, v1e, v2, v3b, max(neither(78, CAPS2), one(78, CAPS2))))
assert E + 15040 + 2690 + 8206 == 129552 and E + 11200 + 2690 + 8206 == 125712 and E + 15040 + S2 + 8206 == 129486 and E + 11200 + S2 + 8206 == 125646
assert ROOM - E - 8206 - 4118 == 15558 and E + 15040 + 4118 + 8206 == 130980 and ROOM - 130980 == 518
assert ROOM - E - 8206 - 3990 == 15686 and E + 15040 + 3990 + 8206 == 130852 and ROOM - 130852 == 646
print('Remark M: by modulus 129552 and 125712 (129486 and 125646 with 2624); without both remarks closed while III <= 15558 (15686 with 3990); 130980 (130852) if 3^(j_0+3) does not divide n')
assert 1920 + 162 + 34 == 2116 and E + III + 2116 + 7144 == 129068 and 129068 - 128524 == 544
print('Remark E: 2116; the row under (14,2,2,2,2) of that kind at most 129068, 544 above 128524; the row between 128524 and %d' % row2)
assert 11200 + 160 * 24 + 2 * 24 * 24 == 16192 and 11200 + 160 * 24 + 2 * 24 * 16 == 15808 and 11200 + 160 * 16 + 2 * 16 * 24 == 14528 and 11200 + 1152 == 12352 and 2 * 5 == 10
print('Remark R: 16192 = 11200 + 160*24 + 2*24*24; the next values of the formula 15808 and 14528; 12352 = 11200 + 1152')
assert (11 + 11) * 8 + 22 * 22 // 2 == 418 and E + III + 418 + 8206 == 128432 and 128524 - 128432 == 92 and E + III + S2 + 7998 == 130430 and (32 * 32 - 24 * 24) * 20 == 8960
print('Statement U16 (iii\'), not special: 418; B (6,4,4,4,4) with Y its class of six at most 128432, 92 fewer than 128524; Theorem R886+ (v): 130430; both classes of eight on one level, O(K) empty: 8960')
assert 16 * 96 + 11 * 96 + 22 == 2614 and max(2624, 2614, 2594, 2058, 2456) == 2624 and 30 * 8 + 450 == 690 and E + III + 690 + 8206 == 128704 and 128704 > 128524 and E + III + 2116 + 7128 == 129052 and 129052 - 128524 == 528
print('the last replacements: one special 2614; without Remark N14\' 690 and 128704; with 7128 for 7144: 129052, 528 above 128524')
print('all asserted (after the reports)')
