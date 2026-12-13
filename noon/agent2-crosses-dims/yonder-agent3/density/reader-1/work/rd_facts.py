# Reader: the side facts of sections 1 and 6, from the definitions (no use of the author's facts.py).
from fractions import Fraction
import itertools

def torus_d(p, q, P, Q):
    dx = abs(p[0] - q[0]) % P; dx = min(dx, P - dx)
    dy = abs(p[1] - q[1]) % Q; dy = min(dy, Q - dy)
    return dx + dy + abs(p[2] - q[2])

def study(name, centres, P, Q, h, layers_of_interest=None):
    """centres: set of (x, y, z) with 0 <= x < P, 0 <= y < Q, 1 <= z <= h; the arrangement repeats with periods P, Q"""
    C = sorted(centres)
    assert all(0 <= x < P and 0 <= y < Q and 1 <= z <= h for (x, y, z) in C) and len(set(C)) == len(C)
    assert P >= 3 and Q >= 3
    close = sum(1 for i in range(len(C)) for j in range(i) if torus_d(C[i], C[j], P, Q) < 3)
    cover = {}
    for (x, y, z) in C:
        cross = [(x, y, z), ((x + 1) % P, y, z), ((x - 1) % P, y, z), (x, (y + 1) % Q, z), (x, (y - 1) % Q, z)]
        if z - 1 >= 1: cross.append((x, y, z - 1))
        if z + 1 <= h: cross.append((x, y, z + 1))
        for c in cross:
            cover[c] = cover.get(c, 0) + 1
    twice = sum(1 for v in cover.values() if v > 1)
    unc = [(x, y, z) for x in range(P) for y in range(Q) for z in range(1, h + 1) if (x, y, z) not in cover]
    by_layer = [sum(1 for c in C if c[2] == z) for z in range(1, h + 1)]
    unc_by_layer = [sum(1 for c in unc if c[2] == z) for z in range(1, h + 1)]
    print('%s: periods %d, %d; h = %d; centres %d (a column: %s; by layer %s); pairs fewer than 3 steps apart: %d; cells covered twice: %d; '
          'uncovered %d (a column: %s; by layer %s)' % (name, P, Q, h, len(C), Fraction(len(C), P * Q), by_layer, close, twice,
                                                         len(unc), Fraction(len(unc), P * Q), unc_by_layer))
    return len(C), len(unc), unc_by_layer

print('(a) the tiling x + 2y + 3z = 0 mod 7')
# whole grid: the seven cells of a cross have seven different values of x + 2y + 3z mod 7
vals = sorted((dx + 2 * dy + 3 * dz) % 7 for (dx, dy, dz) in [(0, 0, 0), (1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)])
print('    values of x + 2y + 3z mod 7 over a cross:', vals, '(all seven: each cell of the grid lies in exactly one cross)')
for h in range(1, 11):
    T = set((x, y, z) for x in range(7) for y in range(7) for z in range(1, h + 1) if (x + 2 * y + 3 * z) % 7 == 0)
    n, u, ubl = study('    tiling', T, 7, 7, h)
    assert Fraction(n, 49) == Fraction(h, 7) and Fraction(u, 49) == Fraction(2, 7)
    if h >= 4:
        assert Fraction(sum(ubl[:3]), 49) == Fraction(1, 7)
print('    for every h from 1 to 10: h/7 of a centre a column, 2/7 uncovered; for h >= 4: 1/7 of it in layers 1 to 3')

print('(b) one and two layers')
A = set((x, y, 1) for x in range(5) for y in range(5) if (x + 2 * y) % 5 == 0)
study('    x + 2y = 0 mod 5', A, 5, 5, 1)
B = set((x, y, z) for x in range(6) for y in range(6) for z in (1, 2) if (x + 2 * y + 3 * z) % 6 == 0)
study('    x + 2y + 3z = 0 mod 6', B, 6, 6, 2)

print('(c) the two-layer packing standing in a thicker slab')
for h in (3, 4, 5, 6):
    n, u, ubl = study('    two-layer packing', B, 6, 6, h)
    assert ubl[0] == 0 and ubl[1] == 0

print('(e) the arrangement of section 6 on 6 by 7 columns, from the picture in the note (rows from the top)')
pic = """. 2 . 1 . 3
1 . 3 . 2 .
3 . 1 . . .
. 2 . 3 1 .
1 . . . . 3
. 3 1 . 2 .
. . . 3 . 1"""
rows = [r.split() for r in pic.split('\n')]
assert len(rows) == 7 and all(len(r) == 6 for r in rows)
E = set()
for i, r in enumerate(rows):
    y = 6 - i
    for x, ch in enumerate(r):
        if ch != '.':
            E.add((x, y, int(ch)))
n, u, ubl = study('    picture', E, 6, 7, 3)
# least distance with wrapping
C = sorted(E)
print('    least distance between two centres (with wrapping):', min(torus_d(C[i], C[j], 6, 7) for i in range(len(C)) for j in range(i)))
# rows from the bottom instead (the picture turned over) is an arrangement too?
E2 = set((x, 6 - y, z) for (x, y, z) in E)
study('    picture read from the bottom', E2, 6, 7, 3)
# does a tiling of the whole grid by crosses of the kind x + 2y + 3z repeat with periods 6 and 7?  (all 48 turned forms)
fits = 0
for perm in itertools.permutations((1, 2, 3)):
    for signs in itertools.product((1, -1), repeat=3):
        cx, cy, cz = (perm[0] * signs[0], perm[1] * signs[1], perm[2] * signs[2])
        if (6 * cx) % 7 == 0 and (7 * cy) % 7 == 0:
            fits += 1
print('    turned and mirrored forms of the tiling that repeat with periods 6 and 7 (of 48):', fits)
# is the picture's arrangement a tiling in disguise?  by-layer counts 7, 4, 7 are not 6, 6, 6: no.
# the lopsided sum 3 a1 + 2 a2 + a3 of section 6 for the picture, both ways up
bl = [sum(1 for c in E if c[2] == z) for z in (1, 2, 3)]
print('    3*a1 + 2*a2 + a3 over the block:', 3 * bl[0] + 2 * bl[1] + bl[2], 'of', 6 * 7, '=', Fraction(3 * bl[0] + 2 * bl[1] + bl[2], 42), '(6/7 is the lopsided bound)')
