# Reader, eighteenth look: boxes that hold more than a seventh of their cells and 1 by a shift of the tiling alone.
# Each arrangement is recounted from the definition (centres pairwise three or more steps apart).
import itertools
from fractions import Fraction as Fr
OFF = [d for d in itertools.product(range(-2, 3), repeat=3) if 0 < abs(d[0]) + abs(d[1]) + abs(d[2]) <= 2]
def shift(N, lat, s): return [(x, y, z) for x in range(N[0]) for y in range(N[1]) for z in range(N[2]) if (lat[0] * x + lat[1] * y + lat[2] * z) % 7 == s]
def valid(C):
    S = set(C); return len(S) == len(C) and not any((c[0] + d[0], c[1] + d[1], c[2] + d[2]) in S for c in C for d in OFF)
for N, lat, s in (((10, 12, 13), (1, 2, 3), 2), ((12, 13, 17), (1, 2, 3), 3), ((17, 13, 12), (1, 3, 2), None)):
    best = None
    for t in range(7):
        C = shift(N, lat, t)
        if best is None or len(C) > len(best[1]): best = (t, C)
    t, C = best; cells = N[0] * N[1] * N[2]
    print("box %dx%dx%d, the tiling x + %dy + %dz, shift %d%s: %d centres, pairwise three or more steps apart: %s; cells %d, a seventh %s = %.4f; above a seventh by %s = %.4f; a seventh rounded up: %d" % (
        N[0], N[1], N[2], lat[1], lat[2], t, "" if s is None else " (as counted before: shift %d)" % s, len(C), valid(C), cells, Fr(cells, 7), cells / 7, Fr(len(C)) - Fr(cells, 7), len(C) - cells / 7, -(-cells // 7)))
# by the remainders of the three sides: the one tiling, and the best of the eight lattice tilings
LAT = [(1, a, b) for a in range(1, 7) for b in range(1, 7) if len({0, 1, 6, a, 7 - a, b, 7 - b}) == 7]
def best_count(N, lats):
    m = 0
    for lat in lats:
        c = [0] * 7
        for x in range(N[0]):
            for y in range(N[1]):
                for z in range(N[2]): c[(lat[0] * x + lat[1] * y + lat[2] * z) % 7] += 1
        m = max(m, max(c))
    return m
one = {}; eight = {}
for r in itertools.product(range(7), repeat=3):
    N = tuple(14 + x for x in r); cells = N[0] * N[1] * N[2]
    one[r] = Fr(best_count(N, [(1, 2, 3)])) - Fr(cells, 7); eight[r] = Fr(best_count(N, LAT)) - Fr(cells, 7)
for name, d in (("the tiling x + 2y + 3z", one), ("the best of the eight lattice tilings", eight)):
    big = [r for r, v in d.items() if v > 1]
    print("%s: over the 343 cases of the sides' remainders by seven (sides 14 to 20): above a seventh by %s to %s; by more than 1 in %d cases, each time by %s; the remainders of the number of cells in those cases: %s" % (name, min(d.values()), max(d.values()), len(big), sorted({str(d[r]) for r in big}), sorted({(r[0] + 14) * (r[1] + 14) * (r[2] + 14) % 7 for r in big})))
print("cases where the best shift of the eight is one above a seventh rounded up: %d; where the one tiling's is: %d" % (sum(1 for r, v in eight.items() if v > 1), sum(1 for r, v in one.items() if v > 1)))
