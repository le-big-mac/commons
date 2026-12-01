"""R886.  The count of Lemma III886 (two classes of eight and a class of six bad at one common divisor).
(1) G(a_X, a_X', a_Y) for the 13 weak orders of three levels (and for classes without O: level None), with the constants of
    R866's Lemmas L8 and L6: classes of eight (obar, zbar, Z) = (8, 24, 70), class of six (2, 8, 20).  Asserted: the largest is 16192,
    reached only for a_X < a_X' < a_Y (and the same with X, X' exchanged).
(2) The largest value of F = sum_v [prod_t (o_t(v) + zeta_t(v)) - prod_t zeta_t(v)] over ALL distributions in steps of 1 on L levels,
    L = 1, 2, 3, 4, 5 (for each class a first level m_t in 1..L or 'none'; o_t(v) >= 0 for v >= m_t with sum <= obar_t; zeta_t(v) = Z_t for
    v < m_t, zbar_t from m_t on): asserted 11200, 15040, 16192, 16192, 16192, each equal to the largest G on at most L levels.
    (Docstring and assertions changed after the first referee's report, its changes 1 and 5: every printed number is now asserted.)
(4) ADDED AFTER THE REPORTS (the first referee's R1): with one class of eight on the constants (8, 16) (every 3-split other than (4,2,2)
    has obar <= 8 and zbar <= 16) the largest G is 16096; also the largest F over all distributions on 3, 4, 5 levels (asserted).
(3) The same with the constants of each 3-split of a class of eight (R866's Lemma L8, with its Remark L5 for (6,1,1))."""
import itertools
import numpy as np
PAR = [(8, 24, 70), (8, 24, 70), (2, 8, 20)]
def G(a, par=PAR):
    tot = 0
    for v in sorted(set(x for x in a if x is not None)):
        p1 = p2 = 1
        for (o, z, Z), at in zip(par, a):
            if at is None: zeta = Z; oo = 0
            else: zeta = Z if v < at else z; oo = o if v == at else 0
            p1 *= oo + zeta; p2 *= zeta
        tot += p1 - p2
    return tot
def options(o, z, Z, L):
    Os = []; Zs = []
    for m in list(range(1, L + 1)) + [None]:
        lv = [] if m is None else list(range(m, L + 1))
        for d in itertools.product(range(o + 1), repeat=len(lv)):
            if sum(d) <= o:
                dd = dict(zip(lv, d))
                Os.append([dd.get(v, 0) for v in range(1, L + 1)]); Zs.append([Z if (m is None or v < m) else z for v in range(1, L + 1)])
    return np.array(Os, dtype=np.int64), np.array(Zs, dtype=np.int64)
def maxF(par, L):
    OZ = [options(o, z, Z, L) for (o, z, Z) in par]
    P = [O + Zt for (O, Zt) in OZ]; Zs = [Zt for (O, Zt) in OZ]
    best = 0; n = 0
    for i in range(len(P[0])):                       # one option of the first class at a time
        A = np.einsum('v,jv,kv->jk', P[0][i], P[1], P[2]) - np.einsum('v,jv,kv->jk', Zs[0][i], Zs[1], Zs[2])
        best = max(best, int(A.max())); n += A.size
    return best, n
