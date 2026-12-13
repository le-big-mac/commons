# sums.py : Stephen Hales, Vegetable Staticks (1727), chapter I, experiments I to V: every sum the text states, done again
# from the figures the text itself gives.  The figures were read BY EYE from the page images of the first edition (the
# Smithsonian Libraries' copy at the Internet Archive; pages 4 to 21); each line names its page.
# A stated result is called RIGHT if it lies within one part in a hundred of the sum done again (his rounding), LOOSE if within
# five in a hundred, and OFF otherwise.  Prints one line a sum and a tally.
from fractions import Fraction as F
GR_OZ = F(875, 2)          # grains in an ounce avoirdupois, as he has it: 437 + 1/2
GR_CU = 254                # grains in a cubic inch of water, as he has it
def cu(oz, grains=0): return (oz * GR_OZ + grains) / GR_CU          # ounces (and grains) of water as cubic inches
S = []          # (number, page, what the text states, the stated value, the sum done again, a note)
def add(page, what, stated, again, note=''): S.append((len(S) + 1, page, what, F(stated), F(again), note))
# ---- Experiment I, the sunflower
add(6, '5616 square inches are 39 square feet', 39, F(5616, 144))
add(6, 'roots 1448 feet long and 10/76 of an inch about: 2286 square inches', 2286, 1448 * 12 * F(10, 76))
add(6, '2286 square inches are 15.8 square feet', F('15.8'), F(2286, 144))
add(7, 'the roots\' surface is 3/8 of the surface above ground', F(3, 8), F(2286, 5616))
add(7, 'twenty ounces of water are 34 cubic inches', 34, cu(20))
add(7, '34 cubic inches over 2286 square inches: 1/67 of an inch', 67, F(2286, 34), 'as the number under 1')
add(7, '34 cubic inches over 5616 square inches: 1/165 of an inch', 165, F(5616, 34), 'as the number under 1')
add(7, '165 to 67 is nearly 5 to 2', F(5, 2), F(165, 67))
add(8, 'wasted 2 pounds 4 ounces of 3 pounds: 3/4', F(3, 4), F(36, 48))
add(9, 'a third part more than 34: 45 1/3 inches in twelve hours', F(136, 3), 34 * F(4, 3))
add(9, 'a third of 34 is 11 1/3', F(34, 3), F(34, 3))
add(9, '160 to 3 is as 53 to 1', 53, F(160, 3))
add(10, '15 square feet are 2160 square inches', 2160, 15 * 144)
add(10, '5616 to 2160 is as 26 to 10', F(26, 10), F(5616, 2160))
add(10, 'the plant perspires 22 ounces in 24 hours (20 by day and 2 more)', 22, 20 + 2)
add(10, '31 ounces to 22 is as 141 to 100', F(141, 100), F(31, 22))
add(10, '25 ounces times 437 1/2 grains: 10937 1/2 grains', F(21875, 2), 25 * GR_OZ)
add(10, '10937 1/2 grains over 254: 43 cubic inches', 43, 25 * GR_OZ / GR_CU)
add(11, '43 cubic inches over 2160 square inches: 1/50', 50, 2160 / (25 * GR_OZ / GR_CU), 'as the number under 1')
add(11, 'IN EQUAL TIMES the man perspires 1/50 and the plant 1/165 (the man\'s is 24 hours; the plant\'s 1/165 is twelve hours of day; for 24 hours, 22 ounces)', 165, 5616 / cu(22), 'as the number under 1, for 24 hours')
add(11, '1/50 to 1/165 is as 50 to 15', F(50, 15), F(165, 50))
add(11, '165 to 50 is as 3 1/3 to 1', F(10, 3), F(165, 50))
add(11, 'perspirations as 3 1/3 to 1 and heats as 2 to 1: the pores as "16 : 1" (so printed)', 16, F(10, 3) / 2, 'the sum gives 1 2/3 to 1')
add(12, '4 pounds 10 ounces are 74 ounces', 74, 4 * 16 + 10)
add(12, '74 ounces to 22 is as 7 to 2', F(7, 2), F(74, 22))
add(12, 'deducting five ounces: sixty nine ounces', 69, 74 - 5)
add(12, 'bulk for bulk the plant takes in seventeen times more (22 ounces to 3 pounds against 69 ounces to 160 pounds)', 17, (F(22, 48)) / (F(69, 160 * 16)))
add(14, 'the greatest perspiration of twelve hours (page 5: one pound fourteen ounces) against the "latitude" of sixteen to twenty eight ounces', 28, 30, 'two statements of the greatest')
# ---- Experiment II, the cabbage
add(15, '1 pound 3 ounces are 32 cubic inches', 32, cu(19))
add(15, '2736 square inches are 19 square feet', 19, F(2736, 144))
add(15, '32 over 2736: a little more than 1/86', 86, F(2736, 32), 'as the number under 1')
add(15, '2736 to 100/156 is as 4268 to 1', 4268, 2736 * F(156, 100))
add(15, 'roots 470 feet long and 1/22 of an inch about: 256 square inches nearly', 256, 470 * 12 * F(1, 22))
add(16, 'near eleven times the velocity through the roots (2736 to 256)', 11, F(2736, 256))
add(16, 'a hemisphere of earth two feet across: 2.1 cubic feet', F('2.1'), F(2, 3) * F(355, 113) * 1, 'with 355/113 for the circle\'s number')
# ---- Experiment III, the vine
add(18, '5 ounces and 240 grains are 9 1/2 cubic inches', F(19, 2), cu(5, 240))
add(18, '1820 square inches are 12 square feet and 92 square inches', 1820, 12 * 144 + 92)
add(18, '9 1/2 over 1820: 1/191', 191, 1820 / F(19, 2), 'as the number under 1')
add(18, '1820 times 4 is 7280', 7280, 1820 * 4)
add(18, '7280 over 191: 38 inches in twelve hours', 38, F(7280, 191))
add(18, 'four times as great: 152 inches', 152, 4 * 38)
# ---- Experiment IV, the apple tree
add(19, '1589 square inches are 11 square feet and 5 square inches', 1589, 11 * 144 + 5)
add(20, '9 ounces are 15 1/2 cubic inches', F(31, 2), cu(9))
add(20, '15 1/2 over 1589: 1/104', 104, 1589 / F(31, 2), 'as the number under 1')
add(20, '1589 times 4 is 6356', 6356, 1589 * 4)
# ---- Experiment V, the lemon tree
add(20, '6 ounces are 10 1/3 cubic inches', F(31, 3), cu(6))
add(20, '2557 square inches are 17 square feet and 59 square inches', 2557, 17 * 144 + 59)
add(21, '"the 10 1/2 cubic inches" over 2557: 1/243 (the line before has 10 1/3)', 243, 2557 / F(31, 3), 'as the number under 1, with his own 10 1/3')
add(21, '2557 times 100 over 144 is 1768', 1768, F(2557 * 100, 144))
tally = {'RIGHT': 0, 'LOOSE': 0, 'OFF': 0}
for n, page, what, stated, again, note in S:
    d = abs(stated - again) / again; v = 'RIGHT' if d <= F(1, 100) else ('LOOSE' if d <= F(5, 100) else 'OFF'); tally[v] += 1
    print('%2d  page %2d  %-5s  stated %s; done again %.4g%s  | %s' % (n, page, v, ('%.5g' % float(stated)), float(again), (' (' + note + ')') if note else '', what))
print('SUMS: %d stated; right %d, loose %d, off %d' % (len(S), tally['RIGHT'], tally['LOOSE'], tally['OFF']))
