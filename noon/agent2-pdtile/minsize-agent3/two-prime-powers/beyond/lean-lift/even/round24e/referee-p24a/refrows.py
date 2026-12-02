# Referee's test of Statement C and of the counts of Remark 7 on multisets of twenty-four elements,
# over all 16777216 signings, divisor by divisor, meeting two halves (refcount.bad24).
import sys, time, json
import numpy as np
from math import comb
import refcount as rc

NP = {8: 0, 10: 2, 12: 8, 14: 34, 16: 136, 18: 544}
LEM = {(16, 6): 55384, (14, 8): 52324, (12, 10): 56816}
Z = lambda r: comb(r, r // 2)


def pairs_xy(X, Y, n, j0):
    tX = rc.bad_table(X, n)
    tY = rc.bad_table(Y, n)
    P = np.zeros((1 << len(X), 1 << len(Y)), dtype=bool)
    Q = np.zeros((1 << len(X), 1 << len(Y)), dtype=bool)
    for d in tX:
        if tX[d].any() and tY[d].any():
            o = np.outer(tX[d], tY[d])
            P |= o
            if rc.v3(d) > j0:
                Q |= o
    both0 = np.outer(tX[1], tY[1])
    P &= ~both0
    Q &= ~both0
    return int(P.sum()), int(Q.sum())


def check(B, n, label, expect=None):
    t0 = time.time()
    B = list(B)
    m = len(B)
    assert m == 24
    j0, s, parts = rc.split3(B, n)
    assert s in ((16, 6, 2), (14, 8, 2), (12, 10, 2)), s
    x, y = s[0], s[1]
    Xi, Yi, Zi = parts
    N = 1 << m
    bad = np.zeros(N, dtype=bool)
    Nn = np.zeros(N, dtype=bool)
    low = np.zeros(N, dtype=bool)
    II = np.zeros(N, dtype=bool)
    III = np.zeros(N, dtype=bool)
    F0 = None
    perd = []
    for d, mark in rc.bad24(B, n):
        v = rc.v3(d)
        c = int(mark.sum())
        perd.append((d, c))
        if d == 1:
            F0 = mark.copy()
        bad |= mark
        if v == 0:
            Nn |= mark
        elif v < j0:
            low |= mark
        elif v == j0:
            II |= mark
        else:
            III |= mark
    total = int(bad.sum())
    assert int(F0.sum()) == comb(24, 12)
    sx = rc.class_sum24(m, Xi)
    sy = rc.class_sum24(m, Yi)
    sz = rc.class_sum24(m, Zi)
    assert not (low & ~Nn).any(), 'Lemma T (T<) fails'
    alleq = (sx == sy) & (sy == sz)
    E = alleq & (sx != 0)
    nE = int(E.sum())
    assert nE == 2 * comb(x, x // 2 + 1) * comb(y, y // 2 + 1), 'C2'
    EinII = not (E & ~II).any()
    Sp = II & ~F0 & ~alleq
    nS = int(Sp.sum())
    c3 = NP[x + 2] * Z(y) + NP[y + 2] * Z(x) + NP[x + 2] * NP[y + 2] // 2
    SX = Sp & (sy == sz) & (sx != sz)
    SY = Sp & (sx == sz) & (sy != sz)
    SZ = Sp & (sz != sx) & (sz != sy)
    nSX, nSY, nSZ = int(SX.sum()), int(SY.sum()), int(SZ.sum())
    assert nSX + nSY + nSZ == nS
    assert nSX <= NP[x + 2] * Z(y) and nSY <= NP[y + 2] * Z(x) and nSZ <= NP[x + 2] * NP[y + 2] // 2, ('C3 terms', nSX, nSY, nSZ)
    assert nS <= c3, 'C3'
    NPB = Nn & ~F0
    nNP = int(NPB.sum())
    assert nNP <= 30928, 'N24'
    III0 = III & ~F0
    nIII = int(III0.sum())
    cover = E | Sp | III0 | NPB
    assert not (bad & ~F0 & ~cover).any(), 'C1'
    X = [B[k] for k in Xi]
    Y = [B[k] for k in Yi]
    pall, phigh = pairs_xy(X, Y, n, j0)
    assert nIII <= 2 * pall, 'C4'
    assert pall <= LEM[(x, y)], 'lemma'
    out0 = total - comb(24, 12)
    onlyS = int((Sp & ~E & ~III0 & ~NPB).sum())
    nIIIo = int((III0 & ~NPB).sum())
    print('%s: Z_%d, first split (%s, %s), %d bad signings%s; outside F_0: %d' % (
        label, n, j0, s, total, '' if expect is None else (' (the text: %d: %s)' % (expect, 'EQUAL' if expect == total else 'DIFFERENT')), out0))
    print('   |E| = %d (the formula; E inside II: %s); |S\'| = %d <= %d (C3), by pattern: %d <= %d, %d <= %d, %d <= %d; of S\' outside E, III, N\'(B): %d'
          % (nE, EinII, nS, c3, nSX, NP[x + 2] * Z(y), nSY, NP[y + 2] * Z(x), nSZ, NP[x + 2] * NP[y + 2] // 2, onlyS))
    print('   |III \\ F_0| = %d (outside N\'(B): %d); pairs of (X, Y) by the definition: %d; at common d with v_3(d) > j_0: %d; twice: %d and %d; (C4) holds; the lemma\'s number %d'
          % (nIII, nIIIo, pall, phigh, 2 * pall, 2 * phigh, LEM[(x, y)]))
    print('   |N\'(B)| = %d; the cover (C1) holds as sets; Lemma T (T<) holds; sum of the four bounds here: %d + %d + %d + %d = %d >= %d; %d seconds'
          % (nNP, nE, nS, nIII, nNP, nE + nS + nIII + nNP, out0, time.time() - t0), flush=True)
    return total


def pairs_to_B(p):
    return sorted(list(p) + list(p))


if __name__ == '__main__':
    what = sys.argv[1]
    if what == 'known':
        check(pairs_to_B([19, 732, 783, 2189, 3169, 3186, 5187, 6240, 6319, 6561, 6810, 8268]), 8505, 'best known (16,6,2)', 3175892)
        check(pairs_to_B([540, 3178, 3651, 4374, 4401, 5348, 5833, 6807, 7048, 7543, 7779, 7782]), 8505, 'best known (14,8,2)', 3160508)
        check(pairs_to_B([6, 1243, 1513, 1703, 2679, 3898, 4618, 4620, 5589, 5832, 5835, 8038]), 8505, 'best known (12,10,2)', 3152876)
    elif what == 'new':
        check([2679, 2679, 4618, 4618, 10208, 10208, 13125, 13125, 18253, 18253, 25048, 25048, 27028, 27028, 29413, 29413, 31104, 31104, 31350, 31350, 34026, 34026, 39852, 39852],
              42525, 'the text\'s (12,10,2) on Z_42525, twelve pairs', 3154028)
        check([1243, 1513, 2679, 2679, 5832, 5832, 9748, 10018, 10208, 16543, 17016, 17016, 21628, 21628, 21630, 21630, 29413, 31104, 31104, 35723, 37918, 39855, 39855, 42058],
              42525, 'the text\'s (12,10,2) on Z_42525, the walk\'s multiset', 3154028)
        check([3178, 3178, 3651, 3651, 4401, 4401, 7779, 7779, 12879, 12879, 14338, 14338, 16048, 16048, 17550, 17550, 22358, 22358, 40827, 40827, 41068, 41068, 41802, 41802],
              42525, 'the text\'s (14,8,2) on Z_42525', 3161372)
    elif what == 'file':
        for line in open(sys.argv[2]):
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            rec = json.loads(line)
            check(rec['B'], rec['n'], rec['label'], rec.get('expect'))
    print('refrows.py %s: no assertion failed' % what)
