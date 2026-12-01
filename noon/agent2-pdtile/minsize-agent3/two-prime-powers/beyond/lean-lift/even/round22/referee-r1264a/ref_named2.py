"""Referee: further built pairs (mine): (8,2,2) (iii, v_Y < j_8) at 3096; pairs with X of 3-split (7,5)."""
import ref_lib as L
import ref_pairs as RP

crt = RP.crt
x5 = [0, 1, 2, 3, 4, 4]
# (8,2,2) at level 1 with |II out| = 114, X_8 = (4,2,2) at level 3, Y three pairs at level 2
X = [crt(r, 27, a, 5) for r, a in zip([0, 0, 9, 18, 1, 2], x5) for _ in (0, 1)]
Y = [crt(r, 27, 0, 5) for r in (0, 3, 6) for _ in (0, 1)]
print('(8,2,2) (iii), v_Y < j_8, Z_135:', X, Y, RP.check(X, Y, 135, direct=True))
# (7,5): X_7 = (5,1,1) and X_5 = (3,1,1), both at level 3 inside X split at level 1
for n, K, m in ((81, 4, 1), (405, 4, 5), (405, 4, 5)):
    q = 3 ** K
    o7 = [0] * 5 + [9, 18]
    o5 = [1] * 3 + [10, 19]
    if m == 1:
        r7, r5 = [0] * 7, [0] * 5
    else:
        r7, r5 = [0, 0, 0, 1, 2, 3, 4], [0, 1, 2, 3, 4]
    Xo = [crt(o, q, a, m) for o, a in zip(o7 + o5, r7 + r5)]
    for ylev in (1, 2, 3):
        Yo = [crt(t * 3 ** ylev, q, 0, m) for t in range(3) for _ in (0, 1)]
        print('(7,5) on Z_%d, Y at level %d:' % (n, ylev + 1), RP.check(Xo, Yo, n, direct=True))
    if m == 5:
        # X_7 all congruent modulo 5, split at level 2; X_5 in five classes modulo 5, split at level 3
        o7 = [0] * 5 + [3, 6]
        Xo = [crt(o, q, a, m) for o, a in zip(o7 + o5, [0] * 7 + r5)]
        for ylev in (1, 2, 3):
            Yo = [crt(t * 3 ** ylev, q, 0, m) for t in range(3) for _ in (0, 1)]
            print('(7,5) on Z_%d, X_7 split at level 2 and congruent modulo 5, Y at level %d:' % (n, ylev + 1), RP.check(Xo, Yo, n, direct=True))
RP.report()
