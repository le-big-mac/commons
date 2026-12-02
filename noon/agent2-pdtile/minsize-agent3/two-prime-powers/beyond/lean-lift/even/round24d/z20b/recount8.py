"""Z20b, last replacements: four multisets of the referees' second reports, counted again by my counter (lib3.py on zcnt.py,
exact, all 2^20 signings, every divisor).
(1), (2): classes of the row (10,6,4) with |Y_E(C)| = 8 and |Z(C)| = 26648 (referee z20ba's on Z_5775, referee z20bb's on
Z_28875): the 3-split, the sizes modulo 5, |Y_E(C)| (signings of Y(C) with a pair of unequal sums of the kind E), |Y(C)|, |Z(C)|.
(3), (4): referee z20bb's two further classes with classes of odd sizes, on Z_3675: the 3-split, the sizes modulo 5, |Y(C)|,
the signings of Y(C) by witness divisor, and the pairs of the kind E.
usage: recount8.py"""
import sys
import numpy as np
from lib3 import *
S = Signings(20)
def look(name, C, n, expect):
    r = study(C, n, S); K = r['K']; Y = r['Y']; cs = r['csum']
    sizes5 = sorted((sum(1 for b in C if b % 5 == q) for q in range(5)), reverse=True)
    yE = 0; pairsE = 0
    for c in Y:
        e = signs_of(int(c), 20); a = [int(cs[t][c]) for t in range(3)]; anyE = False
        for s in range(3):
            for t in range(s + 1, 3):
                if a[s] != a[t] and kindE([C[k] for k in K[s] + K[t]], [e[k] for k in K[s]] + [-e[k] for k in K[t]], n): anyE = True; pairsE += 1
        yE += anyE
    wit = {d: int(w[Y].sum()) for d, w in r['wit'].items() if len(Y) and w[Y].any()}
    row = tuple(len(k) for k in K); nZ = int(r['Z'].sum())
    print('%s %s on Z_%d: 3-split %s, sizes modulo 5 %s, |Y(C)| = %d, |Y_E(C)| = %d (pairs of the kind E: %d), signings of Y(C) by witness divisor 3^j e: %s, |Z(C)| = %d'
          % (name, C, n, row, sizes5, len(Y), yE, pairsE, wit, nZ), flush=True)
    assert (row, len(Y) if expect[1] is not None else None, yE, nZ if expect[3] is not None else None) == (expect[0], expect[1], expect[2], expect[3]), expect
look("referee z20ba's class with 8", [4518, 2175, 3330, 5343, 4518, 2835, 2835, 690, 426, 426, 4243, 3880, 2692, 5167, 5167, 5167, 5651, 4001, 5090, 1625], 5775, ((10, 6, 4), None, 8, 26648))
look("referee z20bb's first further class", [1285, 3490, 2020, 2755, 550, 2510, 3245, 305, 1040, 1775, 3006, 3006, 556, 556, 3042, 592, 1817, 948, 2173, 3398], 3675, ((9, 7, 4), 48, 0, None))
look("referee z20bb's second further class", [425, 1160, 3365, 2030, 1895, 3500, 1895, 1895, 425, 3591, 3591, 1141, 1141, 2847, 2847, 2847, 2847, 348, 1573, 2798], 3675, ((10, 7, 3), 864, 0, None))
look("referee z20bb's class with 8", [2500, 3888, 4656, 5352, 7505, 10281, 10975, 12513, 12515, 13281, 16750, 16750, 16750, 16975, 16977, 21138, 21906, 23135, 25220, 28602], 28875, ((10, 6, 4), None, 8, 26648))
