s = open('chk1266.py').read()
old = 'print("every sum asserted")'
new = '''# after the reports
E_, III_ = 392480, 64096
assert 28 * 456 == 12768 and [24 * 456 + 4 * x for x in (544, 512, 482, 480, 484)] == [13120, 12992, 12872, 12864, 12880]          # Lemma S1266 (b')
assert 72 + 254 + 26 + 8 == 360 and 254 + 26 + 8 == 288 and 2 * 36 == 72 and 6 * 6 == 36 and 6 * 2 * 2 == 24          # Lemma S1266+ (b), (c)
assert 20 * 360 + 4 * 544 + 4 * 360 == 10816 and 20 * 288 + 4 * 544 + 4 * 288 == 9088 and 28 * 360 == 10080 and 28 * 288 == 8064          # (d)
assert 13120 - 10816 == 2304 and 13120 - 9088 == 4032 and 2048 + 1280 + 4 * 1088 == 7680 <= 9088
assert E_ + III_ + 10816 + 30928 == 498320 and E_ + III_ + 9088 + 30784 == 496448 and E_ + III_ + 13120 + 29800 == 499496          # Theorem R1266+
assert 2704156 + 499496 == 3203652 and 501954 - 499496 == 2458 and 499496 - 492360 == 7136 and 13120 + 29800 == 42920
assert E_ + III_ + 12992 + 29800 == 499368 and E_ + III_ + 12768 + 29800 <= 499368 and E_ + III_ + 9344 + 29800 <= 499368
assert max(498320, 496448, E_ + III_ + 13120 + 29056) <= 499368          # every list but (10,4,4,4,2)
assert E_ + III_ + 12992 + 30928 == 500496 and E_ + III_ + 13120 + 30784 == 500480 <= 500496 and 499496 <= 500496          # without Lemma S1266+
assert 501954 - E_ - III_ - 29800 == 15578 >= 15232          # every list but the two top ones closes with the Rules' S'
assert E_ + III_ + 15232 + 30928 == 502736 and E_ + III_ + 15232 + 30784 == 502592          # the two top lists with the Rules' S' (the second referee's numbers)
assert [E_ + III_ + 13120 + x for x in (28584, 27904, 27368, 27126)] == [498280, 497600, 497064, 496822] and E_ + III_ + 41160 == 497736          # the standing of N24 (b)
assert 2 * 4 * 400 == 3200 and 67296 - 64096 == 3200 and 3840 + 1536 + 58400 == 63776 and 114 + 32 == 146          # Remark O (ii), E2', the first referee's triple
print("every sum asserted")'''
assert s.count(old) == 1
open('chk1266.py', 'w').write(s.replace(old, new))
