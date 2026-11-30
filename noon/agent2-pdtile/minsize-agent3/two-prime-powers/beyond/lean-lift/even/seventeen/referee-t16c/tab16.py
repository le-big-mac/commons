# Referee's recomputation of the table of Theorem A16 from the formulas of its proof (not from the author's code).
from math import comb
def S(m, s):   # number of signings of m elements with sum s
    return comb(m, (m + s) // 2) if (m + s) % 2 == 0 and abs(s) <= m else 0
NP = 136
# constants quoted by the proof
bad5_3, bad5_eq = 6, 2
bad6_0, bad6_o = S(6, 0), 2
bad7_3, bad7_15, bad7_7 = 20, 6, 2; N7 = 8
bad8_0, bad8_o = S(8, 0), 8
bad9, o9, N9 = 96, 30, 26
bad10_0, bad10_o, Np10 = S(10, 0), 40, 2
bad11, o11, N11 = 344, 124, 92
bad12_o, Np12 = 154, 8
bad13, o13, N13 = 1260, 626, 330
bad14_o, Np14 = 614, 34
N15 = 1202
rows = {}
rows[(16,)] = (0, 0)
rows[(15, 1)] = (0, 0)
rows[(14, 2)] = (None, 2 * bad14_o)
rows[(13, 3)] = (0, bad13 + o13)
rows[(12, 4)] = (None, S(4, 0) * bad12_o)
# (11,5): max of 5b + 8o with b + o <= 344, o <= 124
rows[(11, 5)] = (None, max((bad5_3 // 2 + bad5_eq) * b + (bad5_3 + bad5_eq) * o for o in range(o11 + 1) for b in [bad11 - o]))
rows[(10, 6)] = (None, bad10_0 * bad6_o + bad10_o * bad6_0 + bad10_o * bad6_o)
rows[(9, 7)] = (None, max((bad7_3 // 2 + bad7_15 + bad7_7) * b + (bad7_3 + bad7_15 + bad7_7) * o for o in range(o9 + 1) for b in [bad9 - o]))
rows[(8, 8)] = (None, 2 * bad8_0 * bad8_o + bad8_o * bad8_o)
rows[(14, 1, 1)] = (N15, 0)
rows[(13, 2, 1)] = (0, 0)
rows[(12, 3, 1)] = (N13 * S(3, 1), 0)
rows[(12, 2, 2)] = (2 * S(12, 2) + Np14, 2 * 2 * 146)
rows[(11, 4, 1)] = (2 * S(11, 1) + Np12, 0)
rows[(11, 3, 2)] = (2 * S(11, 3) + Np14, 2 * (bad11 + o11))
rows[(10, 5, 1)] = (N11 * S(5, 1), 0)
rows[(10, 4, 2)] = (2 * S(10, 2) * S(4, 2) * S(2, 2) + Np12 * S(4, 0), 2 * S(4, 0) * bad10_o)
rows[(10, 3, 3)] = (N13 * S(3, 1), bad10_0 * 2 + bad10_o * 4)
rows[(9, 6, 1)] = (N7 * (S(9, 1) + Np10 // 2), 0)
rows[(9, 5, 2)] = ((N7 // 2) * N11, 2 * 570)
rows[(9, 4, 3)] = (N7 * S(9, 1) + Np12 * 16, S(4, 0) * (bad9 + o9))
rows[(8, 7, 1)] = (N9 * S(7, 1), 0)
rows[(8, 6, 2)] = (2 * S(8, 2) * S(6, 2) * S(2, 2) + Np10 * S(6, 0), 2 * 224)
rows[(8, 5, 3)] = (N11 * S(5, 1), bad8_0 * bad5_3 + bad8_0 * bad5_eq * 2 + bad8_o * (bad5_3 + bad5_eq) * 2)
rows[(8, 4, 4)] = (2 * S(8, 2) * S(4, 2) ** 2 + 2 * S(8, 4) * S(4, 4) ** 2 + Np12 * (Np12 // 2), S(4, 0) ** 2 * bad8_o)
rows[(7, 7, 2)] = ((N9 // 2) * N9, 2 * 462)
rows[(7, 6, 3)] = (N9 * (S(7, 1) + Np10 // 2), bad6_0 * bad7_3 + bad6_0 * (bad7_15 + bad7_7) * 2 + bad6_o * (bad7_3 + bad7_15 + bad7_7) * 2)
rows[(7, 5, 4)] = (N9 * S(7, 1) + Np12 * 16, S(4, 0) * 128)
rows[(6, 6, 4)] = (2 * S(6, 2) ** 2 * S(4, 2) + 2 * S(6, 4) ** 2 * S(4, 4) + 18, S(4, 0) * 56)
rows[(6, 5, 5)] = (N11 * (S(5, 1) + Np10 // 2), bad6_0 * 32 + bad6_o * 8 * 8)
# the text's table
text = {(16,): (0, 0, 136), (15, 1): (0, 0, 136), (14, 2): (None, 1228, 1364), (13, 3): (0, 1886, 2022), (12, 4): (None, 924, 1060),
 (11, 5): (None, 2092, 2228), (10, 6): (None, 1384, 1520), (9, 7): (None, 2028, 2164), (8, 8): (None, 1184, 1320), (14, 1, 1): (1202, 0, 1338),
 (13, 2, 1): (0, 0, 136), (12, 3, 1): (990, 0, 1126), (12, 2, 2): (1618, 584, 2338), (11, 4, 1): (932, 0, 1068), (11, 3, 2): (694, 936, 1766),
 (10, 5, 1): (920, 0, 1056), (10, 4, 2): (1728, 480, 2344), (10, 3, 3): (990, 664, 1790), (9, 6, 1): (1016, 0, 1152), (9, 5, 2): (368, 1140, 1644),
 (9, 4, 3): (1136, 756, 2028), (8, 7, 1): (910, 0, 1046), (8, 6, 2): (1720, 448, 2304), (8, 5, 3): (920, 828, 1884), (8, 4, 4): (1880, 288, 2304),
 (7, 7, 2): (338, 924, 1398), (7, 6, 3): (936, 832, 1904), (7, 5, 4): (1038, 768, 1942), (6, 6, 4): (1890, 336, 2348), (6, 5, 5): (1012, 768, 1916)}
parts = [p for k in (1, 2, 3) for p in sorted({tuple(sorted(q, reverse=True)) for q in __import__('itertools').product(range(1, 17), repeat=k) if sum(q) == 16}, reverse=True)]
print('partitions of 16 into at most three parts:', len(parts), '; rows of mine', len(rows), '; rows of the text', len(text), '; same sets:', set(parts) == set(rows) == set(text))
diff = 0
for p in parts:
    ii, iii = rows[p]
    tot = (ii or 0) + iii + NP
    if p == (6, 6, 4):
        tot = (ii - 18) + iii + 140
    t = text[p]
    ok = (ii == t[0]) and (iii == t[1]) and (tot == t[2])
    diff += (not ok)
    print(p, 'II', ii, 'III', iii, 'total', tot, '| text', t, '' if ok else '  <-- DIFFERS')
print('rows that differ:', diff)
tots = sorted(((rows[p][0] or 0) + rows[p][1] + NP if p != (6, 6, 4) else 2348, p) for p in parts)
print('largest five:', tots[-5:])
# side numbers
print('Lemma 13s: 2*C(13,2) =', 2 * comb(13, 2), '; 2+6+78+384 =', 2 + 6 + 78 + 384, '; o <=', 2 * comb(13, 2) + 470, '; b+2o <=', 1260 + 626)
print('S8 values of 2M+22|O|:', [2 * 40 + 22 * 4, 2 * 6 + 22 * 8, 22 * 8, 22 * 6, 2 * 24 + 22 * 8, 2 * 4 + 22 * 6])
print('P86: j6<j8:', 140 + 64 + 16, '; O6 empty', 8 * 20, '; O8 empty', 70 * 2, '; product for (8,6):', 70 * 2 + 8 * 20 + 8 * 2, '; row with product', 1720 + 2 * 316 + 136)
print('with |S\'| <= 18 alone row (6,6,4):', 1872 + 18 + 336 + 136)
