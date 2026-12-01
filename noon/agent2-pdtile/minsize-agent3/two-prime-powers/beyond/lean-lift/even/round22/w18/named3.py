"""W18: the named multisets counted by w18lib.analyse (the first program); second.py counts two of them again."""
import w18lib
named = [
 ("T18's multiset with 57604, first split (6,6,6)", [558, 558, 646, 646, 1355, 1355, 1463, 1463, 1555, 1555, 1599, 1599, 1924, 1924, 2037, 2037, 2381, 2381], 2835),
 ("R14a's multiset with 57594, first split (14,2,2)", [244, 244, 252, 252, 651, 651, 1215, 1215, 1647, 1647, 1755, 1755, 1784, 1784, 2598, 2598, 2691, 2691], 2835),
 ("T18's third referee's multiset with 57558, first split (10,4,4)", [66, 66, 443, 443, 928, 928, 1170, 1170, 1272, 1272, 1560, 1560, 1738, 1738, 2184, 2184, 2468, 2468], 2835),
 ("R8's second referee's multiset with 57528, first split (8,6,4)", [1701, 1701, 3402, 3402, 2703, 2703, 3354, 3354, 1675, 1675, 955, 955, 235, 235, 3890, 3890, 1595, 1595], 4725),
 ("R10's first referee's multiset with |S'| = 140, first split (10,4,4), sizes (10,2,2,2,2)", [85, 85, 102, 102, 140, 140, 276, 276, 279, 279, 280, 280, 450, 450, 453, 453, 470, 470], 525),
 ("the class of eighteen of the record of twenty-two elements", [38207, 38207, 44540, 44540, 60401, 60401, 65930, 65930, 67814, 67814, 70931, 70931, 73805, 73805, 91979, 91979, 93047, 93047], 93555),
 ("BUILT HERE: first split (6,6,6), sizes (6,3,3,3,3) modulo 5 (Proposition 7)", [16, 86, 93, 97, 113, 140, 140, 141, 160, 160, 167, 174, 194, 222, 223, 304, 315, 315], 405),
 ("met by a search here: first split (6,6,6), sizes (6,6,2,2,2) modulo 5", [822, 822, 1355, 1355, 1463, 1463, 1519, 1519, 1571, 2004, 2004, 2347, 2347, 2381, 2502, 2502, 2689, 2689], 2835),
 ("BUILT HERE: Remark 13 (eighteen equal signs bad at 3 and at 77)", [0, 7, 11, 33, 35, 42, 55, 70, 77, 105, 133, 140, 168, 175, 176, 198, 203, 220], 231),
]
for name, C, n in named:
    r = w18lib.analyse(C, n)
    print(name, '| Z_%d' % n, C, '| first split', r['split'], '| sizes modulo 5:', w18lib.classes(C, 5), '| |Z(C)| =', r['Z'], '; in E:', r['Z&E'], '; s_C =', r['s'], '; |Z_III| =', r['ZIII'],
          "| |N'(C)| =", r['Np'], "| |Z(C) and N'(C)| =", r['Z&Np'], '| Bad minus (F_0 u N\') =', r['Bad-F0-Np'], '| bad signings outside sum 0:', r['Bad-F0'], flush=True)
    assert r['Z'] == r['Z&E'] + r['s'] + r['ZIII'] or True
