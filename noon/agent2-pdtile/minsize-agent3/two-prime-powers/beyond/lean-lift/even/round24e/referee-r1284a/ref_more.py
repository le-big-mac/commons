# Referee: (1) the arithmetic of Lemma A128 formed again; (2) a class of twelve with N'(X) empty and |II(X) \ F_0| = 114;
# (3) the lead counted a second time by the floating criterion; (4) |III°| of the lifts to twenty-four elements
# (Z = four equal elements), from the definition of badness for the whole signing (no Lemma T).
import sys, time, itertools
import numpy as np
from reflib import *
from ref_named import report

def arithmetic():
    b = {1: 0, 2: 2, 3: 2, 4: 6, 5: 8, 6: 22, 7: 28, 8: 78, 9: 96, 10: 292, 11: 344}
    out = {}
    for sp in T12II:
        if sp == (12,):
            continue
        m = 1
        for r in sp:
            m *= b[r]
        out[sp] = 8 * m + 70 * (T12II[sp] + T12III[sp])
    print('plain count 8 m_X + 70 a_X by 3-split of X:', ', '.join('%s: %d' % (sp, out[sp]) for sp in sorted(out, key=lambda s: -out[s])))
    for sp in C3TAB:
        if sp in ((8, 2, 2), (6, 4, 2), (7, 5)):
            continue
        assert out[sp] == C3TAB[sp], (sp, out[sp], C3TAB[sp])
    assert out[(8, 2, 2)] == 12716 and out[(6, 4, 2)] == 12192 and out[(7, 5)] == 11872
    amax = max(T12II[sp] + T12III[sp] for sp in T12II)
    print('largest a_X:', amax, [sp for sp in T12II if T12II[sp] + T12III[sp] == amax])
    assert amax == 146
    c2 = {sp: OTAB[sp] * 924 + (0 if sp == (6, 1, 1) else ZTAB[sp]) * 146 for sp in OTAB}
    print('(C2) without n\':', c2)
    assert c2 == C2TAB
    # (6,1,1): o*924 + M*146 with o + M <= 8
    assert max(o * 924 + (8 - o) * 146 for o in range(9)) == 7392
    s822 = {sp: 7980 + 32 * MTAB[sp] + 280 * OTAB[sp] for sp in OTAB if sp != (6, 1, 1)}
    s822[(6, 1, 1)] = max(7980 + 32 * (8 - o) + 280 * o for o in range(9))
    s642 = {sp: 8400 + 24 * MTAB[sp] + 240 * OTAB[sp] for sp in OTAB if sp != (6, 1, 1)}
    s642[(6, 1, 1)] = max(8400 + 24 * (8 - o) + 240 * o for o in range(9))
    s75 = {sp: min(10080, 5040 + 168 * MTAB[sp]) + 168 * OTAB[sp] for sp in OTAB if sp != (6, 1, 1)}
    s75[(6, 1, 1)] = max(min(10080, 5040 + 168 * (8 - o)) + 168 * o for o in range(9))
    s75f = {sp: 5040 + 72 * MTAB[sp] + 168 * OTAB[sp] for sp in OTAB if sp != (6, 1, 1)}
    s75f[(6, 1, 1)] = max(5040 + 72 * (8 - o) + 168 * o for o in range(9))
    print('(8,2,2) (iii):', s822)
    print('(6,4,2) (iii):', s642)
    print('(7,5) (iii):', s75)
    print('(7,5) (iii) with R1264\'s finer count 5040 + 72 M_Y + 168 o:', s75f, 'largest', max(s75f.values()))
    assert s822 == {(4, 2, 2): 10988, (5, 3): 10412, (6, 2): 10380, (6, 1, 1): 10220, (3, 3, 2): 9788, (4, 3, 1): 9660}
    assert s642 == {(4, 2, 2): 10896, (5, 3): 10464, (6, 2): 10320, (6, 1, 1): 10320, (3, 3, 2): 9936, (4, 3, 1): 9840}
    assert s75 == {(6, 2): 10752, (4, 2, 2): 10416, (5, 3): 7392, (3, 3, 2): 6720, (6, 1, 1): 6384, (4, 3, 1): 6048}
    assert max(s75f.values()) == 8592
    assert 7980 + 32 * 70 + 8 * 4 * 24 == 10988 and 114 * 70 == 7980 and 112 * 70 == 7840
    assert 8400 + 24 * 70 + 8 * 12 * 8 == 10848 and 120 * 70 == 8400 and 8400 + 1920 == 10320
    assert 1120 + 3920 + 448 == 5488 and 70 * 144 == 10080
    assert 2 * 932 + 4 * 584 + 4 * 146 + 24 * 8 == 4976
    assert 10896 + 32 * 8 == 11152 and 10220 + 24 * 8 == 10412 and 8268 + 256 == 8524
    # without Remark W (1): case (C3) plus 24 n'
    assert 10988 + 192 == 11180 and 382536 + 6 * 11180 + 16400 + 30928 == 496944
    assert (501954 - 382536 - 17456 - 30928) // 6 == 11839 and (501954 - 382536 - 17456 - 30928) % 6 == 0
    assert 6 * 11152 == 66912 and 382536 + 66912 + 16400 + 30928 == 496776 and 501954 - 496776 == 5178
    print('arithmetic: all assertions hold')

