"""Referee, second look: (1) the largest weights of the three full groups of sixteen elements on Z_5, over every set Z of four;
(2) the multiset on Z_3465 said to have |N'(B)| = 8206 inside the row, counted from the definition;
(3) the subset P+ (no common divisor prime to 3 at which both parts are bad) of the pairs of case (C2a) with further primes."""
import sys
import numpy as np
import ref_lib as L
import ref_w16 as W
import ref_22 as R22
import ref_c2a as C2

part = sys.argv[1]
if part == '1':
    for sizes in ((4, 4, 4, 2, 2), (6, 4, 2, 2, 2), (8, 2, 2, 2, 2)):
        A = [c for c, s in enumerate(sizes) for _ in range(s)]
        nn, w1, w0, z = W.weights(A, 5)
        print('one full group %s on Z_5: |N\'(A)| = %d; largest W+ over every Z: %d; largest sum of w: %d' % (sizes, nn, w1, w0))
    # the sums of the forms of Theorem R1264'
    for sp in (3536, 3400, 3022, 2800, 2760, 2360):
        print('S\' at most %d: the row at most %d, below 131498 by %d' % (sp, 100980 + 18672 + sp + 8206, 131498 - (100980 + 18672 + sp + 8206)))
    print('3129:', 6 * 3129 + 3536 + 8206, 6 * 3130 + 3536 + 8206, 131498 - 100980)
    print('Remark L:', 705432 + 128870, 100980 + 18432 + 1936 + 7522, 130880 - 128870, (3022 + 8206) - (1936 + 7522), 18672 - 18432)
    print('R4:', 544 * 136 // 2, min(544 * 136 // 2, 544 * 6, 136 * 20), min(544, 544 * 6, 2 * 924), min(136, 136 * 20, 2 * 924), 2720 + 544 + 136 + 136, 136 + 2720 + 544)
    print('B22:', max(118 * 21, 2088 + 168, 78 * 21), max(96 * 21, 2088 + 168, 78 * 21), max(96 * 21, 2088 + 128, 70 * 21 + 128), 2216 + 544, 2256 + 544,
          max(20 * 118, 1968 + 160, 78 * 20), max(20 * 96, 1968 + 160, 78 * 20), max(20 * 96, 1968 + 120, 70 * 20 + 120))
elif part == '2':
    B = [x for x in (12, 538, 1344, 1402, 2028, 2360, 2361, 2610, 2681, 2838, 3364) for _ in (0, 1)]
    R22.analyse(B, 3465, 'the multiset on Z_3465:')
else:
    for k in range(5):
        primes = [7, 11, 13, 17][:k]
        n = 135
        for p in primes:
            n *= p
        X = []
        for r, a in zip([0, 0, 9, 18, 3, 6], [0, 1, 2, 3, 4, 4]):
            X += [C2.crtl([(r, 27), (a, 5)] + [(0, p) for p in primes])] * 2
        Y = []
        for t in range(3):
            for which in (0, 1):
                res = [(t, 27), (0, 5)]
                for i, p in enumerate(primes):
                    res.append(((which if C2.PATTERNS[i][t] == 1 else 1 - which), p))
                Y.append(C2.crtl(res))
        ds = L.divisors(n)
        SX, SY = L.signs(12), L.signs(6)
        sx, sy = SX.sum(axis=1), SY.sum(axis=1)
        bx = {d: C2.badset(X, d, SX) for d in ds}
        by = {d: C2.badset(Y, d, SY) for d in ds}
        ok = np.zeros((4096, 64), dtype=bool)
        both = np.zeros((4096, 64), dtype=bool)
        for d in ds:
            if d % 3:
                both |= np.outer(bx[d], by[d])
                continue
            e = d // 3 ** L.v3(d)
            ok |= np.outer(bx[d], by[d]) & ~np.outer(bx[e], by[e])
        ok &= (sx[:, None] + sy[None, :]) != 0
        print('Z_%d: the set of the proof %d; its subset P+ %d' % (n, int(ok.sum()), int((ok & ~both).sum())), flush=True)
