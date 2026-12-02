from math import comb
O = dict(zip(range(1, 19), [0, 0, 2, 0, 8, 2, 28, 8, 96, 40, 344, 154, 1260, 614, 4654, 2348, 17394, 8984]))
Z = lambda r: comb(r, r // 2) if r % 2 == 0 else 0
def R2(s):
    a = b = 1
    for r in s:
        a *= Z(r) + O[r]; b *= Z(r)
    return a - b
for s in [(14, 4, 2), (16, 2, 2), (12, 4, 4), (12, 6, 2), (10, 8, 2), (10, 6, 4), (8, 8, 4), (8, 6, 6)]:
    print(s, '(R2):', R2(s))
print('(10,6,4): 738 with 4944:', 26640 + 738 + 4944, '; 724 with 4944:', 26640 + 724 + 4944)
print('(14,4,2) of Theorem 6 with 6960 for 7368: E + III =', 24024 + 6960, '; + 72 + 48 =', 24024 + 6960 + 120, '; with 48 + 48:', 24024 + 6960 + 96)
print('(16,2,2) under one full group (4,4,4,4,4), IF R16a H20 (c) reads for Z: 22880 + 4*2208 + 544 =', 22880 + 4 * 2208 + 544)
print('Theorem 6 rows with the per-row number of Proposition 4 (48 where 72 cannot be):', {(12, 4, 4): 31590 + 48 + 48, (10, 6, 4): 31608 + 48 + 8, (14, 4, 2): 31392 + 48 + 48, (8, 8, 4): 31168 + 48 + 0})
