# Claims K and K' of Lemma S866+ (f) on the two unions of the multiset with 218824 (Z_14175), and of the brief's (Z_2835).
import numpy as np
import cyc, pieces20
for name, n, B in (('the multiset with 218824', 14175, [1435, 1435, 1940, 1940, 5004, 5004, 5125, 5125, 7070, 7070, 8150, 8150, 8151, 8151, 9678, 9678, 10705, 10705, 11877, 11877]),
                   ('the brief\'s multiset', 2835, [779, 779, 780, 780, 1156, 1156, 1633, 1633, 1940, 1940, 1967, 1967, 2238, 2238, 2307, 2307, 2569, 2569, 2736, 2736])):
    Bo, j0 = pieces20.reorder(B, n)
    for w in ('XY', 'XZ'):
        A, Np, by = pieces20.union_np(Bo, n, w)
        i1, N5 = cyc.n5_small(A, n, by)
        const = [0, (1 << 14) - 1]
        cbad = sorted(e for e in by if by[e][0])
        nonconst = [idx for idx in np.nonzero(Np)[0] if idx not in const]
        es = sorted(set(e for idx in nonconst for e in by if by[e][idx]))
        assert all(e % 5 ** i1 == 0 for e in es), 'K\' fails'
        assert all(e % 5 ** i1 != 0 for e in cbad), 'K fails'
        print(name, '| union', w, '| level i =', i1, '| |N_5| =', int(N5.sum()), '| |N\'| =', int(Np.sum()), '| the constant signing is bad at', cbad, '| the others of N\' are bad at', es, '| K and K\' hold')
