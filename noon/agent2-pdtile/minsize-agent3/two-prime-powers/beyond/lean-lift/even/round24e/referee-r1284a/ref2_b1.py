# Referee r1284a, second look: do pairs of type B1 come from signings of III°?
# The pair: X of the text's pair (d) on Z_405 (j_X = 2, N'(X) has 8 signings at 5); Y of 3-split (4,2,2) at level 1 with
# the device of R1084's Remark C (3) AT THE PRIME 5 ITSELF: the three equal elements, one element of each pair in one class
# modulo 5; the single element of the class of four and the other element of each pair in another class.
# (In the lifts of (d), (e) and of the pair with 11152, Y is constant modulo 5, so every kappa of sum 0 is bad at 5.)
# Counted: Pi(X, Y) with its types; then B = X u Y u Z on Z_1215 (Z four equal elements), all signings, III° from the
# definition; the pairs (eta, kappa) that come from signings of III° with sum 0 on Z, and how many of them are of type B1.
import sys
import numpy as np
from reflib import *
from ref_named import report
import ref_more

def b1_set(PX, PY, P):
    B1 = np.zeros_like(P)
    for d in PX.divs:
        v = v3(d)
        if v == 0 or not (v < PX.j):
            continue
        e = d // 3 ** v
        B1 |= np.outer(PX.bad[d], PY.bad[d]) & ~np.outer(PX.bad[e], PY.bad[e])
    B1 &= P
    B1[:, ~PY.F0] = False
    return B1

def run(name, n, X, Y):
    report(name, n, X, Y, True)
    PX, PY = Prof(X, n), Prof(Y, n)
    P = pi_set(PX, PY)
    B1 = b1_set(PX, PY, P)
    M = ref_more.lift_iii(name, n, X, Y)
    assert not (M & ~P).any(), 'a pair from III° outside Pi'
    nA = int((M & ~PY.F0[None, :]).sum())
    print('%s: |Pi| = %d, of them B1 %d; pairs that come from signings of III°: %d, of them of type A %d, of type B1 %d, of type B2 %d'
          % (name, int(P.sum()), int(B1.sum()), int(M.sum()), nA, int((M & B1).sum()), int(M.sum()) - nA - int((M & B1).sum())))
    sys.stdout.flush()

m = [81, 5]
Xd = [0, 0, 27, 27, 81, 81, 84, 84, 249, 249, 378, 378]
# Y modulo 81 as the pair (e): [0, 0, 0, 2, 1, 1, 0, 2]; modulo 5: the three equal elements 0; of the pair at 1: one 1, one 0;
# the fourth element of the class of four: 1; of the pair at 2: one 0, one 1
Y5 = [crt([a, c], m) for a, c in zip([0, 0, 0, 2, 1, 1, 0, 2], [0, 0, 0, 0, 1, 0, 1, 1])]
run('(r1) X of (d), Y with the device at 5', 405, Xd, Y5)
# the same Y with the class (g2)-like X without the two signings at 3^(j_X) 5: the X of the pair (c) times... not built; instead
# the text's pair (d) itself for comparison (Y constant modulo 5)
run('(d)', 405, Xd, [0, 0, 0, 0, 245, 245, 325, 325])
