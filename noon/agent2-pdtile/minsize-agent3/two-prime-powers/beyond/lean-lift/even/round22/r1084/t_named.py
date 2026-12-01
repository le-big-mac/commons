"""R1084: built pairs (X, Y) for cases of Lemma A108 that the random families do not meet; t_pairs.analyse (all its
assertions) on each.  (1) case (C3'): Y of 3-split (3,3,2) with signings of O(Y) at two levels, j_Y = 1 <= j_X = 2 < j_T = 3,
on Z_405: the classes of three T, T' are (1,1,1) at level 3 and lie in the classes 0, 1, 2 modulo 5, the pair P is
constant modulo 81 and lies in the classes 3, 4 modulo 5 (so the two signings "s on T and T', -s on P" are bad at 15);
X is (6,2,2) at level 2 with its six (2,2,2) at level 4, all in one class modulo 5.  (2) the same Y beside X split at
level 1 (then every level of O(Y) is >= j_X or above: case (C2) or (C3) as the levels say)."""
import t_pairs as T


def mk(pairs, q=5, K=4):
    return sorted(T.crt(a, 3 ** K, b, q) for a, b in pairs)


Y = mk([(0, 0), (9, 1), (18, 2), (1, 0), (10, 1), (19, 2), (2, 3), (2, 4)])
X1 = mk([(0, 0), (0, 0), (27, 0), (27, 0), (54, 0), (54, 0), (3, 0), (3, 0), (6, 0), (6, 0)])
X2 = mk([(0, 0), (0, 0), (27, 0), (27, 0), (54, 0), (54, 0), (1, 0), (1, 0), (2, 0), (2, 0)])
X3 = mk([(0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0)])
for name, X in (('X of 3-split (6,2,2) at level 2', X1), ('X of 3-split (6,2,2) at level 1', X2), ('X ten equal elements', X3)):
    case, P, bound, nN, oS, oY, nW = T.analyse(405, X, Y)
    print('%s, Y the built (3,3,2): case "%s": |Pi| = %d, the bound of the case %d; |O(Y)| = %d, |O*(X)| = %d, |N\'(X)| = %d   (Z_405, X = %s, Y = %s)' % (name, case, P, bound, oY, oS, nN, X, Y))