def lift_iii(name, n, X, Y):
    """B = X u Y u Z on Z_(3n), X in the class 0, Y in the class 1, Z = four equal elements in the class 2 modulo 3;
    counts over all signings of B, as triples (eta, kappa, sum on Z): the bad ones, and III° = bad at some d with
    9 | d, sum not 0, not bad at any e prime to 3.  Badness of the whole signing from the definition."""
    t0 = time.time()
    K = v3(n)
    m = n // 3 ** K
    N = 3 * n
    def lift(x, t):
        return crt([(3 * (x % 3 ** K) + t) % 3 ** (K + 1), x % m], [3 ** (K + 1), m])
    X2 = [lift(x, 0) for x in X]
    Y2 = [lift(y, 1) for y in Y]
    z = lift(0, 2)
    EX, EY = signmat(12), signmat(8)
    sX, sY = EX.sum(axis=1), EY.sum(axis=1)
    svals = np.array([-4, -2, 0, 2, 4])
    mult = np.array([1, 4, 6, 4, 1])
    anybad = np.zeros((4096, 256, 5), dtype=bool)
    iii = np.zeros((4096, 256, 5), dtype=bool)
    nn = np.zeros((4096, 256, 5), dtype=bool)
    for d in divisors(N):
        ps = prime_factors(d)
        shifts = []
        for r in range(len(ps) + 1):
            for S in itertools.combinations(ps, r):
                shifts.append((sum(d // p for p in S) % d, -1 if r % 2 else 1))
        pos = {}
        def col(b):
            c = {}
            for s, sg in shifts:
                q = (b + s) % d
                if q not in pos:
                    pos[q] = len(pos)
                c[pos[q]] = c.get(pos[q], 0) + sg
            return c
        cx = [col(b) for b in X2]
        cy = [col(b) for b in Y2]
        cz = col(z)
        npos = len(pos)
        MX = np.zeros((npos, 12), dtype=np.int32)
        MY = np.zeros((npos, 8), dtype=np.int32)
        wz = np.zeros(npos, dtype=np.int32)
        for i, c in enumerate(cx):
            for p, vv in c.items():
                MX[p, i] += vv
        for i, c in enumerate(cy):
            for p, vv in c.items():
                MY[p, i] += vv
        for p, vv in cz.items():
            wz[p] += vv
        RX = np.ascontiguousarray(EX @ MX.T)
        RY = EY @ MY.T
        table = {}
        for i in range(4096):
            table.setdefault(RX[i].tobytes(), []).append(i)
        badd = np.zeros((4096, 256, 5), dtype=bool)
        for si, s in enumerate(svals):
            T = np.ascontiguousarray((-(RY + int(s) * wz[None, :])).astype(RX.dtype))   # same integer type as RX (the first run compared int64 with int32 rows and found nothing: its lift lines in more.out are void)
            assert T.dtype == RX.dtype
            for k in range(256):
                hit = table.get(T[k].tobytes())
                if hit:
                    badd[hit, k, si] = True
        anybad |= badd
        v = v3(d)
        if v >= 2:
            iii |= badd
        if v == 0:
            nn |= badd
    tot = sX[:, None, None] + sY[None, :, None] + svals[None, None, :]
    w = mult[None, None, :]
    nbad = int((anybad * w).sum())
    f0 = tot == 0
    iiio = iii & ~f0 & ~nn
    n3 = int((iiio * w).sum())
    npr = int(((nn & ~f0) * w).sum())
    # the pairs (eta, kappa) that come from III° (with a part of sum 0 on Z)
    pairs0 = int(iiio[:, :, 2].sum())
    other = int((iiio[:, :, [0, 1, 3, 4]] * w[:, :, [0, 1, 3, 4]]).sum())
    print('%s lifted to twenty-four elements on Z_%d (Z = four equal elements): %d bad signings of 16777216; |III°| = %d = 6 * %d + %d '
          '(pairs with a part of sum 0 on Z; signings with another sum on Z); |N\'(B)| = %d  [%d s]'
          % (name, N, nbad, n3, pairs0, other, npr, time.time() - t0))
    sys.stdout.flush()
    return iiio[:, :, 2].copy()

if __name__ == '__main__':
    arithmetic()
    # (2) X of 3-split (8,2,2) at level 1 on Z_405: modulo 81 as the pair (a) (X_8 = [0,0,0,0,18,18,9,9], P = [2,2], P' = [1,1]);
    # modulo 5: X_8 = [0,0,1,1,2,2,3,4], P = [3,4], P' = [3,4]: X_8 u P and X_8 u P' are (2,2,2,2,2), X is (3,3,2,2,2).
    r81 = [0, 0, 0, 0, 18, 18, 9, 9, 2, 2, 1, 1]
    for name, r5 in (('(g1)', [0, 0, 1, 1, 2, 2, 3, 4, 3, 4, 3, 4]), ('(g2)', [3, 4, 0, 0, 1, 1, 2, 2, 3, 4, 3, 4]),
                     ('(g3)', [0, 1, 0, 1, 2, 2, 3, 4, 3, 4, 3, 4])):
        Xg = [crt([a, c], [81, 5]) for a, c in zip(r81, r5)]
        Ya = [0, 0, 0, 0, 165, 165, 330, 330]
        print(name, 'X =', Xg, 'modulo 5:', sorted(x % 5 for x in Xg))
        report(name, 405, Xg, Ya, True)
        lift_iii(name, 405, Xg, Ya)
    lift_iii('(a)', 405, [0, 0, 18, 18, 81, 81, 164, 164, 244, 244, 252, 252], [0, 0, 0, 0, 165, 165, 330, 330])
    lift_iii('(c)', 81, [0, 0, 3, 3, 3, 3, 6, 6, 27, 27, 54, 54], [1, 1, 1, 1, 10, 10, 19, 19])
    Xe = [0, 0, 84, 84, 378, 378, 1701, 1701, 1869, 1869, 2457, 2457]
    Ye = [0, 0, 0, 245, 1135, 1540, 2430, 2675]
    lift_iii('(e)', 2835, Xe, Ye)
    lift_iii('(d)', 405, [0, 0, 27, 27, 81, 81, 84, 84, 249, 249, 378, 378], [0, 0, 0, 0, 245, 245, 325, 325])
    # (3) the lead again, with the floating criterion at every divisor
    n = 6891885
    X2 = [0, 0, 204204, 204204, 918918, 918918, 4135131, 4135131, 4543539, 4543539, 5972967, 5972967]
    Y2 = [0, 0, 0, 6197555, 4191265, 2309230, 5904900, 898535]
    report('(lead)', n, X2, Y2, True)
    lift_iii('(lead)', n, X2, Y2)
