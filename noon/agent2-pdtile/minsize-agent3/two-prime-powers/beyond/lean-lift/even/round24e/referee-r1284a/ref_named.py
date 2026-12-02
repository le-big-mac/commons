# Referee: named pairs counted from the definition (own counter).
import sys, time
import numpy as np
from reflib import *

def report(name, n, X, Y, check_float=False):
    t0 = time.time()
    PX = Prof(X, n, check_float)
    PY = Prof(Y, n, check_float)
    P = pi_set(PX, PY)
    tot = int(P.sum())
    A, b1, b2 = pi_types(PX, PY, P)
    case, label, fine, coarse = case_of(PX, PY)
    w, vs = PY.W()
    print('%s Z_%d: |Pi| = %d (type A %d, B1 %d, B2 %d); case %s; bound with the pair\'s own numbers %d, stated number %d; '
          'j_X = %s split %s, j_Y = %s split %s, levels of O(Y) %s, |O(Y)| = %d, M_Y = %d, |N\'(X)| = %d, |O*(X)| = %d, '
          '|II(X)\\F0| = %d, |III(X)\\F0| = %d, |W(Y)| = %d  [%d s]%s'
          % (name, n, tot, A, b1, b2, label, fine, coarse, PX.j, PX.split, PY.j, PY.split, sorted(PY.levelset), PY.o, PY.M,
             PX.np_, int(PX.Ostar.sum()), int((PX.II & ~PX.F0).sum()), int((PX.III & ~PX.F0).sum()), int(w.sum()),
             time.time() - t0, ' (float criterion agrees at every divisor)' if check_float else ''))
    sys.stdout.flush()
    assert tot <= fine <= max(coarse, fine)
    return tot

if __name__ == '__main__':
    report('(a)', 405, [0, 0, 18, 18, 81, 81, 164, 164, 244, 244, 252, 252], [0, 0, 0, 0, 165, 165, 330, 330], True)
    report('(b)', 405, [0, 0, 18, 18, 81, 81, 164, 164, 244, 244, 252, 252], [0, 0, 0, 0, 87, 87, 246, 246], True)
    report('(c)', 81, [0, 0, 3, 3, 3, 3, 6, 6, 27, 27, 54, 54], [1, 1, 1, 1, 10, 10, 19, 19], True)
    report('(d)', 405, [0, 0, 27, 27, 81, 81, 84, 84, 249, 249, 378, 378], [0, 0, 0, 0, 245, 245, 325, 325], True)
    Xe = [0, 0, 84, 84, 378, 378, 1701, 1701, 1869, 1869, 2457, 2457]
    Ye = [0, 0, 0, 245, 1135, 1540, 2430, 2675]
    report('(e)', 2835, Xe, Ye, True)
    report('(k)', 8505, [1242, 1242, 2430, 2430, 2919, 2919, 3408, 3408, 4377, 4377, 7830, 7830],
           [1216, 1216, 3646, 3646, 4636, 4636, 5356, 5356], False)
    # the author's lead (its part 7): the construction of (e) with three more primes.
    # X: as (e) modulo 81*5*7 and 0 modulo 11, 13, 17.  Y: as (e) modulo 81*5; modulo each q of 7, 11, 13, 17 the
    # element 2430 (the single one of the class of four) is 1, the three equal elements are 0, and of the two pairs
    # {1135, 1540}, {245, 2675} one element each is 1: the four choices, one for each prime.
    mods = [405, 7, 11, 13, 17]
    n = 405 * 7 * 11 * 13 * 17
    X2 = [crt([x % 405, 0, 0, 0, 0], mods) for x in Xe]
    ones = {7: (1135, 2675), 11: (1135, 245), 13: (1540, 2675), 17: (1540, 245)}
    Y2 = []
    for y in Ye:
        res = [y % 405]
        for q in (7, 11, 13, 17):
            res.append(1 if (y == 2430 or y in ones[q]) else 0)
        Y2.append(crt(res, mods))
    print('lead: n = %d, X = %s, Y = %s' % (n, X2, Y2))
    assert [x % 2835 for x in X2] == Xe and [y % 2835 for y in Y2] == Ye
    report('(lead)', n, X2, Y2, False)
