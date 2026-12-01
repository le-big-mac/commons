# Second look: the sums of Lemma S1066+, Theorem R1066+ and statement 14, and of the referee's note on T17's Lemma C16.
E, F0, REC = 103230, 705432, 131498
assert 836930 - F0 == REC
# Lemma S1066+ (a)
assert 70 + 8 + 2 == 80 and 20 * 80 + 4 * 136 + 4 * 80 == 2464 and 2464 + 8206 == 10670 and 2848 + 7998 == 10846
assert max(10450, 10846, 10670) == 10846
# (b)
assert 16 + 80 + 8 + 2 == 106 and 80 + 8 + 2 == 90 and 2 * 46 == 92 and 2 * 35 == 70
assert 20 * 106 + 4 * 136 + 4 * 106 == 3088 and 3088 + 7998 == 11086
assert 20 * 90 + 4 * 136 + 4 * 90 == 2704 and 2704 + 8206 == 10910 and max(11086, 10910, 10450) == 11086
# the list of case (C) of the proof of T16's Lemma N16, as it stands there
caseC = [52, 48, 40, 40, 48, 52, 92, 36, 36, 48, 40, 78, 70, 80, 36, 72, 60, 2, 54]
assert len(caseC) == 19 and max(caseC) == 92 and sorted(caseC)[-2] == 80
# (c)
assert 92 + 8 + 2 == 102 and 20 * 102 + 4 * 136 + 4 * 102 == 2992 == 24 * 102 + 544 and 2992 + 8206 == 11198
assert 20 * 118 + 4 * 136 + 4 * 118 == 3376 and 3376 + 7714 == 11090
# Theorem R1066+
assert E + 17104 + 11086 == 131420 and F0 + 131420 == 836852 and REC - 131420 == 78
assert E + 17104 + 11054 == 131388 and E + 17072 + 11054 == 131356
assert E + 16992 + 11086 == 131308 and F0 + 131308 == 836740 and REC - 131308 == 190
assert E + 16992 + 11054 == 131276 and E + 16992 + 10846 == 131068 and F0 + 131068 == 836500 and REC - 131068 == 430
assert E + 17104 + 10846 == 131180 and E + 17072 + 10846 == 131148
assert REC - E - 2992 - 8206 == 17070 and 17104 - 17070 == 34 and 17072 - 17070 == 2
assert E + 16992 + 11198 == 131420 and E + 16992 + 11090 == 131312 and REC - E - 16992 - 3376 == 7900 and REC - E - 17104 - 3376 == 7788
# statement 14
assert E + 17104 + 3376 + 6780 == 130490 and 6780 <= 7788
# the referee's note: T17's Lemma C16 (70) with Lemma N16's decomposition, (b), (c)
assert 16 + 70 + 8 + 2 == 96 and 70 + 8 + 2 == 80 and 20 * 96 + 4 * 136 + 4 * 96 == 2848
# given also U20's Statement 8 (6780 for a multiset that is not heavy): the cases of Lemma S1066 (b), S1066+ (a), S1066 (c)
assert max(2848 + 6780, 2848 + 7714, 2464 + 8206, 10450) == 10670 and E + 16992 + 10670 == 130892 and E + 17104 + 10670 == 131004
print('every line of the second look\'s arithmetic holds')
