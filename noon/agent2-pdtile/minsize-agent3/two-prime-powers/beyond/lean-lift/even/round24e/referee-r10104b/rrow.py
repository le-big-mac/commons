# Referee's exact analysis of one multiset of twenty-four elements with 3-split (10,10,4):
# every set of the text from its definition, all 16777216 signings, every divisor. Own code.
import numpy as np
from math import comb
from rfb import *

W10 = {t: comb(10, (10 + t) // 2) for t in (-4, -2, 0, 2, 4)}

def union14(A, n, zpos):
    """A: fourteen elements; zpos: the positions (in A) of the four elements of Z.
    Returns the sets and numbers of Lemma S10104+ for A, from the definitions."""
    m = len(A)
    assert m == 14 and len(zpos) == 4
    st = sumtab(m)
    F0 = st == 0
    N = np.zeros(1 << m, dtype=bool)
    for e in divisors(n):
        if e % 3:
            N |= bad_direct(A, e)
    assert not (F0 & ~N).any()
    NP = N & ~F0
    idx = np.nonzero(NP)[0]
    # tau = minus the sum of the signs on Z
    zs = np.zeros(1 << m, dtype=np.int16)
    for z in zpos:
        zs += 1 - 2 * ((np.arange(1 << m) >> z) & 1)
    tau = -zs
    wt = np.array([W10[int(t)] for t in tau[idx]], dtype=np.int64)
    ll = live_levels(A, n, 5)
    if ll:
        i1 = ll[0]
        N5 = bad_direct(A, 5 ** i1) & ~F0
    else:
        i1 = None
        N5 = np.zeros(1 << m, dtype=bool)
    assert not (N5 & ~NP).any()
    i5 = np.nonzero(N5)[0]
    alleq = np.zeros(1 << m, dtype=bool)
    alleq[0] = True
    alleq[(1 << m) - 1] = True
    res = {
        'NP': NP, 'N': N, 'tau': tau, 'n_np': int(NP.sum()), 'Wt': int(wt.sum()), 'i1': i1,
        'n5': int(N5.sum()),
        'n5_sum10': bool((np.abs(st[i5]) == 10).all()),
        'n5_w252': int((tau[i5] == 0).sum()),
        'rest_alleq': bool(not (NP & ~N5 & ~alleq).any()),
        'n_rest': int((NP & ~N5).sum()),
        'Wt5': int(sum(W10[int(t)] for t in tau[i5])),
    }
    return res

def check14(r, tag=''):
    """the clauses that the text takes from T14's Lemma N14, and the numbers of Lemma S10104+ (asserted)."""
    assert r['n_np'] <= 34, (tag, r['n_np'])
    assert r['n5'] <= 32, tag
    assert r['n5_sum10'], (tag, 'a signing of N_5 without sum +-10')
    if r['n5'] > 0:
        assert r['rest_alleq'], (tag, 'N_5 not empty and a signing of N\' outside N_5 without fourteen equal signs')
        assert r['n5_w252'] <= 12, (tag, r['n5_w252'])
        assert r['Wt'] <= 7464, (tag, r['Wt'])
    else:
        assert r['n_np'] <= 30, (tag, r['n_np'])
        assert r['Wt'] <= 7560, (tag, r['Wt'])

def analyse(B, n, with_pi=True, with_xy=True):
    j0, cls = split3(B, n)
    assert j0 is not None
    cls = sorted(cls, key=lambda c: -len(c))
    assert [len(c) for c in cls] == [10, 10, 4], [len(c) for c in cls]
    Xe = [B[i] for i in cls[0]]
    Ye = [B[i] for i in cls[1]]
    Ze = [B[i] for i in cls[2]]
    Bo = Xe + Ye + Ze
    K = factor(n).get(3, 0)
    NN = 1 << 24
    N = np.zeros(NN, dtype=bool)
    L = {v: np.zeros(NN, dtype=bool) for v in range(1, K + 1)}
    B1 = None
    for d in divisors(n):
        v, e = v3(d)
        idx = bad_mitm(Bo, d, 12)
        if v == 0:
            N[idx] = True
            if d == 1:
                B1 = np.zeros(NN, dtype=bool)
                B1[idx] = True
        else:
            L[v][idx] = True
    ar = np.arange(NN, dtype=np.int32)
    st10 = sumtab(10).astype(np.int8)
    st4 = sumtab(4).astype(np.int8)
    sX = st10[ar & 1023]
    sY = st10[(ar >> 10) & 1023]
    sZ = st4[ar >> 20]
    del ar
    F0 = (sX + sY + sZ) == 0
    assert (F0 == B1).all()
    del B1
    out = {'j0': j0, 'X': Xe, 'Y': Ye, 'Z': Ze}
    out['F0'] = int(F0.sum())
    assert out['F0'] == 2704156
    # Lemma T below the split level
    for v in range(1, j0):
        assert not (L[v] & ~N).any(), 'bad at a level below j0 and not at e'
    II = L[j0]
    III = np.zeros(NN, dtype=bool)
    for v in range(j0 + 1, K + 1):
        III |= L[v]
    allbad = N | II | III
    out['bad'] = int(allbad.sum())
    outside = allbad & ~F0
    out['outside'] = int(outside.sum())
    E = (sX == sY) & (sY == sZ) & (sX != 0)
    out['E'] = int(E.sum())
    assert out['E'] == 381600
    assert not (E & ~II).any(), 'E not inside II'
    NP = N & ~F0
    out['NP'] = int(NP.sum())
    Sp = II & ~F0 & ~E
    out['Sp'] = int(Sp.sum())
    IIIo = III & ~F0 & ~NP
    out['IIIo'] = int(IIIo.sum())
    out['III_outF0'] = int((III & ~F0).sum())
    cov = E | Sp | IIIo | NP
    assert not (outside & ~cov).any(), 'cover fails'
    assert not (cov & ~outside).any()
    out['Sp_outNP'] = int((Sp & ~NP).sum())
    SX = Sp & (sY == sZ) & (sX != sY)
    SY = Sp & (sX == sZ) & (sY != sX)
    SZD = Sp & (sZ != sX) & (sZ != sY)
    out['SX'], out['SY'], out['SZD'] = int(SX.sum()), int(SY.sum()), int(SZD.sum())
    assert out['SX'] + out['SY'] + out['SZD'] == out['Sp']
    assert not (SX & SY).any() and not (SX & SZD).any() and not (SY & SZD).any()
    assert not (Sp & ~(SX | SY | SZD)).any()
    assert out['SZD'] <= 578 and out['SX'] <= 8568 and out['SY'] <= 8568 and out['Sp'] <= 17714
    # the unions of fourteen
    r1 = union14(Xe + Ze, n, [10, 11, 12, 13])
    r2 = union14(Ye + Ze, n, [10, 11, 12, 13])
    check14(r1, 'X u Z')
    check14(r2, 'Y u Z')
    for k in ('n_np', 'Wt', 'n5', 'n5_w252', 'n_rest', 'i1', 'Wt5'):
        out['XZ_' + k] = r1[k]
        out['YZ_' + k] = r2[k]
    # Lemma S10104 (1) for every signing of II (so also of S'), for the two unions with Z
    iII = np.nonzero(II)[0]
    xb = iII & 1023
    yb = (iII >> 10) & 1023
    zb = iII >> 20
    t1 = xb | ((zb ^ 15) << 10)
    t2 = yb | ((zb ^ 15) << 10)
    assert r1['N'][t1].all(), '(eps|X, -eps|Z) not in N(X u Z)'
    assert r2['N'][t2].all(), '(eps|Y, -eps|Z) not in N(Y u Z)'
    if with_xy:
        NXY = np.zeros(1 << 20, dtype=bool)
        XY = Xe + Ye
        for e in divisors(n):
            if e % 3:
                NXY[bad_mitm(XY, e, 10)] = True
        t3 = xb | ((yb ^ 1023) << 10)
        assert NXY[t3].all(), '(eps|X, -eps|Y) not in N(X u Y)'
        out['xy_checked'] = True
    # S_X signing by signing: theta in N'(X u Z), and for each theta at most w(tau(theta)) signings
    def per_theta(S, which, r, name):
        i = np.nonzero(S)[0]
        xb = i & 1023
        yb = (i >> 10) & 1023
        zb = i >> 20
        th = (xb if which == 'X' else yb) | ((zb ^ 15) << 10)
        assert r['NP'][th].all(), name + ': theta not in N\''
        c = np.bincount(th, minlength=1 << 14)
        return c
    wfull1 = np.array([W10[int(t)] for t in r1['tau']], dtype=np.int64)
    wfull2 = np.array([W10[int(t)] for t in r2['tau']], dtype=np.int64)
    c = per_theta(SX, 'X', r1, 'S_X')
    assert (c <= wfull1).all()
    assert out['SX'] <= r1['Wt']
    c = per_theta(SY, 'Y', r2, 'S_Y')
    assert (c <= wfull2).all()
    assert out['SY'] <= r2['Wt']
    # S_ZD: theta_1 in N'(X u Z), theta_2 in N'(Y u Z); at most 17 signings for each theta_1
    c = per_theta(SZD, 'X', r1, 'S_ZD')
    assert (c <= 17).all()
    c2 = per_theta(SZD, 'Y', r2, 'S_ZD')
    assert (c2 <= 17).all()
    out['SZD_max_per_theta1'] = int(c.max())
    assert out['Sp'] <= 578 + r1['Wt'] + r2['Wt']
    assert out['NP'] <= 30928
    if with_pi:
        ds = divisors(n)
        bX = {d: bad_direct(Xe, d) for d in ds}
        bY = {d: bad_direct(Ye, d) for d in ds}
        Pi = np.zeros((1024, 1024), dtype=bool)
        for d in ds:
            v, e = v3(d)
            if v >= 1:
                Pi |= np.outer(bX[d], bY[d]) & ~np.outer(bX[e], bY[e])
        s10 = sumtab(10)
        Pi &= (s10[:, None] + s10[None, :]) != 0
        out['Pi'] = int(Pi.sum())
        i3 = np.nonzero(IIIo)[0]
        assert (sZ[i3] == 0).all(), 'a signing of III° with a sum other than 0 on Z'
        assert Pi[i3 & 1023, (i3 >> 10) & 1023].all(), 'a signing of III° whose parts are not a pair of Pi'
        # how many of the pairs of Pi come from III°
        hit = np.zeros((1024, 1024), dtype=bool)
        hit[i3 & 1023, (i3 >> 10) & 1023] = True
        out['Pi_hit'] = int(hit.sum())
        assert out['IIIo'] <= 6 * out['Pi']
        out['nX'] = int((np.logical_or.reduce([bX[d] for d in ds if d % 3]) & (s10 != 0)).sum())
        out['nY'] = int((np.logical_or.reduce([bY[d] for d in ds if d % 3]) & (s10 != 0)).sum())
    return out

def line(o):
    s = ('bad %d = F0 %d + outside %d; E %d, S\' %d (S_X %d, S_Y %d, S_ZD %d; outside N\' %d), III° %d (III outside F0 %d), N\' %d'
         % (o['bad'], o['F0'], o['outside'], o['E'], o['Sp'], o['SX'], o['SY'], o['SZD'], o['Sp_outNP'], o['IIIo'], o['III_outF0'], o['NP']))
    s += ('; X u Z: |N\'| %d, |N_5| %d (weight-252 in N_5: %d), Wt %d; Y u Z: |N\'| %d, |N_5| %d (weight-252: %d), Wt %d'
          % (o['XZ_n_np'], o['XZ_n5'], o['XZ_n5_w252'], o['XZ_Wt'], o['YZ_n_np'], o['YZ_n5'], o['YZ_n5_w252'], o['YZ_Wt']))
    if 'Pi' in o:
        s += '; |Pi| %d, 6|Pi| %d, pairs of Pi met by III° %d; |N\'(X)| %d, |N\'(Y)| %d' % (o['Pi'], 6 * o['Pi'], o['Pi_hit'], o['nX'], o['nY'])
    return s
