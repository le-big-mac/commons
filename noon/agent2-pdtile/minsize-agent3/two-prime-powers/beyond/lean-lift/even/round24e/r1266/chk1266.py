"""R1266: every sum of Theorem R1266 and of the statements, asserted."""
from math import comb
E = sum(comb(12, (12 + s) // 2) * comb(6, (6 + s) // 2) ** 2 for s in range(-6, 7, 2) if s != 0)
assert E == 392480 == 2 * (792 * 225 + 495 * 36 + 220)
T = 501954; III = 64096
assert 130 * 400 + 56 * 216 == III
assert T - E - III == 45378 and 45378 - 30928 == 14450 and 45378 - 30784 == 14594
assert 28 * 544 == 15232 and 20 * 456 + 4 * 544 + 4 * 456 == 13120
assert E + III + 13120 + 30928 == 500624 and T - 500624 == 1330 and comb(24, 12) == 2704156 and 2704156 + 500624 == 3204780 and 2704156 + T == 3206110
NB = [30928, 30784, 29800, 29056, 28936, 28552, 28216, 27616, 26984, 27256, 27144, 27096, 26696]
assert [E + III + 13120 + x for x in NB] == [500624, 500480, 499496, 498752, 498632, 498248, 497912, 497312, 496680, 496952, 496840, 496792, 496392]
assert E + III + 13120 + 17440 == 487136 and E + III + 41128 == 497704
assert E + III + 15232 + 29800 == 501608 <= T and 15232 + 29800 == 45032 and max(NB[2:]) == 29800
assert 7200 + 1280 + 4096 + 28552 == 41128 and 6640 + 2560 + 3872 == 13072 and 2048 + 1280 + 4 * 544 * 2 == 7680
assert 56 * 924 + 280 * 8 + 64 * 146 == 63328 and 114 * 400 + 32 * 400 + 56 * 96 == 63776 and 40 * 508 + 16 * 508 + 160 * 130 == 49248
assert 11200 + 1536 + 32 * 160 == 17856 and 56 * 280 + 32 * 64 == 17728 and 40 * 128 + 16 * 280 + 32 * 160 == 14720 and 400 * 146 == 58400
# from below
assert E + III + 7232 + 27392 == 491200 and 2704156 + 491200 == 3195356
assert E + III + 7232 + 28544 == 492352 and E + III + 7232 + 28552 == 492360 and 2704156 + 492360 == 3196516 and T - 492360 == 9594 and 500624 - 492360 == 8264
assert 56 * 584 + 400 * 84 == 66304 and 56 * 508 + 400 * 84 == 62048          # (10,2) with 292 and with 254 for the class of ten
assert 24 * 511 + 4 * 544 <= 14450 < 24 * 512 + 4 * 544                          # what the two top lists need of a union that is not large
assert 20 * 128 + 4 * 968 == 6432 and 64096 + 1330 == 65426 and 501954 - 492360 == 9594
assert 20 * 428 + 4 * 544 + 4 * 428 == 12448                                    # with T18's Remark N18' (ii), which the text does not use
assert 12576 + 28584 == 41160 and 13072 + 27368 == 40440 and 12208 + 27904 == 40112 and 11886 + 27126 == 39012          # N24 (b) without its two propositions
assert (28584 - 28552, 27904 - 27616, 27368 - 26984, 27126 - 27096) == (32, 288, 384, 30)
assert 52000 + 8640 + 3456 == 64096 and 25344 + 2048 + 8 + 1152 == 28552 and 7200 + 32 == 7232          # the pieces of the multiset of Remark B by first divisor
# after the reports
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
# after the second looks
assert 160 * 146 + 56 * 508 == 51808 and 56 * 160 + 72 * 64 + 16 * 168 == 16256 and 128 * 160 == 20480 and 38560 + 16 * 160 + 16256 == 57376
assert [400 * o + 56 * m for (o, m) in ((84, 508), (140, 96), (126, 192), (84, 484), (126, 88))] == [62048, 61376, 61152, 60704, 55328]
assert [38560 + 16 * m + 160 * o for (o, m) in ((146, 312), (144, 264), (144, 224))] == [66912, 65824, 65184]
assert 28584 - 28552 == 32 and 27126 - 27096 == 30 and 27904 - 27616 == 288 == 96 + 192 and 27368 - 26984 == 384 == 128 + 256          # N24's four numbers by proposition
assert 24 * 511 + 4 * 544 == 14440 <= 14450
assert 2704156 + 499496 == 3203652 and 501954 - 499496 == 2458 and 501954 - 492360 == 9594          # the bold sentence of Statement 7
print("every sum asserted")
