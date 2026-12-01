# Referee's own: the largest F (all distributions, three levels suffice for one-level constants; five used)
# with the constants (obar, zbar) of R866's Lemma L8 by the 3-split of each class of eight
# and of Lemma K6 / L6 by the 3-split of the class of six.  For the like of R866's Remark L1.
import itertools
import numpy as np

Z8, Z6 = 70, 20
C8 = {'(4,2,2)': (8, 24), '(6,2)': (4, 16), '(5,3)': (8, 6), '(6,1,1) L8': (8, 8), '(6,1,1) L5': (8, 0),
      '(4,3,1) L8': (8, 0), '(4,3,1) S8': (6, 0), '(3,3,2)': (6, 4), 'O empty': (0, None)}
C6 = {'(2,2,2)': (2, 8), '(3,3)': (2, 2), '(4,1,1)': (2, 0), 'O empty': (0, None)}


def configs(Zt, ob, zb, L):
    out = []
    if zb is None:
        return [([0] * L, [Zt] * L)]
    for m in range(L):
        k = L - m
        for o in itertools.product(range(ob + 1), repeat=k):
            if sum(o) <= ob:
                out.append(([0] * m + list(o), [Zt] * m + [zb] * k))
    return out


def best(c1, c2, c6, L):
    A = configs(Z8, c1[0], c1[1], L)
    B = configs(Z8, c2[0], c2[1], L)
    K = configs(Z6, c6[0], c6[1], L)
    oA = np.array([a[0] for a in A]); zA = np.array([a[1] for a in A])
    oB = np.array([a[0] for a in B]); zB = np.array([a[1] for a in B])
    bst = 0
    for (o, z) in K:
        o = np.array(o); z = np.array(z)
        M = ((oA + zA) * (o + z)) @ (oB + zB).T - (zA * z) @ zB.T
        bst = max(bst, int(M.max()))
    return bst


L = 4
names8 = list(C8)
print("largest F over all distributions on %d levels, by the constants of the two classes of eight; class of six (2,2,2) (2, 8)" % L)
print("%-12s" % "", " ".join("%11s" % n for n in names8))
tab = {}
for a in names8:
    row = []
    for b in names8:
        v = best(C8[a], C8[b], C6['(2,2,2)'], L)
        tab[(a, b)] = v
        row.append(v)
    print("%-12s" % a, " ".join("%11d" % v for v in row))
not_both = max(v for (a, b), v in tab.items() if not (a == '(4,2,2)' and b == '(4,2,2)'))
print("largest value when the two classes of eight are not both (4,2,2):", not_both)
assert tab[('(4,2,2)', '(4,2,2)')] == 16192 and not_both == 16096
print("both classes of eight (4,2,2), by the class of six:")
for k in C6:
    print("   ", k, C6[k], best(C8['(4,2,2)'], C8['(4,2,2)'], C6[k], L))
# both (4,2,2), three different levels, the class of six last: fewer signings in O
print("both (4,2,2), levels C < C' < K, by |O(C)|, |O(C')|, |O(K)| short by one:")
print("    |O(C)| <= 7:", 7 * 70 * 20 + 24 * 8 * 20 + 24 * 24 * 2)
print("    |O(C')| <= 7:", 8 * 70 * 20 + 24 * 7 * 20 + 24 * 24 * 2)
print("    |O(K)| <= 1:", 8 * 70 * 20 + 24 * 8 * 20 + 24 * 24 * 1)
# L = 5 for the main entry, as a check that four levels lose nothing
print("check on five levels: (4,2,2),(4,2,2),(2,2,2):", best(C8['(4,2,2)'], C8['(4,2,2)'], C6['(2,2,2)'], 5))
