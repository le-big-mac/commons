# pa_variant.py -- checks copy of the second look.  Lemma C (1) of the revised text words the set with "not both of sum 0";
# R1064's Remark E3 / R1084's Lemma A108 have "sums not adding up to 0".  Both sets counted on R1064's two pairs of Remark E3
# and on the two planted starts of the first look.
import sys
import numpy as np
sys.path.insert(0, '../counts')
from zc20 import bad_at, divisors, popcount
def run(n, X, Y, label):
    a3 = 0; n1 = n
    while n1 % 3 == 0: n1 //= 3; a3 += 1
    es = divisors(n1); U = X + Y
    j0 = next(j for j in range(1, a3 + 1) if len(set(b % 3**j for b in U)) > 1)
    bX = {d: bad_at(list(X), d, 5) for d in divisors(n)}; bY = {d: bad_at(list(Y), d, 3) for d in divisors(n)}
    idx = np.arange(1 << 16, dtype=np.int64); ix = idx & 1023; iy = idx >> 10
    sx = 2 * popcount(ix) - 10; sy = 2 * popcount(iy) - 6
    PA = np.zeros(1 << 16, dtype=bool)
    for v in range(j0 + 1, a3 + 1):
        for e in es:
            d = 3**v * e
            PA |= (bX[d][ix] & bY[d][iy]) & ~(bX[e][ix] & bY[e][iy])
    a = int((PA & (sx + sy != 0)).sum()); b = int((PA & ~((sx == 0) & (sy == 0))).sum())
    print(f"{label} on Z_{n}: sums not adding up to 0: {a}; not both of sum 0: {b}; the second at most 828: {b <= 828}")
run(31185, [0, 0, 29106, 29106, 27027, 27027, 7623, 7623, 9009, 9009], [1540, 12475, 6160, 17095, 30625, 1870], "E3 pair (820)")
run(6891885, [0, 0, 1837836, 1837836, 3675672, 3675672, 4747743, 4747743, 1225224, 1225224], [4959955, 1540540, 5432350, 2854930, 3024385, 157795], "E3 pair (828)")
run(13365, [0, 10935, 11475, 9045, 4635, 2205, 12645, 10215, 1485, 6831], [8830, 6400, 12880, 7777, 8668, 649], "planted start")
run(93555, [0, 51030, 91665, 49140, 44730, 2205, 39375, 90405, 41580, 60291], [35560, 86590, 12880, 7777, 88858, 14014], "planted start with 7")
