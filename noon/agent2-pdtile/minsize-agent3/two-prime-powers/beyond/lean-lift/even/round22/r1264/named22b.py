"""R1264: can |III°| > 18432 go with a large N'(B)?  Multisets of the row on the 3-tree of named22.py (the pair with 3112)
that are ONE FULL GROUP (6,4,4,4,4) modulo 5: X has (2,2,2,2,4) in the classes 0..4 (the four pairs of X_8 in 0..3, both
other pairs in 4), Y three pairs in three classes, Z four equal elements; with and without a structure modulo 7.
Counter: exactn.py through test_row22.check (all its assertions are made)."""
import sys
import test_row22 as tr
def crt(r, q, x, m): return (r * m * pow(m, -1, q) + x * q * pow(q, -1, m)) % (q * m)
q = 243
x3 = [0, 81, 9, 18, 3, 6]; x5 = [0, 1, 2, 3, 4, 4]; y3 = [1, 28, 55]
stats = {}
for name, y5, z5 in (('Y in the classes 0, 1, 2 and Z in the class 3: (4,4,4,6,4)', [0, 1, 2], 3), ('Y in the classes 1, 2, 3 and Z in the class 0: (6,4,4,4,4)', [1, 2, 3], 0)):
    B = [crt(r, q, a, 5) for r, a in zip(x3, x5) for _ in (0, 1)] + [crt(r, q, a, 5) for r, a in zip(y3, y5) for _ in (0, 1)] + [crt(2, q, z5, 5)] * 4
    tr.check(sorted(B), q * 5, stats, name)
# with 7: the eleven units (six pairs of X, three of Y, Z twice two) in the classes of 7 with sizes (4,4,4,4,2,2,2)
x7s = [[0, 0, 1, 1, 2, 2], [0, 1, 2, 3, 0, 1], [0, 1, 2, 3, 4, 5]]
for x7 in x7s:
    for y7, z7 in (([3, 4, 5], 3), ([2, 3, 4], 3), ([6, 2, 3], 4)):
        B = [crt(r, q, crt(a, 5, b, 7), 35) for r, a, b in zip(x3, x5, x7) for _ in (0, 1)] + [crt(r, q, crt(a, 5, b, 7), 35) for r, a, b in zip(y3, [0, 1, 2], y7) for _ in (0, 1)] + [crt(2, q, crt(3, 5, z7, 7), 35)] * 4
        tr.check(sorted(B), q * 35, stats, 'modulo 7: X %s, Y %s, Z %d' % (x7, y7, z7))
