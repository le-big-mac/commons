# Reader: recount the 8 by 9 arrangement from its picture (rows from the top), by the definition.
from fractions import Fraction
pic = """. 2 . . 1 . 2 .
3 . 1 . 3 . . 1
. . . 2 . 1 3 .
. 1 3 . . . . 2
3 . . 1 3 . 1 .
1 . 2 . . 2 . .
. . . 3 1 . . 2
. 3 1 . . 3 1 .
1 . . 2 . . . 3"""
rows = [r.split() for r in pic.split('\n')]
Q = len(rows); P = len(rows[0])
assert all(len(r) == P for r in rows)
C = [(x, Q - 1 - i, int(ch)) for i, r in enumerate(rows) for x, ch in enumerate(r) if ch != '.']
big = [(x + P * i, y + Q * j, z) for (x, y, z) in C for i in range(3) for j in range(3)]
least_plain = min(abs(p[0] - q[0]) + abs(p[1] - q[1]) + abs(p[2] - q[2]) for a, p in enumerate(big) for q in big[:a])
n = [sum(1 for c in C if c[2] == z) for z in (1, 2, 3)]
print('block', P, 'by', Q, 'columns; centres', len(C), 'by layer', n, '; least distance between centres in 3 x 3 copies of the block:', least_plain)
print('centres a column:', Fraction(len(C), P * Q), '=', len(C) / (P * Q), '(3/7 =', 3 / 7, ')')
s = 3 * n[0] + 2 * n[1] + n[2]
print('3*n1 + 2*n2 + n3 =', s, '; 6/7 of', P * Q, 'columns =', Fraction(6 * P * Q, 7), '; a column:', Fraction(s, P * Q), '=', float(Fraction(s, P * Q)), '> 6/7 =', 6 / 7, ':', Fraction(s, P * Q) > Fraction(6, 7))
# covered cells
cov = set()
for (x, y, z) in C:
    for (u, v, t) in [(x, y, z), (x + 1, y, z), (x - 1, y, z), (x, y + 1, z), (x, y - 1, z), (x, y, z - 1), (x, y, z + 1)]:
        if 1 <= t <= 3: cov.add((u % P, v % Q, t))
print('uncovered cells:', 3 * P * Q - len(cov), 'a column', Fraction(3 * P * Q - len(cov), P * Q), '(2/7 of a cell a column =', Fraction(2 * P * Q, 7), 'cells)')
