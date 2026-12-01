# Referee: the arithmetic of Lemma H22, Theorem R22 and Remark M, recomputed; T18's table read from its final text.
import re
from math import comb

T18 = '/home/agent3/lean/lift-check/even/round19/t18/result.final.md'
rows = {}
intable = False
for line in open(T18, encoding='utf-8'):
    if line.startswith('| 3-split | equal sums | II other | III |'):
        intable = True
        continue
    if intable:
        if not line.startswith('|'):
            break
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        if cells[0].startswith('---'):
            continue
        split = tuple(int(x) for x in re.findall(r'\d+', cells[0]))

        def nums(c):
            # the last number of a cell (the second where a cell has two)
            c = c.replace('*', '')
            v = [int(x) for x in re.findall(r'\d+', c)]
            return v
        rows[split] = [nums(cells[1]), nums(cells[2]), nums(cells[3])]
print('rows of T18\'s table read:', len(rows))
special = [(6, 6, 6), (14, 2, 2), (10, 4, 4), (8, 6, 4)]
best = max(((sum(v[-1] for v in r), s) for s, r in rows.items() if s not in special))
bestfirst = max(((sum(v[0] for v in r), s) for s, r in rows.items() if s not in special))
print('largest sum of the three columns outside the four special rows (second numbers):', best, ' with the first numbers:', bestfirst)
for s in special:
    print('   T18 row', s, rows[s], 'sum', sum(v[-1] for v in rows[s]), 'excess over 8432:', sum(v[-1] for v in rows[s]) - 8432)

# the sets E by the 3-split: signings with three equal sums other than 0
def E(a, b, c):
    t = 0
    for s in range(-min(a, b, c), min(a, b, c) + 1):
        if s == 0 or (s - a) % 2 or (s - b) % 2 or (s - c) % 2:
            continue
        t += comb(a, (a + s) // 2) * comb(b, (b + s) // 2) * comb(c, (c + s) // 2)
    return t
print('E(6,6,6), E(14,2,2), E(10,4,4), E(8,6,4):', E(6, 6, 6), E(14, 2, 2), E(10, 4, 4), E(8, 6, 4))
assert (E(6, 6, 6), E(14, 2, 2), E(10, 4, 4), E(8, 6, 4)) == (7184, 6006, 6960, 7056)
T = 2 * comb(18, 10)
F0 = comb(22, 11)
print('|T| =', T, ' |F_0| =', F0, ' 4194304 =', 2 ** 22)
assert T == 87516 and F0 == 705432
# Lemma H22
print('H22 (a): 7184+1248 =', 7184 + 1248, '; 6006+8+4*580 =', 6006 + 8 + 4 * 580, '; 6960+2+1368 =', 6960 + 2 + 1368, '; 7056+1248 =', 7056 + 1248)
print('H22 (b): case beta 2*(2*4^4)+2 =', 2 * (2 * 4 ** 4) + 2, '; +130 =', 1026 + 130, '; 4*96+1156 =', 4 * 96 + 1156)
# brute force of the 1026: signings of (4,4,4,4,4) with five equal sums other than 0 and two equal signs on two named elements of one class
import itertools
cnt = 0
one = {}
for sg in itertools.product((1, -1), repeat=4):
    one.setdefault(sum(sg), []).append(sg)
for s in (-4, -2, 2, 4):
    k = sum(1 for sg in one[s] if sg[0] == sg[1])
    cnt += k * len(one[s]) ** 4
print('   by enumeration: signings of Pure \\ F_0 of (4,4,4,4,4) with equal signs on two elements of one class:', cnt, '; all of Pure \\ F_0:', sum(len(one[s]) ** 5 for s in (-4, -2, 2, 4)))
assert cnt == 1026
print('   Pure \\ F_0 of (6,4,4,4,2):', 2 * comb(6, 4) * 4 ** 3 * 1, '; signings with seven equal sums +-2 of (4,4,4,2,2,2,2):', 2 * 4 ** 3)
# Theorem R22
ii = T + 4 * 8432 + 2048 + 8206
ii2 = T + 4 * 8432 + 1540 + 8206
iii = T + 4 * 8528 + 2048 + 7714
iv = T + 4 * 8528 + 2180 + 7498
print('R22: (ii)', ii, ii2, ' (iii)', iii, ' (iv)', iv, ' total', F0 + ii, ' margins', ii - ii2, ii - iii, ii - iv)
assert (ii, ii2, iii, iv) == (131498, 130990, 131390, 131306) and F0 + ii == 836930
# Remark M
print('Remark M: e_Z allowed: (ii) outside alpha', (2048 - 1156) // 4, ' (iii)', (10254 - 2048 - 7714) // 4, ' (iv)', (10254 - 2180 - 7498) // 4)
print('   (14,2,2):', 6006 + 136 + 2320, 6006 + 272 + 2320, 6006 + 136 + 2456, 6006 + 272 + 2456, [x - 8432 for x in (6006 + 136 + 2320, 6006 + 272 + 2320, 6006 + 136 + 2456, 6006 + 272 + 2456)])
print('   (14,2,2) in case alpha: with T18\'s 2456:', 6006 + 8 + 2456, ' two-to-one alone:', 6006 + 16 + 2320)
print('   (10,4,4):', 6960 + 170 + 1368, 6960 + 204 + 1440, 'only the 1368:', 6960 + 204 + 1368, 'only the 170:', 6960 + 170 + 1440, [x - 8432 for x in (8498, 8604, 6960 + 204 + 1368, 6960 + 170 + 1440)], ' in case alpha with T18\'s 1440:', 6960 + 2 + 1440)
print('   (8,6,4):', 7056 + 178 + 1248, 7056 + 178 + 1344, [7056 + 178 + 1248 - 8432, 7056 + 178 + 1344 - 8432], ' in case alpha with T18\'s 1344:', 7056 + 1344)
print('   (iii) with the 2048 of Remark R1 (i) and 120:', T + 4 * 8528 + 2168 + 7714, ' (iv) allows for N\' outside the heavy lists:', 7498 + (ii - iv))
print('   the nine heavy numbers, largest:', max(7714, 7682, 7264, 7234, 6786, 7522, 7134, 7242, 7144))
print('   T20 (b) numbers outside (4,4,4,4,4), (6,4,4,4,2), and Remark R1\'s 1906: largest', max(1928, 1920, 1808, 1904, 1842, 1906))
print('   referee: with |S| <= 1154 in case beta:', 4 * 96 + 1154, T + 4 * 8432 + 4 * 96 + 1154 + 8206, ' with |S| <= 2178 in (iv):', T + 4 * 8528 + 2178 + 7498)
