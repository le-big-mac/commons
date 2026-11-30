# number of 3 x 5 matrices with row sums (6,6,4) and given column sums (the multisets of the text's exh15.py), and binomials of the opening
from math import comb
def comps(total, parts):
    if parts == 1:
        yield (total,); return
    for a in range(total + 1):
        for rest in comps(total - a, parts - 1):
            yield (a,) + rest
for cols in ((4, 4, 4, 2, 2), (6, 4, 2, 2, 2)):
    cnt = 0
    for k in comps(6, 5):
        if any(a > c for a, c in zip(k, cols)): continue
        for k2 in comps(6, 5):
            d = tuple(c - a - b for a, b, c in zip(k, k2, cols))
            if min(d) >= 0: cnt += 1
    print('column sums', cols, 'in this order: matrices', cnt)
print('signings with a given sum:', {('S_%d = %d' % (m, s)): comb(m, (m + s) // 2) for m, s in
      ((12, 2), (11, 1), (11, 3), (10, 2), (9, 1), (9, 3), (8, 2), (8, 4), (7, 1), (6, 2), (6, 4), (5, 1), (4, 2), (3, 1))})
print('three equal sums for (6,6,4): +-2:', 2 * comb(6, 4) ** 2 * comb(4, 3), '; +-4:', 2 * comb(6, 5) ** 2 * comb(4, 4), '; together', 2 * comb(6, 4) ** 2 * comb(4, 3) + 2 * comb(6, 5) ** 2)
print('three equal sums for (12,2,2): +-2:', 2 * comb(12, 7))
print('sum 0 of sixteen:', comb(16, 8), '; 12870 + 2348 =', 12870 + 2348, '; 15218/2 =', 15218 // 2, '; 65536/2 =', 65536 // 2)
print('row (6,6,4): 1872 + 336 + 140 =', 1872 + 336 + 140, '; with 18 and 136:', 1872 + 336 + 18 + 136, '; 6*56 =', 6 * 56)
print('row (12,2,2): 1584 + 34 =', 1584 + 34, '; 2*2*146 =', 2 * 2 * 146, '; 1618 + 584 + 136 =', 1618 + 584 + 136, '; with 154 in place of 146:', 1618 + 4 * 154 + 136)
t12 = {'(12)': (0, 0), '(11,1)': (0, 0), '(10,2)': (4, 80), '(9,3)': (0, 126), '(8,4)': (0, 48), '(7,5)': (16, 128), '(6,6)': (0, 84), '(10,1,1)': (92, 0), '(9,2,1)': (0, 0), '(8,3,1)': (78, 0), '(8,2,2)': (114, 32), '(7,4,1)': (70, 0), '(7,3,2)': (26, 72), '(6,5,1)': (80, 0), '(6,4,2)': (120, 24), '(6,3,3)': (78, 48), '(5,5,2)': (32, 64), '(5,4,3)': (80, 60), '(4,4,4)': (130, 0)}
print('T12 table, second + third column, sorted:', sorted(((a + b, k) for k, (a, b) in t12.items()), reverse=True)[:6])
