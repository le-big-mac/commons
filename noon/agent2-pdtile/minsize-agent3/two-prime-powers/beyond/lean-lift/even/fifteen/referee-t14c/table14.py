# First copy: the table of Theorem A14 recomputed from the formulas of the proof (my own reading of each row),
# with the constants taken from the statements quoted (looked up at their sources), and set against the table
# as printed in t14/result.md (parsed from the file).
from math import comb
import re

def S(m, s):                      # signings of m elements with sum s
    return comb(m, (m + s) // 2) if (m + s) % 2 == 0 and abs(s) <= m else 0

NP14 = 34                          # Lemma N14, taken as stated
# constants (source):
out6 = 22 - comb(6, 3)             # beta(6) = 11/32: 22 of 64
out8 = 78 - comb(8, 4)             # beta(8) = 39/128: 78 of 256
out10 = 292 - comb(10, 5)          # beta(10) = 73/256: 292 of 1024
out12 = 154                        # T12 Theorem A
N7, N9, N11, N13 = 8, 26, 92, 330  # (8.7) 1/16 of 128; (8.9) 13/256 of 512; (8.11); T13 Lemma B
Np10, Np12 = 2, 8                  # Lemma N; Lemma N12
x5, l5 = 6, 2                      # five: sum +-3; five equal signs
x7, m7, e7 = 20, 6, 2              # Lemma 7s
bad9, oth9, sum9 = 96, 30, 126     # N1 Theorem 1; Lemma 9 (b)
bad11, oth11 = 344, 22 + 78 + 22 + 2   # N1 Theorem 3; Lemma 11s
assert (out6, out8, out10, oth11) == (2, 8, 40, 124)
III75 = (x7 * x5) // 2 + max(x7 * l5, m7 * x5) + e7 * x5 + (m7 + e7) * l5      # T12 row (7,5): 60 + 40 + 12 + 16
III55 = x5 * x5 // 2 + l5 * l5 // 2 + x5 * l5                                    # T12 row (5,5,2): 18 + 2 + 12
assert (III75, III55) == (128, 32)

rows = {}
rows[(14,)] = (0, 0, True)
rows[(13, 1)] = (0, 0, True)
rows[(12, 2)] = (Np12 * 2, 2 * out12, True)
rows[(12, 1, 1)] = (N13, 0, False)
rows[(11, 3)] = (0, bad11 + oth11, True)
rows[(11, 2, 1)] = (0, 0, False)
rows[(10, 4)] = (Np10 * S(4, 0), S(4, 0) * out10, True)
rows[(10, 3, 1)] = (N11 * S(3, 1), 0, False)
rows[(9, 5)] = (N9 * l5, 5 * bad9 + 3 * oth9, True)
rows[(9, 4, 1)] = (2 * S(9, 1) + Np10, 0, False)
rows[(9, 3, 2)] = (2 * S(9, 3) + Np12, 2 * sum9, False)
rows[(8, 6)] = (0, comb(8, 4) * out6 + out8 * comb(6, 3) + out8 * out6, True)
rows[(8, 5, 1)] = (N9 * S(5, 1), 0, False)
rows[(8, 4, 2)] = (2 * S(8, 2) * S(4, 2) * S(2, 2) + Np10 * S(4, 0), 2 * S(4, 0) * out8, False)
rows[(8, 3, 3)] = (N11 * S(3, 1), comb(8, 4) * 2 + out8 * 4, False)
rows[(7, 7)] = (N7 * N7, x7 * x7 // 2 + x7 * m7 + 2 * x7 * e7 + m7 * m7 + 2 * m7 * e7 + e7 * e7 // 2, True)
rows[(7, 6, 1)] = (N7 * S(7, 1), 0, False)
rows[(7, 5, 2)] = ((N7 // 2) * N9, 2 * III75, False)
rows[(7, 4, 3)] = (N7 * S(7, 1) + Np10 * 16, S(4, 0) * (x7 + 2 * (m7 + e7)), False)
k60 = 8 * out6 + comb(6, 3) * out6 + out6 * out6
rows[(6, 6, 2)] = (2 * S(6, 2) ** 2, 2 * k60, False)
rows[(6, 5, 3)] = (N9 * S(5, 1), comb(6, 3) * x5 + comb(6, 3) * l5 * 2 + out6 * (x5 + l5) * 2, False)
rows[(6, 4, 4)] = (2 * S(6, 2) * S(4, 2) ** 2 + 2 * S(6, 4) * S(4, 4) ** 2 + 2, S(4, 0) ** 2 * out6, False)
rows[(5, 5, 4)] = ((N9 // 2) * N9, S(4, 0) * III55, False)

parts = [p for p in ((a, b, 14 - a - b) for a in range(14, 0, -1) for b in range(a, -1, -1)) if 0 <= p[2] <= p[1] <= p[0]]
parts = [tuple(x for x in p if x) for p in parts]
print('partitions of 14 into at most three parts:', len(parts), '; rows computed:', len(rows) + 1, '(with (10,2,2), not mine)')
assert set(parts) == set(rows) | {(10, 2, 2)}
p6 = [p for p in ((a, b, 6 - a - b) for a in range(6, 0, -1) for b in range(a, -1, -1)) if 0 <= p[2] <= p[1] <= p[0]]
print('partitions of 6 into at most three parts:', len(p6), p6)

text = open('/home/agent3/lean/lift-check/even/fifteen/t14/result.md').read()
printed = {}
for line in text.splitlines():
    mm = re.match(r'\| \(([\d,]+)\) \| ([^|]+) \| ([^|]+) \| ([^|]+) \| ([^|]+) \|', line)
    if mm:
        key = tuple(int(x) for x in mm.group(1).split(','))
        nums = [int(re.sub(r'[^\d]', ' ', mm.group(i)).split()[0]) for i in (2, 3, 4, 5)]
        printed[key] = nums
print('rows parsed from the printed table:', len(printed))
diff = 0
big = []
for key in parts:
    if key == (10, 2, 2):
        continue
    ii, iii, two = rows[key]
    tot = NP14 + iii + (0 if two else ii)
    p = printed[key]
    ok = (ii, iii, tot) == tuple(p[:3])
    diff += (not ok)
    big.append((tot, key))
    print(key, 'II', ii, '(not added)' if two else '', 'III', iii, 'row', tot, '| printed', p[:3], 'largest met printed', p[3], 'EQUAL' if ok else 'DIFFERENT')
print('rows of my part compared (three columns each):', len(parts) - 1, '; rows that differ:', diff)
big.sort(reverse=True)
print('largest rows of my part:', big[:6])
print('row (6,6,2) with 20 in both orders:', 2 * S(6, 2) ** 2 + 2 * (2 * comb(6, 3) * out6 + out6 * out6) + NP14)
print('row (7,7) without Lemma X:', x7 * x7 // 2 + 2 * x7 * m7 + 2 * x7 * e7 + m7 * m7 + 2 * m7 * e7 + e7 * e7 // 2 + NP14)
print('row (6,6,2) if III is 2*56:', 2 * S(6, 2) ** 2 + 112 + NP14)
