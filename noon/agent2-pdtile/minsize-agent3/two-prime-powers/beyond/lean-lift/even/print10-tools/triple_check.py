# Exact rank over Q of a set of 105th roots of unity: three lines through 0 with the point 0 removed.
# Reads no download.
import sys
from fractions import Fraction
sys.path.insert(0, sys.argv[1])
from st_check import cyclo, rem

def rank(rows):
    rows = [[Fraction(x) for x in r] for r in rows]
    rk = 0
    ncol = len(rows[0])
    for c in range(ncol):
        piv = next((i for i in range(rk, len(rows)) if rows[i][c] != 0), None)
        if piv is None:
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        for i in range(len(rows)):
            if i != rk and rows[i][c] != 0:
                f = rows[i][c] / rows[rk][c]
                rows[i] = [a - f * b for a, b in zip(rows[i], rows[rk])]
        rk += 1
    return rk

def vec(y, g, phi):
    poly = [0] * (g + 1)
    poly[y % g] = 1
    return rem(poly, phi)

g = 105
phi = cyclo(g)
lines = {p: sorted({(g // p) * t % g for t in range(p)}) for p in (3, 5, 7)}
T = sorted(set().union(*lines.values()))
for name, O in (("three lines through 0, point 0 kept", T), ("three lines through 0, point 0 removed", [y for y in T if y != 0])):
    r = rank([vec(y, g, phi) for y in O])
    print(name, ": points", len(O), "rank", r, "relations", len(O) - r, "; 1 + sum(p-2) =", 1 + 1 + 3 + 5)
# two lines (3 and 5) through 0 with and without 0, inside Z_105
T2 = sorted(set(lines[3]) | set(lines[5]))
for name, O in (("3-line and 5-line, 0 kept", T2), ("3-line and 5-line, 0 removed", [y for y in T2 if y != 0])):
    r = rank([vec(y, g, phi) for y in O])
    print(name, ": points", len(O), "rank", r, "relations", len(O) - r, "; 1 + sum(p-2) =", 1 + 1 + 3)
