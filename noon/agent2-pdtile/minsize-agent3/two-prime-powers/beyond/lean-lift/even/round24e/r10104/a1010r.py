"""R10104, after the referees' reports: referee r10104a's Argument R (at most 11076 pairs for every two classes of
ten), step by step, with the exact sets of one pair.  analyse_r(n, X, Y) runs a1010p.analyse_plus (all assertions of
Lemma A1010 and Lemma A1010+) and ASSERTS in addition, in sub-case (iii) (U = the class that splits first, of 3-split
(6,2,2) with O(U_6) not empty and v_6(U) >= j_V):
  (R1) no signing of U is bad at a d = 3^v e and not at e with j_U < v < j_V; every signing of N'(V) has at most 110
       partners in step (b), and step (b) has at most 110 |N'(V)| pairs;
  (R2) at every level v > j_U at most 80 signings of U are bad; step (a) has at most 80 pairs for each signing of
       O*(V) and each level >= j_V at which it is bad; for V of 3-split (4,4,2), (7,3), (4,3,3) these (signing, level)
       number at most 32, 36, 36;
  (R3) for V of 3-split (6,2,2): if O(V_6) is empty, |Pi| <= 10600 + 110 |N'(V)|; if v_6(U) < j_6(V), every signing of
       R_8(V) has at most 32 partners in step (a); if v_6(U) >= j_6(V), every signing of R_8(U) has at most 32
       partners of sum 0; in both |Pi| <= 10856 + 110 |N'(V)|;
  the number of the case as the argument has it, and |Pi| <= 11076 for EVERY pair; and the two sharpenings of
  Lemma A1010+ (the referee's change 4): for (7,3) first with j_3 >= j_Y, |Pi| <= 36 M_Y + 56 o*_Y; in (iii) with
  (6,2,2) twice, |Pi| <= 7560 + 640 + 3040 + 110 |N'(V)|.
Returns (case, |Pi|, the number of the case by Argument R, sizes with 'partners': the partners of each signing of
N'(V) in step (b))."""
import numpy as np
import r10lib as L
import a1010 as A
import a1010p as AP

INF = 99


def six(T, f, n, ds):
    """(j_6, v_6 or None, |Z_>=(T_6)|) for a class T of 3-split (6,2,2)"""
    T6 = [T[i] for i in f['cls'][0]]
    t6 = L.bad_table(T6, n, ds); s6 = L.sums(6); j6, _ = L.split(T6, n); j6 = INF if j6 is None else j6
    b6 = np.zeros(64, dtype=bool)
    for d in ds: b6 |= t6[d]
    O6 = np.flatnonzero(b6 & (s6 != 0))
    if len(O6) == 0: return j6, None
    lv = set()
    for k in O6: lv |= set(L.v3(d) for d in ds if t6[d][k])
    assert len(lv) == 1
    return j6, min(lv)


