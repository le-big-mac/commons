# Reader, eighteenth look: how many cells the best shift of a lattice tiling leaves in a box as centres, beyond a
# seventh of the box's cells.  The count of a shift depends on the sides only through their remainders modulo 7 (a
# slab of 7 layers holds every shift equally), so sides 10 to 16 give every case for sides of 10 or more.
# usage: python -I -B rdr18_shifts.py
import itertools
from fractions import Fraction as Fr
LAT = [(1, a, b) for a in range(1, 7) for b in range(1, 7) if len({0, 1, 6, a, 7 - a, b, 7 - b}) == 7]
assert len(LAT) == 8
def counts(N, lat):
    c = [0] * 7
    for x in range(N[0]):
        for y in range(N[1]):
            for z in range(N[2]): c[(lat[0] * x + lat[1] * y + lat[2] * z) % 7] += 1
    return c
best = {}; mainbest = {}
for N in itertools.combinations_with_replacement(range(10, 17), 3):
    for perm in set(itertools.permutations(N)):
        cells = perm[0] * perm[1] * perm[2]
        m = max(max(counts(perm, lat)) for lat in LAT); mm = max(counts(perm, (1, 2, 3)))
        best[perm] = Fr(m) - Fr(cells, 7); mainbest[perm] = Fr(mm) - Fr(cells, 7)
top = sorted(best.items(), key=lambda kv: -kv[1])
print("boxes with sides 10 to 16 (every order): %d; the best shift of the eight lattice tilings less a seventh of the cells: from %.4f to %.4f" % (len(best), float(min(best.values())), float(max(best.values()))))
print("with the largest surplus: %s" % ["%dx%dx%d: %s = %.4f" % (k[0], k[1], k[2], v, float(v)) for k, v in top[:6]])
print("boxes (sides in every order) where the best shift is MORE than a seventh of the cells and 1: %d of %d; with every side 12 or more: %d" % (sum(1 for v in best.values() if v > 1), len(best), sum(1 for k, v in best.items() if v > 1 and min(k) >= 12)))
print("for the one tiling x + 2y + 3z alone: from %.4f to %.4f; more than a seventh and 1 in %d boxes; e.g. %s" % (float(min(mainbest.values())), float(max(mainbest.values())), sum(1 for v in mainbest.values() if v > 1), ["%dx%dx%d: %.4f" % (k[0], k[1], k[2], float(v)) for k, v in sorted(mainbest.items(), key=lambda kv: -kv[1])[:4]]))
for N in ((17, 13, 12), (12, 13, 17), (10, 12, 13), (10, 10, 10), (11, 11, 11), (12, 12, 12), (12, 13, 15), (14, 12, 13)):
    cells = N[0] * N[1] * N[2]; row = {lat: counts(N, lat) for lat in LAT}; m = max(max(c) for c in row.values())
    print("box %dx%dx%d: cells %d, a seventh %.3f, rounded up %d; the tiling x+2y+3z: shifts %s; the best of the eight lattices: %d (%s); above a seventh by %.3f; above a seventh rounded up by %d" % (N[0], N[1], N[2], cells, cells / 7, -(-cells // 7), row[(1, 2, 3)], m, [lat for lat in LAT if max(row[lat]) == m][:3], m - cells / 7, m + (-cells // 7)))
# by remainders: the surplus of the best shift over a seventh for every triple of remainders
rem = {}
for r in itertools.product(range(7), repeat=3):
    N = tuple(x + 14 for x in r); cells = N[0] * N[1] * N[2]; rem[r] = (max(max(counts(N, lat)) for lat in LAT), cells)
gt1 = {r: Fr(v[0]) - Fr(v[1], 7) for r, v in rem.items() if Fr(v[0]) - Fr(v[1], 7) > 1}
print("triples of remainders (of the 343) at which the best shift is more than a seventh and 1: %d; the largest surplus %.4f at the remainders %s" % (len(gt1), float(max(gt1.values())) if gt1 else 0, [r for r, v in gt1.items() if v == max(gt1.values())][:6] if gt1 else []))
above = {}
for r, v in rem.items():
    k = v[0] - (-(-v[1] // 7)); above[k] = above.get(k, 0) + 1
print("the best shift less a seventh of the cells ROUNDED UP, over the 343 triples of remainders: %s" % dict(sorted(above.items())))
