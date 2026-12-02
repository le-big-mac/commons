"""R1284, after the referees' reports: counts that the two reports name, made again by my programs.
 row:   two multisets of twenty-four elements with every assertion of t_row.py (check): referee r1284b's twelve pairs on
        Z_1215 (its change 2: |III°| = 65928) and its multiset on Z_15 (its change 8: |S_ZD| = 512).
 lifts: the pairs (a), (d), (e), (g1) and the pair with 11152, lifted to twenty-four elements as referee r1284a did
        (X times 3, Y times 3 plus 1, Z four equal elements at 2, on the modulus times 3), counted by pieces1284.
        ASSERTED: |III°| = 65928, 65760, 65760, 65928, 65760 (the referee's numbers) and |III°| <= 6 |Pi|.
 wy:    referee r1284b's formula W_Y = 3960 + 594 a for one full group (4,2,2,2,2) of Y u Z on Z_5, a the number of
        elements of the class of four that lie in Z: ASSERTED for all 495 placings of Z.
usage: t_added.py row | lifts | wy"""
import sys, time, itertools
from math import comb
from collections import Counter
import numpy as np
import pieces1284 as P
import r1284lib as L

t0 = time.time(); mode = sys.argv[1]
if mode == 'row':
    import t_row as R
    for tag, n, m, pairs, want in (
            ("referee r1284b's twelve pairs on Z_1215 (X: 0, 54, 243, 492, 732, 756; Y: 1, 1, 496, 991; Z: 11, 11)", 1215, 5, [0, 54, 243, 492, 732, 756, 1, 1, 496, 991, 11, 11], dict(total=3180452, IIIo=65928, Sp=7168, Np=24024, SpNp=3360)),
            ("referee r1284b's multiset on Z_15 (four elements at each of 0, 6, 12; two at 10, two at 1, four at 7; two at 8, two at 14)", 15, 5, [0, 0, 6, 6, 12, 12, 10, 1, 7, 7, 8, 14], dict(SZD=512))):
        res, nA, wA, nYZ, wY, Pi = R.check(n, m, pairs)
        for k, v in want.items(): assert res[k] == v, (tag, k, res[k], v)
        print('%s: %s; III° %d, 6|Pi| = %d; Wt(X u Z) = %d, W_Y = %d  [%d s]' % (tag, P.line(res), res['IIIo'], 6 * Pi, wA, wY, time.time() - t0), flush=True)
    print('no assertion failed')
elif mode == 'lifts':
    lead = (6891885, [0, 0, 204204, 204204, 918918, 918918, 4135131, 4135131, 4543539, 4543539, 5972967, 5972967], [0, 0, 0, 6197555, 4191265, 2309230, 5904900, 898535])
    cases = [('(a)', 405, [0, 0, 18, 18, 81, 81, 164, 164, 244, 244, 252, 252], [0, 0, 0, 0, 165, 165, 330, 330], 10988, 65928),
             ('(d)', 405, [0, 0, 27, 27, 81, 81, 84, 84, 249, 249, 378, 378], [0, 0, 0, 0, 245, 245, 325, 325], 10960, 65760),
             ('(e)', 2835, [0, 0, 84, 84, 378, 378, 1701, 1701, 1869, 1869, 2457, 2457], [0, 0, 0, 245, 1135, 1540, 2430, 2675], 11008, 65760),
             ('(g1)', 405, [0, 0, 81, 81, 342, 342, 333, 9, 83, 164, 163, 244], [0, 0, 0, 0, 165, 165, 330, 330], 10988, 65928),
             ('the pair with 11152', lead[0], lead[1], lead[2], 11152, 65760)]
    for tag, n, X, Y, Pi, want in cases:
        B = [3 * x for x in X] + [3 * y + 1 for y in Y] + [2] * 4
        items = sorted(Counter(B).items())
        res = P.pieces(items, 3 * n)
        assert res['split'] == (12, 8, 4) and res['E'] == P.E1284
        assert res['IIIo'] == want and res['IIIo'] <= 6 * Pi, (tag, res['IIIo'], want)
        print('%s lifted to twenty-four elements on Z_%d (Z four equal elements): %d bad signings; E %d, S\' %d, III° %d = 6 * %d (the pair has |Pi| = %d), N\' %d  [%d s]' % (
            tag, 3 * n, res['total'], res['E'], res['Sp'], res['IIIo'], res['IIIo'] // 6, Pi, res['Np'], time.time() - t0), flush=True)
        assert res['IIIo'] % 6 == 0
    print('no assertion failed')
else:
    A = [0, 0, 0, 0, 1, 1, 2, 2, 3, 3, 4, 4]; sg = L.signs(12)
    bad = L.bad_at(A, 5, sg) & (sg.sum(axis=1) != 0); idx = np.flatnonzero(bad); assert len(idx) == 8
    assert (np.abs(sg[idx].sum(axis=1)) == 10).all()
    seen = {}
    for Z in itertools.combinations(range(12), 4):
        a = sum(1 for z in Z if z < 4)
        tau = -sg[idx][:, list(Z)].sum(axis=1)
        W = int(sum(comb(12, (12 + int(t)) // 2) for t in tau))
        assert W == 3960 + 594 * a, (Z, W, a)
        seen[a] = seen.get(a, 0) + 1
    assert sum(seen.values()) == 495 and 3960 + 594 * 3 == 5742 and 3960 + 594 * 4 == 6336
    print('one full group (4,2,2,2,2) of twelve elements on Z_5: W_Y = 3960 + 594 a for all %d placings of Z (placings by a: %s); so W_Y > 5742 only for a = 4' % (sum(seen.values()), ', '.join('%d: %d' % kv for kv in sorted(seen.items()))))
