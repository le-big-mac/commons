# refcount.py -- referee n1a, second look: Remark N10 (4) and (2) held against counts of EVERY signing
# of multisets on Z_25 (badness by the value of the signed sum at roots of unity of order 25, 5, 1;
# complex floating point, a sum counts as 0 below 1e-9).  Usage: refcount.py
import numpy as np, cmath, math
from fractions import Fraction as F
from math import comb


def P(n, u):
    return F(comb(n, (n + u) // 2), 2 ** n) if (n + u) % 2 == 0 and abs(u) <= n else F(0)


def prod_a(cells):
    out = F(1)
    for sizes in cells:
        occ = [n for n in sizes if n > 0]
        if len(occ) == 5:
            a = sum(math.prod(P(n, u) for n in occ) for u in range(-max(occ), max(occ) + 1))
        else:
            a = math.prod(P(n, 0) for n in occ)
        out *= a
    return out


def count(cells):
    elems = []
    for c, sizes in enumerate(cells):
        for j, n in enumerate(sizes):
            elems += [(c + 5 * j) % 25] * n
    m = len(elems)
    assert m <= 20 and len(cells) <= 5
    idx = np.arange(2 ** m, dtype=np.int64)
    S25 = np.zeros(2 ** m, dtype=np.complex128)
    S5 = np.zeros(2 ** m, dtype=np.complex128)
    S1 = np.zeros(2 ** m, dtype=np.float64)
    for i, b in enumerate(elems):
        sg = (((idx >> i) & 1) * 2 - 1).astype(np.float64)
        S25 += sg * cmath.exp(2j * math.pi * b / 25)
        S5 += sg * cmath.exp(2j * math.pi * b / 5)
        S1 += sg
    bad25 = np.abs(S25) < 1e-9
    bad5 = np.abs(S5) < 1e-9
    bad1 = np.abs(S1) < 1e-9
    return m, int(bad25.sum()), int((bad25 & ~bad1).sum()), int((bad25 & ~bad1 & ~bad5).sum())


S = (1, 1, 1, 1, 1)
cases = [
    ('hypothesis holds', [S, S]),
    ('hypothesis holds', [S, (1, 1, 1, 1, 3)]),
    ('hypothesis holds', [S, S, (2,)]),
    ('hypothesis holds', [S, S, (2,), (2,)]),
    ('hypothesis holds', [S, S, (2,), (2,), (2,)]),
    ('hypothesis holds', [S, (1, 1, 1, 3, 3)]),
    ('hypothesis holds', [S, (1, 1, 1, 1, 3), (2, 2)]),
    ('hypothesis holds', [(1, 1, 3, 3, 3), S, (4,)]),
    ('hypothesis holds (the 924 of 1848)', [S, (1, 1, 1, 1, 11)]),
    ('hypothesis holds', [(1, 1, 1, 1, 5), (1, 1, 1, 1, 5)]),
    ('NOT: an odd cell without a single', [(3, 3, 3, 3, 3), S]),
    ('NOT: a further cell is full', [S, S, (2, 2, 2, 2, 2)]),
    ('NOT: four odd cells', [S, S, S, S]),
]
nh = nok = 0
for lab, cells in cases:
    m, nbad, nb1, nd = count(cells)
    pa = prod_a(cells)
    half = pa * 2 ** (m - 1)
    full = pa * 2 ** m
    ok = (F(nb1) == half)
    if lab.startswith('hypothesis'):
        nh += 1
        nok += ok
        assert nbad == full and ok, (cells, nbad, nb1, full)
    print('%-36s %-48s m = %2d: bad at 25: %6d (2^m prod a = %s); bad at 25 and not at 1: %6d; 2^(m-1) prod a = %s; equal: %s; n_25 = %d' % (
        lab, str(cells), m, nbad, full, nb1, half, ok, nd))
print('lists with the hypothesis of Remark N10 (4): %d; identity holds at %d (asserted, with "bad at 25" = 2^m prod a)' % (nh, nok))