def analyse_r(n, X, Y):
    case, P, plus, info = AP.analyse_plus(n, X, Y)
    info['partners'] = []
    rnum = plus
    if case.startswith('K2'):
        ds = L.divisors(n)
        jX, _ = L.split(X, n); jY, _ = L.split(Y, n)
        jXv = INF if jX is None else jX; jYv = INF if jY is None else jY
        U, V = (X, Y) if jXv < jYv else (Y, X)
        tU = L.bad_table(U, n, ds); tV = L.bad_table(V, n, ds)
        fU = A.facts(U, n, ds, tU); fV = A.facts(V, n, ds, tV)
        jU, jV = fU['j'], fV['j']; sU, sV = fU['s'], fV['s']; nV = info['nV']
        okS = (sU[:, None] + sV[None, :]) != 0
        # step (b): kappa in N'(V), a common d of level below j_V
        accb = np.zeros((1024, 1024), dtype=bool)
        for d in ds:
            v = L.v3(d)
            if 0 < v < jV:
                e = d // 3 ** v
                accb |= np.outer(tU[d] & ~tU[e], tV[d] & tV[e])
        accb &= okS; accb[:, sV == 0] = False
        info['partners'] = sorted(int(x) for x in accb[:, fV['Np']].sum(axis=0))
        if case.startswith('K2 U=(7, 3)') and 'j_3 >= j_Y' in case:
            assert not accb.any(), ('(7,3), j_3 >= j_Y: step (b) is empty', n, X, Y)
            rnum = plus - 64 * nV
        if '(iii)' in case:
            oV, MV, _ = A.TAB[fV['sp']]
            # (R1)
            for d in ds:
                v = L.v3(d)
                if jU < v < jV: assert not (tU[d] & ~tU[d // 3 ** v]).any(), ('R1', n, X, Y, d)
            assert all(p <= 110 for p in info['partners']) and int(accb.sum()) <= 110 * nV, ('R1 partners', n, X, Y)
            # (R2)
            levU = sorted(set(L.v3(d) for d in ds if L.v3(d) > jU))
            for v in levU:
                a = np.zeros(1024, dtype=bool)
                for d in ds:
                    if L.v3(d) == v: a |= tU[d]
                assert int(a.sum()) <= 80, ('R2 alpha', n, U, v, int(a.sum()))
            acca = np.zeros((1024, 1024), dtype=bool); inc = 0
            levV = sorted(set(L.v3(d) for d in ds if L.v3(d) >= jV))
            badV = {v: np.zeros(1024, dtype=bool) for v in levV}
            for d in ds:
                v = L.v3(d)
                if v >= jV:
                    e = d // 3 ** v
                    acca |= np.outer(tU[d], tV[d]) & ~np.outer(tU[e], tV[e]); badV[v] |= tV[d]
            acca &= okS; acca[:, sV == 0] = False
            inc = sum(int((badV[v] & fV['Ostar']).sum()) for v in levV)
            assert int(acca.sum()) <= 80 * inc, ('R2 step (a)', n, X, Y, int(acca.sum()), inc)
            if fV['sp'] in ((4, 4, 2), (7, 3), (4, 3, 3)):
                assert inc <= oV, ('R2 levels', n, V, inc)
                rnum = 7560 + 8 * MV + 80 * oV + 110 * nV
            elif fV['sp'] != (6, 2, 2):
                rnum = 7560 + 8 * MV + 88 * oV + 110 * nV
            else:
                # (R3)
                j6U, v6U = six(U, fU, n, ds); j6V, v6V = six(V, fV, n, ds)
                assert v6U is not None and v6U >= jV
                r8U = fU['Ostar'] & ~fU['II']; r8V = fV['Ostar'] & ~fV['II']
                if v6V is None:
                    assert not r8V.any()
                    rnum = 10600 + 110 * nV; case += ' O(Y_6) empty'
                elif v6U < j6V:
                    assert all(int(x) <= 32 for x in acca[:, r8V].sum(axis=0)), ('R3 R_8(Y)', n, X, Y)
                    rnum = 10856 + 110 * nV; case += ' v_6(X) < j_6(Y)'
                else:
                    accB = np.zeros((1024, 1024), dtype=bool)
                    for d in ds:
                        v = L.v3(d)
                        if v > 0:
                            e = d // 3 ** v
                            accB |= np.outer(tU[d], tV[d]) & ~np.outer(tU[e], tV[e])
                    accB &= okS
                    assert all(int(x) <= 32 for x in accB[r8U][:, sV == 0].sum(axis=1)), ('R3 R_8(X)', n, X, Y)
                    rnum = 10856 + 110 * nV; case += ' v_6(X) >= j_6(Y)'
                assert P <= 7560 + 640 + 3040 + 110 * nV, ('A1010+ (2) with 110', n, X, Y, P)
    assert P <= rnum, ('ARGUMENT R, the case', case, n, X, Y, P, rnum)
    assert P <= 11076, ('ARGUMENT R', n, X, Y, P)
    return case, P, rnum, info


def rlist():
    """the largest number of each case by Argument R (n' = 2), and the largest of all"""
    sps = list(A.TAB); out = {}
    out['K1'] = max(A.k1(a, c) for a in sps for c in sps)
    for sp in sps:
        if sp == (6, 2, 2): continue
        out['K2 %s first' % (sp,)] = (252 * 36 + 128) if sp == (7, 3) else max(A.k2(sp, c, None, 2) for c in sps)
    out['(i)'] = max(A.k2((6, 2, 2), c, 'i', 2) for c in sps); out['(ii)'] = max(A.k2((6, 2, 2), c, 'ii', 2) for c in sps)
    for c in sps:
        o, M, _ = A.TAB[c]
        out['(iii) with %s' % (c,)] = 10856 + 220 if c == (6, 2, 2) else 7560 + 8 * M + (80 if c in ((4, 4, 2), (7, 3), (4, 3, 3)) else 88) * o + 220
    return out


if __name__ == '__main__':
    out = rlist(); top = max(out.values())
    assert top == 11076 and sorted(out.values())[-4:] == [10948, 11008, 11028, 11076]
    assert (out['(iii) with (4, 4, 2)'], out['(iii) with (7, 3)'], out['(iii) with (4, 3, 3)'], out['(iii) with (5, 5)']) == (10916, 10884, 10948, 10868)
    assert max(v for k, v in out.items() if k.startswith('(iii)') and k not in ('(iii) with (6, 2, 2)', '(iii) with (4, 4, 2)', '(iii) with (7, 3)', '(iii) with (4, 3, 3)')) == 10868
    print('Argument R, the numbers of the cases at n\' = 2: ' + '; '.join('%s: %d' % kv for kv in out.items()))
    print('the largest: %d (ASSERTED), then 11028, 11008, 10948 (ASSERTED); 6 times the largest: %d; 381600 + 17714 + %d + 30928 = %d; 501954 - it = %d' % (top, 6 * top, 6 * top, 381600 + 17714 + 6 * top + 30928, 501954 - (381600 + 17714 + 6 * top + 30928)))
