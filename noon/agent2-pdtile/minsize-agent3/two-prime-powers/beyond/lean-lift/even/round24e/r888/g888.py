"""Role R888.  The numbers of Lemma III888 (three classes of eight; Z = 70 signings of sum 0, at most 8 in O, at most 24 of
sum 0 bad from the least level on).
(1) G for the 13 weak orders of three levels; the largest is 57248, only for three different levels.
(2) with one or two classes without O.
(3) the largest F over ALL distributions (o_t(v) >= 0 in steps of 1, sum <= 8, zeta_t = 70 below the least level of t and 24
    from it on) on L = 1, 2, 3, 4 levels: a second proof of F <= 57248 on at most four exponents, without Steps 1 and 2.
(4) the same on SIX levels for the distributions with at most two levels in each class (Lemma L8: two levels inside one class
    occur only for (3,3,2)): every case that three classes of eight can give.
(5) with other constants: a class whose 3-split is not (4,2,2) has zbar <= 16 (Lemma L8): the largest G with (8,24),(8,24),(8,16)
    (still 57248: the class that comes last may be any class with eight signings in O) and with (8,24),(8,16),(8,16) (55712)."""
import itertools, sys
import numpy as np
Z, OB, ZB = 70, 8, 24
def G(levels, consts=((Z, OB, ZB),) * 3):
    """levels: a_t (None = no O)"""
    vs = sorted({a for a in levels if a is not None}); tot = 0
    for v in vs:
        with_o = 1; without = 1
        for a, (z, ob, zb) in zip(levels, consts):
            zeta = z if (a is None or v < a) else zb
            with_o *= zeta + (ob if a == v else 0); without *= zeta
        tot += with_o - without
    return tot
orders = sorted({tuple(sorted(set(lv)).index(x) for x in lv) for lv in itertools.product(range(3), repeat=3)})
assert len(orders) == 13
vals = {o: G(o) for o in orders}
print('(1) G by weak order (a_1, a_2, a_3 as ranks):')
for o in orders: print('    ', o, vals[o])
best = max(vals.values()); assert best == 57248 == 8 * 70 * 70 + 8 * 24 * 70 + 8 * 24 * 24
assert sorted(o for o in orders if vals[o] == best) == sorted(itertools.permutations(range(3)))
assert sorted(set(vals.values())) == [18944, 35968, 49952, 57248]
print('    largest 57248, reached exactly for the six orders with three different levels; the values:', sorted(set(vals.values())), '(asserted)')
g2 = max(G((a, b, None)) for a in range(2) for b in range(2)); g1 = G((0, None, None))
assert g2 == 52640 == 8 * 70 * 70 + 8 * 24 * 70 and g1 == 39200
print('(2) one class without O: largest', g2, '; two classes without O:', g1, '(asserted)')
def dists(L, two_levels_only=False):
    """all (o(0..L-1)) with sum <= 8; returns arrays o (n x L) and zeta (n x L)"""
    out = []
    for o in itertools.product(range(OB + 1), repeat=L):
        if sum(o) > OB: continue
        if two_levels_only and sum(1 for x in o if x) > 2: continue
        out.append(o)
    o = np.array(out, dtype=np.int64); n = len(o)
    first = np.where(o.any(axis=1), (o > 0).argmax(axis=1), L)
    zeta = np.where(np.arange(L)[None, :] < first[:, None], Z, ZB)
    return o, zeta
def largestF(L, two=False):
    o, zeta = dists(L, two); n = len(o); base = zeta                      # (n x L)
    w = o + zeta
    best = 0; count = 0
    # pairs of classes 1, 2 in blocks, class 3 by a matrix product:  F = sum_v w1 w2 w3 - z1 z2 z3
    for i in range(n):
        A = w[i][None, :] * w                     # (n x L): w1 w2 per level
        Bz = zeta[i][None, :] * zeta
        F = A @ w.T - Bz @ zeta.T                 # (n x n)
        m = int(F.max()); count += n * n
        if m > best: best = m
    return best, count, n
print('(3) the largest F over all distributions on L levels:')
for L in (1, 2, 3, 4):
    b, c, n = largestF(L)
    print(f'     L = {L}: {n} distributions for a class, {c} choices, largest F = {b}')
    assert b == {1: 39200, 2: 52640, 3: 57248, 4: 57248}[L]
print('     asserted: 39200, 52640, 57248, 57248')
b, c, n = largestF(6, True)
print(f'(4) six levels, at most two levels in each class: {n} distributions for a class, {c} choices, largest F = {b}'); assert b == 57248
c16 = ((Z, OB, ZB), (Z, OB, ZB), (Z, OB, 16)); c1616 = ((Z, OB, ZB), (Z, OB, 16), (Z, OB, 16))
g5 = max(G(lv, c16) for lv in itertools.product((0, 1, 2, None), repeat=3)); g5b = max(G(lv, c1616) for lv in itertools.product((0, 1, 2, None), repeat=3))
print('(5) constants (8,24), (8,24), (8,16) (one class with at most 16 of sum 0 from its least level on): largest G', g5, '; (8,24), (8,16), (8,16): largest G', g5b)
assert g5 == 57248 and g5b == 8 * 70 * 70 + 8 * 24 * 70 + 8 * 24 * 16 == 55712
def largestF_all(L):
    """as largestF, over the distributions in which EVERY class has a signing in O"""
    o, zeta = dists(L); keep = o.any(axis=1); o = o[keep]; zeta = zeta[keep]; w = o + zeta; best = 0
    for i in range(len(o)):
        F = (w[i][None, :] * w) @ w.T - (zeta[i][None, :] * zeta) @ zeta.T
        best = max(best, int(F.max()))
    return best, len(o) ** 3
(f1, c1), (f2, c2) = largestF_all(1), largestF_all(2)
print('(6) every class with a signing in O: the largest F on one level', f1, '(', c1, 'choices), on two levels', f2, '(', c2, 'choices)')
assert f1 == 18944 and f2 == 49952
print('g888: every assertion passed')