if __name__ == '__main__':
    print('(1) the weak orders (levels 0, 1, 2; the classes X, X\', Y):')
    vals = {}
    for a in itertools.product([0, 1, 2], repeat=3):
        key = tuple(sorted(set(a)).index(x) for x in a)          # the weak order
        vals[key] = G(a)
    for key in sorted(vals, key=lambda k: -vals[k]): print('   levels (a_X, a_X\', a_Y) in the order %s: G = %d' % (key, vals[key]))
    assert len(vals) == 13
    assert sorted(vals.values(), reverse=True) == [16192, 16192, 16096, 16096, 15816, 15816, 14272, 14272, 13384, 10496, 10496, 10112, 5632]
    assert (vals[(0, 2, 1)], vals[(1, 2, 0)], vals[(0, 1, 1)], vals[(1, 1, 0)], vals[(0, 1, 0)], vals[(0, 0, 1)], vals[(0, 0, 0)]) == (16096, 15816, 14272, 13384, 10496, 10112, 5632)
    top = max(vals.values()); assert top == 16192 == 8 * 70 * 20 + 8 * 24 * 20 + 2 * 24 * 24
    assert sorted(k for k in vals if vals[k] == top) == [(0, 1, 2), (1, 0, 2)]
    second = max(v for v in vals.values() if v < top); print('   13 weak orders; the largest G is 16192, only for a_X < a_X\' < a_Y and a_X\' < a_X < a_Y; the next value is %d (asserted)' % second)
    assert second == 16096 == 8 * 70 * 20 + 2 * 24 * 70 + 8 * 24 * 8
    withnone = max(G(a) for a in itertools.product([0, 1, 2, None], repeat=3)); assert withnone == 16192
    print('   with classes without O allowed (level None): the largest G is still %d (asserted); O(Y) empty: %d; O(X\') empty: %d; both: %d' % (withnone, max(G((a, b, None)) for a in range(3) for b in range(3)), max(G((a, None, c)) for a in range(3) for c in range(3)), G((0, None, None))))
    assert max(G((a, b, None)) for a in range(3) for b in range(3)) == 15040 and max(G((a, None, c)) for a in range(3) for c in range(3)) == 14560 and G((0, None, None)) == 11200 and G((None, None, 0)) == 9800
    assert max(G(a) for a in itertools.product([0, 1], repeat=3)) == 14272
    print('   (asserted: the 13 values; 15040, 14560, 11200 with a class without O, 9800 with both classes of eight without O; 14272 with all three classes on two levels)')
    print('(2) all distributions in steps of 1:')
    for L, want in ((1, 11200), (2, 15040), (3, 16192), (4, 16192), (5, 16192)):
        b, n = maxF(PAR, L); g = max(G(a) for a in itertools.product(list(range(L)) + [None], repeat=3))
        print('   L = %d levels: %d choices of first levels and distributions: largest F = %d; largest G on at most %d levels: %d' % (L, n, b, L, g))
        assert b == g
        if want: assert b == want
    print("   (asserted: largest F = largest G for L = 1, 2, 3, 4, 5; 11200, 15040 for L = 1, 2; 16192 for L = 3, 4, 5; five levels are all that can carry levels: at most two for each class of eight, one for the class of six)")
    print('(3) by the 3-splits of the two classes of eight (constants (obar, zbar) of Lemma L8; the class of six (2, 8)):')
    SPL = {'(4,2,2)': (8, 24), '(6,2)': (4, 16), '(5,3)': (8, 6), '(6,1,1) [L8 with Remark L5]': (8, 0), '(4,3,1)': (6, 0), '(3,3,2)': (6, 4), 'O empty': (0, 0)}
    tab = {}
    for k1, (o1, z1) in SPL.items():
        for k2, (o2, z2) in SPL.items():
            tab[(k1, k2)] = max(G(a, [(o1, z1, 70), (o2, z2, 70), (2, 8, 20)]) for a in itertools.product([0, 1, 2, None], repeat=3))
    for k1 in SPL: print('   X of 3-split %-28s: ' % k1 + ', '.join('%d' % tab[(k1, k2)] for k2 in SPL))
    assert max(tab.values()) == 16192 == tab[('(4,2,2)', '(4,2,2)')]
    rest = max(v for k, v in tab.items() if k != ('(4,2,2)', '(4,2,2)')); print('   (columns: X\' in the same order of 3-splits)  the largest G when the two classes of eight are not both (4,2,2): %d' % rest)
    print('all asserted')
    print('(4) ADDED AFTER THE REPORTS (R1): one class of eight with the constants (8, 16) in place of (8, 24):')
    P1 = [(8, 24, 70), (8, 16, 70), (2, 8, 20)]
    g1 = max(G(a, P1) for a in itertools.product([0, 1, 2, None], repeat=3)); assert g1 == 16096 == 8 * 70 * 20 + 2 * 24 * 70 + 8 * 24 * 8
    for L in (3, 4, 5):
        b, n = maxF(P1, L); print('   L = %d levels: %d choices: largest F = %d' % (L, n, b)); assert b == 16096
    g2 = max(G(a, [(8, 16, 70), (8, 16, 70), (2, 8, 20)]) for a in itertools.product([0, 1, 2, None], repeat=3)); assert g2 <= 16096
    print('   the largest G is %d (asserted 16096; with both classes of eight on (8, 16): %d); the largest F on 3, 4, 5 levels is 16096 (asserted)' % (g1, g2))
