# Referee: the exact largest share F_k(m) of the signings new at a divisor of pattern 5 with k cells,
# over ALL lists of class sizes (prod A_c - prod B_c; exact integers), against the bound that tau* takes for k cells:
# the smaller of max_N t(m; 5, k, N) and Lemma 4 (b) (and F2 for k = 2).
import sys
from fractions import Fraction as Fr
from math import comb
from functools import lru_cache
import rlib as L

M = int(sys.argv[1])
K = int(sys.argv[2])


def pareto(points):
    """keep the points (A, B) that are not dominated: larger A and smaller B are better"""
    pts = sorted(set(points), key=lambda t: (-t[0], t[1]))
    out, bestB = [], None
    for A, B in pts:
        if bestB is None or B < bestB:
            out.append((A, B))
            bestB = B
    return out


@lru_cache(maxsize=None)
def cellAB(a):
    """all cells of a elements with 1 to 5 classes: the Pareto set of (A, B), integers in the unit 2^(-a)"""
    pts = []
    for q in range(1, 5):
        if a % 2 == 0:
            for sizes in L.parts(a, q, 2, 2):
                B = 1
                for n in sizes:
                    B *= comb(n, n // 2)
                pts.append((B, B))
    for sizes in L.parts(a, 5, 1, 1):
        par = sizes[0] % 2
        if any(n % 2 != par for n in sizes):
            continue
        A = L.prodsum(sizes, True)
        B = 1
        if par == 0:
            for n in sizes:
                B *= comb(n, n // 2)
        else:
            B = 0
        pts.append((A, B))
    return pareto(pts)


# states[j][s]: Pareto set of (prod A, prod B) over j cells with s elements together
states = [dict() for _ in range(K + 1)]
states[0][0] = [(1, 1)]
maxfront = 0
for j in range(1, K + 1):
    for s in range(j, M + 1):
        pts = []
        for a in range(1, s - (j - 1) + 1):
            prev = states[j - 1].get(s - a)
            if not prev:
                continue
            ca = cellAB(a)
            for PA, PB in prev:
                for A, B in ca:
                    if PA * A > 0:
                        pts.append((PA * A, PB * B))
        fr = pareto(pts)
        if fr:
            states[j][s] = fr
            maxfront = max(maxfront, len(fr))
print('largest Pareto set met: %d; largest set for one cell: %d' % (maxfront, max(len(cellAB(a)) for a in range(1, M + 1))))


def Fk(k, m):
    fr = states[k].get(m, [])
    return Fr(max([PA - PB for PA, PB in fr] + [0]), 2 ** m)


worst = {}
print('m | F_1 = F5/2^m | F_2 | F_3 | F_4 | ... ; then for each k >= 2: F_k / (the bound taken for k cells) [general max_N t, Lemma 4 (b)]')
for m in range(10, M + 1, 2):
    f1 = Fk(1, m)
    assert f1 == Fr(L.F5(m)[0], 2 ** m), ('F_1 is not F5', m)
    assert Fk(2, m) == L.F2(m)[0], ('F_2 by the two programs', m)
    line = ['%3d' % m, '%.7f' % float(f1)]
    for k in range(2, K + 1):
        fk = Fk(k, m)
        gen = L.Tmax(m, ((5, 1),), konly=k)[0]
        b4 = L.L4b(m, k)
        used = min(gen, b4)
        if k == 2:
            used = min(used, L.F2(m)[0])
        assert fk <= used, ('F_k ABOVE the bound taken', m, k, float(fk), float(used))
        if fk > b4:
            print('   F_%d(%d) = %.7f ABOVE Lemma 4 (b) = %.7f' % (k, m, float(fk), float(b4)))
        if fk > gen:
            print('   F_%d(%d) = %.7f ABOVE the general bound = %.7f' % (k, m, float(fk), float(gen)))
        q = fk / used
        if k not in worst or q > worst[k][0]:
            worst[k] = (q, m)
        w4 = fk / b4
        if ('4b', k) not in worst or w4 > worst[('4b', k)][0]:
            worst[('4b', k)] = (w4, m)
        line.append('%.7f (%.3f; %.3f, %.3f)' % (float(fk), float(q), float(fk / gen), float(w4)))
    allk = max(Fk(k, m) for k in range(1, K + 1))
    five = L.five_star(m)[0]
    line.append('max_k F_k = %.7f ; tau* takes %.7f ; quotient %.4f' % (float(allk), float(five), float(five / allk)))
    print(' | '.join(line))
    sys.stdout.flush()
print('asserted for every even m from 10 to %d and k = 2..%d: F_k(m) <= the bound taken (min of the general bound and Lemma 4 (b); F2 for k = 2); F_1 = F5/2^m; F_2 = my F2' % (M, K))
for k in range(2, K + 1):
    print('k = %d: largest F_k/(bound taken) = %.4f at m = %d; largest F_k/(Lemma 4 (b)) = %.4f at m = %d' % (
        k, float(worst[k][0]), worst[k][1], float(worst[('4b', k)][0]), worst[('4b', k)][1]))
