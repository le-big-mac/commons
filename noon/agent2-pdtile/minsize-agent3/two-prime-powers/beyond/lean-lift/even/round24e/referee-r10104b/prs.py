# Second look: Statement 1R (referee r10104a's Argument R) against pairs of classes of ten, from the definitions.
# Own code (rfb.py for "bad at d"). For a pair (X, Y) on Z_n: Pi(X, Y) from the definition; the case of Lemma A1010;
# in sub-case (iii) the steps (R1), (R2), (R3) with the exact sets; the number of the pair's own case; 11076.
import numpy as np
from rfb import *

TAB = {(9, 1): (0, 0, 0), (8, 2): (16, 140, 156), (7, 3): (36, 28, 56), (6, 4): (12, 120, 132), (5, 5): (32, 34, 64),
       (8, 1, 1): (26, 26, 0), (7, 2, 1): (0, 0, 0), (6, 3, 1): (24, 24, 0), (5, 4, 1): (20, 0, 0), (6, 2, 2): (38, 80, 88),
       (5, 3, 2): (28, 24, 32), (4, 4, 2): (32, 72, 72), (4, 3, 3): (36, 36, 24)}
S10 = sumtab(10)

def info(C, n, ds):
    """bad tables, split level, 3-split, level sets of one class"""
    K = factor(n).get(3, 0)
    tb = {d: bad_direct(C, d) for d in ds}
    j, cls = split3(C, n)
    sizes = tuple(sorted((len(c) for c in cls), reverse=True)) if j else (len(C),)
    lev = {v: np.zeros(1 << len(C), dtype=bool) for v in range(K + 1)}
    for d in ds:
        lev[v3(d)[0]] |= tb[d]
    return dict(tb=tb, j=j, cls=cls, sizes=sizes, lev=lev, K=K)

def six(C, I, n, ds):
    """for a class of ten with 3-split (6,2,2): the class of six, its split level, O of it, the levels of O"""
    c6 = [c for c in I['cls'] if len(c) == 6][0]
    K6 = [C[i] for i in c6]
    j6, _ = split3(K6, n)
    s6 = sumtab(6)
    O = np.zeros(64, dtype=bool)
    levs = set()
    for d in ds:
        b = bad_direct(K6, d) & (s6 != 0)
        if b.any():
            O |= b
            levs.add(v3(d)[0])
    assert len(levs) <= 1, 'Fact K (i): O of a class of six at two levels'
    assert int(O.sum()) <= 2
    return dict(idx=c6, j6=j6, nO=int(O.sum()), v6=(levs.pop() if levs else None))

