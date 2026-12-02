"""H24, after the reports: the multisets that the two referees name, counted again with the counter of this text
(h24lib.check: every clause of the text is asserted on each), and one multiset of my own on Z_25."""
import h24lib, tabh24 as tab
COUNT = [0]
def show(label, B, n, want=None, **exp):
    COUNT[0] += 1
    o = h24lib.check(sorted(B), n)
    S = o['struct']; nm = tab.name(*S) if S else '-'
    extra = ''
    if 'mix' in o: extra += ' ; |X_j| = %d' % o['mix']
    if 'mixC' in o: extra += ' ; signings at divisors with a lower live level of 5: %d (live levels below i: %d)' % (o['mixC'], o['below'])
    print('%s | Z_%d | case %s | level %s: %s | |A(B)| = %d | |T\'\'(B, i)| = %d%s | |N\'(B)| = %d' % (label, n, o['case'], o['i'], nm, o['A'], o['tpp'], extra, o['NP']))
    if want is not None: assert o['NP'] == want, (label, o['NP'], want)
    for k, v in exp.items(): assert o[k] == v, (label, k, o[k], v)
    return o
# referee h24a, change 3
show('h24a: 16 for (15,1^4)+(1^5)', [120, 120, 120, 170, 45, 95, 145, 20, 70, 170, 45, 95, 145, 20, 70, 50, 155, 15, 85, 136, 31, 66, 171, 101], 175, case='O24', tpp=16)
show('h24a: 252 for (1^5)+(1^5) with classes (10,2,2)', [115, 60, 5, 20, 0, 66, 46, 61, 6, 126, 22, 72, 72, 72, 72, 72, 72, 72, 72, 72, 78, 128, 99, 149], 175, case='C5', mix=252)
# referee h24b, change 2: case (a)
A = [(35, 12870, [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 5, 8, 10, 20, 22, 25, 29, 30]),
     (385, 13794, [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 20, 22, 35, 70, 95, 99, 170, 175, 176, 210, 245, 250, 253, 325]),
     (5005, 14046, [0, 0, 0, 0, 0, 0, 0, 0, 420, 710, 1710, 1716, 1925, 1995, 2135, 2485, 2715, 2717, 3080, 3710, 3715, 3718, 4715, 4719]),
     (85085, 14066, [0, 0, 0, 0, 9720, 9724, 12145, 17010, 25025, 26735, 26741, 26950, 28105, 43750, 43755, 43758, 50050, 60060, 60770, 70490, 75075, 77560, 77790, 77792]),
     (1616615, 14072, [0, 0, 50050, 230940, 247730, 510510, 537460, 554260, 554265, 554268, 585585, 623700, 692825, 877585, 877591, 1106105, 1131130, 1166165, 1200910, 1200914, 1293285, 1431850, 1524235, 1524237])]
for n, want, B in A: show('h24b: case (a)', B, n, want, case='no5')
# referee h24b, item b: case C with signings at a live level below i
o = show('h24b: case C with a live level below', [0] * 7 + [27, 46, 54, 66, 86, 95, 103, 104, 106, 115, 126, 135, 152, 152, 152, 153, 155], 175, 1890, case='C')
assert o['below'] == 1 and o['mixC'] == 210
# referee h24b, item c: 3688 of Statement 4
show('h24b: 3688 of Statement 4', [73, 103, 253, 310, 380, 393, 648, 668, 713, 730, 740, 810, 1165, 1208, 1218, 1295, 1300, 1325, 1343, 1413, 1513, 1683, 1695, 1763], 1925, 3688, case='V')
# mine: ((6,4,4,4,4); 2) on Z_25, a modulus prime to 77
B = [0] * 6 + [5] * 4 + [10] * 4 + [15] * 4 + [20] * 4 + [1, 1]
show('mine: ((6,4,4,4,4); 2) on Z_25', B, 25, 15384, case='E24', A=0)
# mine: case C without a live level below i: (7,1^4)+(1^5) with classes (4,2,2) in three groups at level 3 of 5 (three groups in one class
# modulo 5, two in another), one full group (4,4,4,4,4,2,2) at 7 and one full group (4,2^10) at 11, on Z_9625
import random
rng = random.Random(5)
groups = [((7, 1, 1, 1, 1), 0 + 5 * 0), ((1, 1, 1, 1, 1), 0 + 5 * 1), ((4,), 0 + 5 * 2), ((2,), 1 + 5 * 0), ((2,), 1 + 5 * 1)]
r5 = []
for sizes, pre in groups:
    for dg, size in enumerate(sizes): r5 += [pre + 25 * dg] * size
r7 = [c for c, size in enumerate([4, 4, 4, 4, 4, 2, 2]) for _ in range(size)]; rng.shuffle(r7)
r11 = [c for c, size in enumerate([4] + [2] * 10) for _ in range(size)]; rng.shuffle(r11)
B = [next(t for t in range(x, 9625, 125) if t % 7 == y and t % 11 == z) for x, y, z in zip(r5, r7, r11)]
show('mine: case C without a live level below i', B, 9625, 3736, case='C', below=0, A=2056)
# mine: (2,2,2,2,2) at the second level of 5 with a class of fourteen outside, which is one full group (4,4,2,2,2) at the third level:
# the 1024 = 32 * 2^5 of Statement 3 (e') at the higher level, on Z_125
B = [5 * d for d in range(5) for _ in range(2)] + [1 + 25 * d for d, size in enumerate([4, 4, 2, 2, 2]) for _ in range(size)]
o = show("mine: (2,2,2,2,2) with a class of fourteen, the 1024 of Statement 3 (e')", B, 125, None, case='E+', high=1024)
print('   the number of signings outside F_0 at divisors with a higher exponent of 5: %d' % o['high'])
# referee h24b, second report, change 1: (2,2,2,2,2) with a class of fourteen at level 2, level 3 not live, (4,4,2,2,2) at level 4, on Z_4375:
# 1024 signings at the live higher level, 1088 at all higher exponents of 5 (64 more at 875 = 125 * 7, where level 3 is not live)
B = [0, 0, 1, 126, 626, 640, 640, 876, 1126, 1376, 1876, 1885, 1885, 2001, 2251, 2501, 3001, 3130, 3130, 3376, 3770, 3770, 3876, 4126]
o = show("h24b, second report: 1088 at all higher exponents of 5, 1024 at the live one", B, 4375, 9936, case='E+', high=1088, highlive=1024)
print('   the number of signings outside F_0 at divisors with a higher exponent of 5: %d ; at divisors with a live higher level of 5: %d ; live levels of 5: %s' % (o['high'], o['highlive'], o['live5']))
print('%d multisets counted; every expected value asserted' % COUNT[0])
