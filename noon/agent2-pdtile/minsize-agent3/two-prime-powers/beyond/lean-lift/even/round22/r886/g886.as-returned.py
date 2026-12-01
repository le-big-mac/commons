"""R886.  The count of Lemma III886 (two classes of eight and a class of six bad at one common divisor).
(1) G(a_X, a_X', a_Y) for the 13 weak orders of three levels (and for classes without O: level None), with the constants of
    R866's Lemmas L8 and L6: classes of eight (obar, zbar, Z) = (8, 24, 70), class of six (2, 8, 20).  Asserted: the largest is 16192,
    reached only for a_X < a_X' < a_Y (and the same with X, X' exchanged).
(2) The largest value of F = sum_v [prod_t (o_t(v) + zeta_t(v)) - prod_t zeta_t(v)] over ALL distributions in steps of 1 on L = 4 levels
    (for each class a first level m_t in 1..L or 'none'; o_t(v) >= 0 for v >= m_t with sum <= obar_t; zeta_t(v) = Z_t for v < m_t, zbar_t
    from m_t on): asserted 16192.  Also on L = 1, 2, 3 levels.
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
    top = max(vals.values()); assert top == 16192 == 8 * 70 * 20 + 8 * 24 * 20 + 2 * 24 * 24
    assert sorted(k for k in vals if vals[k] == top) == [(0, 1, 2), (1, 0, 2)]
    second = max(v for v in vals.values() if v < top); print('   13 weak orders; the largest G is 16192, only for a_X < a_X\' < a_Y and a_X\' < a_X < a_Y; the next value is %d (asserted)' % second)
    assert second == 16096 == 8 * 70 * 20 + 2 * 24 * 70 + 8 * 24 * 8
    withnone = max(G(a) for a in itertools.product([0, 1, 2, None], repeat=3)); assert withnone == 16192
    print('   with classes without O allowed (level None): the largest G is still %d (asserted); O(Y) empty: %d; O(X\') empty: %d; both: %d' % (withnone, max(G((a, b, None)) for a in range(3) for b in range(3)), max(G((a, None, c)) for a in range(3) for c in range(3)), G((0, None, None))))
    print('(2) all distributions in steps of 1:')
    for L, want in ((1, None), (2, None), (3, 16192), (4, 16192), (5, 16192)):
        b, n = maxF(PAR, L); g = max(G(a) for a in itertools.product(list(range(L)) + [None], repeat=3))
        print('   L = %d levels: %d choices of first levels and distributions: largest F = %d; largest G on at most %d levels: %d' % (L, n, b, L, g))
        assert b == g
        if want: assert b == want
    print("   (asserted: largest F = largest G for L = 1, 2, 3, 4, 5; 16192 for L = 3, 4, 5; five levels are all that can carry levels: at most two for each class of eight, one for the class of six)")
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