def analyse(X, Y, n, want_r=True):
    ds = divisors(n)
    IX = info(X, n, ds); IY = info(Y, n, ds)
    INF = 99
    jx = IX['j'] or INF; jy = IY['j'] or INF
    if jx > jy:
        X, Y, IX, IY, jx, jy = Y, X, IY, IX, jy, jx
    K = IX['K']
    bX, bY = IX['tb'], IY['tb']
    # Pi by the definition, and by the level of the common d
    Pv = {}
    for d in ds:
        v, e = v3(d)
        if v >= 1:
            m = np.outer(bX[d], bY[d]) & ~np.outer(bX[e], bY[e])
            if v in Pv: Pv[v] |= m
            else: Pv[v] = m
    nz = (S10[:, None] + S10[None, :]) != 0
    Pi = np.zeros((1024, 1024), dtype=bool)
    for v in Pv:
        Pv[v] &= nz
        Pi |= Pv[v]
    npi = int(Pi.sum())
    sx0 = S10 == 0
    typeB = int(Pi[~sx0][:, sx0].sum())
    NpY = np.zeros(1024, dtype=bool)
    for d in ds:
        if d % 3: NpY |= bY[d]
    NpY &= ~sx0
    nY = int(NpY.sum())
    assert nY <= 2
    out = dict(pi=npi, B=typeB, nY=nY, sx=IX['sizes'], sy=IY['sizes'], jx=jx, jy=jy)
    # the case
    if jx == INF:
        case = 'K0'; bound = 0
    elif jx == jy:
        case = 'K1'; bound = 7524
    elif IX['sizes'] != (6, 2, 2):
        case = 'K2 X=%s' % (IX['sizes'],)
        bound = 9200 if IX['sizes'] == (7, 3) else {(9, 1): 0, (8, 2): 10272, (6, 4): 8304, (5, 5): 10628, (8, 1, 1): 6656, (7, 2, 1): 0,
                                                     (6, 3, 1): 6144, (5, 4, 1): 5080, (5, 3, 2): 8376, (4, 4, 2): 11008, (4, 3, 3): 10128}[IX['sizes']]
    else:
        SX = six(X, IX, n, ds)
        if SX['nO'] == 0:
            case = '(i)'; bound = 10820
        elif SX['v6'] < jy:
            case = '(ii)'; bound = 11028
        else:
            case = '(iii) Y=%s' % (IY['sizes'],)
            assert jy < INF
            oY, MY, mY = TAB[IY['sizes']]
            # (R1): a signing of X bad at d and not at e with j_X < v < j_Y does not exist
            H = np.zeros(1024, dtype=bool)        # bad at d of level j_X and not at e
            Hlow = np.zeros(1024, dtype=bool)     # bad at d and not at e, j_X <= v < j_Y
            for d in ds:
                v, e = v3(d)
                if jx < v < jy:
                    assert not (bX[d] & ~bX[e]).any(), '(R1) fails: bad at d and not at e between the split levels'
                if v == jx:
                    H |= bX[d] & ~bX[e]
                if jx <= v < jy:
                    Hlow |= bX[d] & ~bX[e]
            assert int(H.sum()) <= 110 and (H == Hlow).all()
            # step (b): the partners of each signing of N'(Y) by common d of level below j_Y
            stepb = np.zeros((1024, 1024), dtype=bool)
            for v in Pv:
                if v < jy: stepb |= Pv[v]
            stepb[:, sx0] = False                 # step (b) is about kappa outside F_0 (types A and C)
            # every such pair with a common d below j_Y has kappa in N'(Y)
            assert not stepb[:, ~NpY].any(), 'a pair with a common d below j_Y whose kappa is not in N\'(Y)'
            pb = stepb.sum(axis=0)
            assert pb.max() <= 110, ('(R1): more than 110 partners', int(pb.max()))
            out['partners_b'] = sorted(int(x) for x in pb[NpY])
            nb = int(stepb.sum())
            assert nb <= 110 * nY
            # (R2): step (a): pairs with kappa outside F_0 and a common d of level >= j_Y
            I = 0
            stepa = np.zeros((1024, 1024), dtype=bool)
            for v in range(jy, K + 1):
                assert int(IX['lev'][v].sum()) <= 80, ('alpha_X(v) > 80', v)
                kv = IY['lev'][v] & ~sx0
                I += int(kv.sum())
                if v in Pv:
                    m = Pv[v][:, ~sx0]
                    assert m.sum(axis=0).max() <= 80, '(R2): more than 80 partners for one (kappa, level)'
                    stepa[:, ~sx0] |= m
            na = int(stepa.sum())
            assert na <= 80 * I
            out['I'] = I
            if IY['sizes'] == (4, 4, 2): assert I <= 32, I
            if IY['sizes'] == (7, 3): assert I <= 36, I
            if IY['sizes'] == (4, 3, 3): assert I <= 36, I
            # types A and C are step (a) and step (b) together
            AC = Pi[:, ~sx0]
            assert not (AC & ~(stepa[:, ~sx0] | stepb[:, ~sx0])).any()
            assert typeB <= 7560 + 8 * MY
            if IY['sizes'] in ((4, 4, 2), (7, 3), (4, 3, 3)):
                bound = 7560 + 8 * MY + 80 * oY + 110 * nY
                assert 7560 + 8 * MY + 80 * oY + 220 == {(4, 4, 2): 10916, (7, 3): 10884, (4, 3, 3): 10948}[IY['sizes']]
            elif IY['sizes'] != (6, 2, 2):
                bound = 7560 + 8 * MY + 88 * oY + 110 * nY
                assert 7560 + 8 * MY + 88 * oY + 220 <= 10868
            else:
                SY = six(Y, IY, n, ds)
                # every signing of O*(Y) has one level from j_Y on
                cnt = np.zeros(1024, dtype=int)
                for v in range(jy, K + 1): cnt += (IY['lev'][v] & ~sx0)
                assert cnt.max() <= 1
                if SY['nO'] == 0:
                    case += ' O(Y_6) empty'; bound = 10600 + 110 * nY
                    assert na <= 30 * 80 and typeB <= 7560 + 640
                elif SX['v6'] < SY['j6']:
                    case += ' v_6(X) < j_6(Y)'; bound = 10856 + 110 * nY
                    # the signings of R_8(Y) (bad from j_Y on at v_6(Y) only) have at most 32 partners in step (a)
                    r8y = IY['lev'][SY['v6']] & ~sx0 & ~IY['lev'][jy]
                    assert int(r8y.sum()) <= 8
                    if r8y.any(): assert stepa[:, r8y].sum(axis=0).max() <= 32
                    assert na <= 30 * 80 + 8 * 32 and typeB <= 7560 + 640
                else:
                    case += ' v_6(X) >= j_6(Y)'; bound = 10856 + 110 * nY
                    # the signings of R_8(X) have at most 32 partners of sum 0
                    r8x = IX['lev'][SX['v6']] & ~sx0 & ~IX['lev'][jx]
                    assert int(r8x.sum()) <= 8
                    if r8x.any(): assert Pi[r8x][:, sx0].sum(axis=1).max() <= 32
                    assert typeB <= 7560 + 8 * 32 and na <= 38 * 80
            assert npi == typeB + int(AC.sum())
    assert npi <= bound, (case, npi, bound)
    assert npi <= 11076
    out['case'] = case; out['bound'] = bound
    return out
