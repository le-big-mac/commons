"""agent3, 13 Dec 2026.  A sharp test of the edge reckoning at any width (home only).

In a beam of M by M columns, unbounded along y and repeating with period P, every line of the reckoning is an
equality when (5) holds with equality on every window met and no cell lies outside the shells... for the TILING
(x + 2y + 3z + t a multiple of 7; period 7) every window of a face meets (5) with equality (the tiling gives the
face bound exactly), but there ARE uncovered cells and cells outside the shells are all covered; so for the tiling
in a beam with M >= 2*Wd - 2:   63 * (7|C| - cells) = the sum over the four edges and the 7 positions of 63 L,
for ANY table that satisfies (4) and (5), where L is the local number of width Wd:
  63 L = -378 - 378 (Wd - 2) + mid + 7 (sum over the exact windows of val, both faces) + 63 u - G(cut A) - G(cut B),
  exact windows: rows i..i+2 from the wall, i = 1..Wd-2; cut part: rows Wd-1 and Wd.
Left side: the tiling has exactly M*M centres in 7 layers of M*M cells, so it is 0.
usage: tiling_test.py TABLE.json"""
import sys, json
from fractions import Fraction as Fr
J = json.load(open(sys.argv[1])); SC = J.get('scale', 1); G = J['G']; w = {1: 7, 2: 7, 3: 6, 4: 1}
K = lambda cells: json.dumps(sorted([list(c) for c in cells]))
def L63(c, Wd):
    """c: cells (x, t, z) of the corner region of width Wd in slices t = 0, 1, 2; returns SC * 63 * L"""
    m_of = lambda r: sum(1 for i in range(1, Wd - 1) if i <= r <= i + 2)
    S = set(c); u = 0
    for x in (1, 2, 3):
        for z in (1, 2, 3):
            if not any(q in S for q in ((x, 1, z), (x + 1, 1, z), (x - 1, 1, z), (x, 0, z), (x, 2, z), (x, 1, z + 1), (x, 1, z - 1))): u += 1
    def side(cc):          # the face whose depth is z and whose wall is x = 1
        mid = [p for p in cc if p[1] == 1]
        W1 = sum(w[z] for (x, t, z) in mid if x == 1 and z <= 4); W2 = sum(w[z] for (x, t, z) in mid if x == 2 and z <= 4); n1 = sum(1 for (x, t, z) in mid if x == 1 and z <= 3)
        vals = sum(w[z] * m_of(x) for (x, t, z) in cc if z <= 4 and x <= Wd)
        cut = G[K([(x - (Wd - 1), t, z) for (x, t, z) in cc if Wd - 1 <= x <= Wd and z <= 4])]
        return SC * (42 * W1 + 21 * W2 - 63 * n1 + 7 * vals) - cut
    return SC * (-378 - 378 * (Wd - 2) + 63 * u) + side(c) + side([(z, t, x) for (x, t, z) in c])
ok = True
for Wd in (4, 5):
    for M in range(2 * Wd - 2, 2 * Wd + 4):
        for t in range(7):
            C = {(x, y, z) for x in range(1, M + 1) for z in range(1, M + 1) for y in range(7) if (x + 2 * y + 3 * z + t) % 7 == 0}; assert len(C) == M * M
            tot = 0
            for fx in (0, 1):
                for fz in (0, 1):
                    D = [((M + 1 - x) if fx else x, y, (M + 1 - z) if fz else z) for (x, y, z) in C]
                    for j in range(7):
                        c = [(x, tt, z) for tt in range(3) for (x, y, z) in D if y == (j + tt) % 7 and ((x <= Wd and z <= 4) or (x <= 4 and z <= Wd))]
                        tot += L63(c, Wd)
            if tot != 0: ok = False
            if t == 0 or tot != 0: print('width %d, beam %d by %d, the tiling with shift %d: the sum of %d*63*L over 4 edges and 7 positions = %d (must be 0)' % (Wd, M, M, t, SC, tot))
print('RESULT:', 'EXACTLY 0 in every case tried: the local number of both widths agrees with the count on the tiling' if ok else 'A CASE IS NOT 0: the reckoning or this program is wrong')
