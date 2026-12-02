# Referee, second look: clause (once) of Lemma F86 (statement 9) on triples built for its case:
# O(Z) not empty, j_Y <= v_Z < j_X, N'(X) not empty.  Own counter (refcore.badat), all triples of signings.
import sys, time, random, itertools
import numpy as np
import refcore as rc

def flat(el, d):
    h = len(el) // 2
    return rc.badat(el, d, h).T.ravel()

def crt(r3, r5, q3):
    n = q3 * 5
    return (r3 * 5 * pow(5, -1, q3) + r5 * q3 * pow(q3, -1, 5)) % n

def build(jY, vZ, jX, v6, y5, z5, x5):
    q3 = 243
    X3 = [t * 3 ** (v6 - 1) for t in (0, 0, 1, 1, 2, 2)] + [3 ** (jX - 1)] * 2 + [2 * 3 ** (jX - 1)] * 2
    Y3 = [0, 0, 0, 0] + [3 ** (jY - 1)] * 2 + [2 * 3 ** (jY - 1)] * 2
    Z3 = [t * 3 ** (vZ - 1) for t in (0, 0, 1, 1, 2, 2)]
    X = [crt(a, b, q3) for a, b in zip(X3, x5)]; Y = [crt(a, b, q3) for a, b in zip(Y3, y5)]; Z = [crt(a, b, q3) for a, b in zip(Z3, z5)]
    return X, Y, Z, q3 * 5

def one(X, Y, Z, n, st):
    divs = rc.divisors(n)
    bX = {d: flat(X, d) for d in divs}; bY = {d: flat(Y, d) for d in divs}; bZ = {d: flat(Z, d) for d in divs}
    sX = rc.signs(10).sum(axis=1); sY = rc.signs(8).sum(axis=1); sZ = rc.signs(6).sum(axis=1)
    jX = rc.splitlevel(X, n, 3); jY = rc.splitlevel(Y, n, 3); jZ = rc.splitlevel(Z, n, 3)
    lev = {d: rc.v3(d) for d in divs}; maxv = max(lev.values())
    def badlev(b, v):
        out = np.zeros_like(b[1])
        for d in divs:
            if lev[d] == v: out |= b[d]
        return out
    # O(Z) and its level
    OZ = np.zeros(64, dtype=bool)
    for d in divs: OZ |= bZ[d]
    OZ &= (sZ != 0)
    levsZ = sorted({v for v in range(0, maxv + 1) if (badlev(bZ, v) & OZ).any()})
    if not OZ.any() or len(levsZ) != 1: return 'no O(Z) on one level'
    vZ = levsZ[0]
    if not (jY is not None and jX is not None and jY <= vZ < jX): return 'not the case'
    # N'(X)
    NX = np.zeros(1024, dtype=bool)
    for d in divs:
        if lev[d] == 0 and d > 1: NX |= bX[d]
    NX &= (sX != 0); nprime = int(NX.sum())
    # the triples
    def outer(a, b, c): return a[:, None, None] & b[None, :, None] & c[None, None, :]
    Thi = np.zeros((1024, 256, 64), dtype=bool); Tlo = Thi.copy(); caseL = Thi.copy(); caseK = Thi.copy()
    for d in divs:
        v = lev[d]
        if v == 0: continue
        e = d // 3 ** v
        A = outer(bX[d], bY[d], bZ[d])
        if not A.any(): continue
        Wd = A & ~outer(bX[e], bY[e], bZ[e])
        if v >= jX: Thi |= Wd
        else:
            Tlo |= Wd
            caseL |= A & ~bZ[e][None, None, :]
            caseK |= A & ~bY[e][None, :, None]
    zero3 = outer(sX == 0, sY == 0, sZ == 0)
    cmask = (sY == 0)[None, :, None] & (sZ == 0)[None, None, :]
    TC = (Thi | Tlo) & ~zero3 & cmask
    TClo = Tlo & ~zero3 & cmask
    # the numbers of the frame
    def ZBY(w):
        out = np.zeros(256, dtype=bool)
        for d in divs:
            if lev[d] >= w: out |= bY[d]
        return out & (sY == 0)
    W = ZBY(jY); wY = int(W.sum())
    qb = lambda w: 8 if w >= jZ else 20
    OX = np.zeros(1024, dtype=bool)
    for d in divs: OX |= bX[d]
    OX &= (sX != 0)
    first = 0
    for eta in np.flatnonzero(OX):
        mu = [v for v in range(jX, maxv + 1) if any(bX[d][eta] for d in divs if lev[d] == v)]
        if mu: first += int(ZBY(mu[0]).sum()) * qb(mu[0])
    once = first + nprime * 20 * wY
    ret = first + nprime * (8 * int(ZBY(vZ).sum()) + 20 * wY)
    tc = int(TC.sum())
    assert tc <= once <= ret, ('clause (once)', X, Y, Z, tc, once, ret)
    # the two cases of the proof: every triple with a witness below j_X has eta in N'(X), kappa among the w_Y, lambda of sum 0
    lo = TClo
    assert not (lo & ~NX[:, None, None]).any(), ('eta not in N\'(X)', X, Y, Z)
    assert not (lo & ~W[None, :, None]).any(), ('kappa not among the w_Y', X, Y, Z)
    per = lo.sum(axis=(1, 2))
    assert per.max() <= 20 * wY
    nL = int((caseL & lo).sum()); nK = int((caseK & lo).sum()); nLK = int((caseL & caseK & lo).sum()); nlo = int(lo.sum())
    assert nlo == nL + nK - nLK, ('the two cases do not cover', nlo, nL, nK, nLK)
    # in case L: kappa bad at level v_Z, lambda in Z_>= ; counted with how many partners
    st['triples'] += 1
    if nprime: st['with N\'(X) not empty'] += 1
    if nlo: st['with a witness below j_X'] += 1
    if nL and nK: st['with both cases met'] += 1
    if nL: st['case L met'] += 1
    if nK: st['case K met'] += 1
    st['largest number below j_X'] = max(st['largest number below j_X'], nlo)
    st['least room of (once)'] = min(st['least room of (once)'], once - tc)
    st['largest (returned bound) - (once)'] = max(st['largest (returned bound) - (once)'], ret - once)
    if nprime: st['least 20 n\' w_Y minus the triples below j_X'] = min(st['least 20 n\' w_Y minus the triples below j_X'], nprime * 20 * wY - nlo)
    st['largest T'] = max(st['largest T'], int(((Thi | Tlo) & ~zero3).sum()))
    return (tc, once, ret, nlo, nL, nK, nLK, wY, int(ZBY(vZ).sum()), nprime)

if __name__ == '__main__':
    tl = float(sys.argv[1]); seed = int(sys.argv[2]); rnd = random.Random(seed); t0 = time.time()
    st = {'triples': 0, 'with N\'(X) not empty': 0, 'with a witness below j_X': 0, 'with both cases met': 0, 'case L met': 0, 'case K met': 0,
          'largest number below j_X': 0, 'least room of (once)': 10 ** 9, 'largest (returned bound) - (once)': 0, 'least 20 n\' w_Y minus the triples below j_X': 10 ** 9, 'largest T': 0}
    levels = [(jY, vZ, jX, v6) for jY in range(1, 6) for vZ in range(jY, 6) for jX in range(vZ + 1, 6) for v6 in range(jX + 1, 6)]
    ypat = [[0] * 8, [0, 0, 0, 1, 0, 1, 0, 1], [0, 1, 0, 0, 0, 1, 0, 1], [0, 1, 1, 1, 0, 1, 0, 1], [0, 0, 1, 1, 0, 1, 0, 1], [0, 0, 0, 0, 0, 1, 0, 1], [0, 0, 0, 1, 0, 0, 1, 1], [0, 1, 2, 3, 0, 1, 0, 1]]
    zpat = [[0] * 6, [0, 1, 0, 1, 0, 1], [0, 0, 1, 1, 2, 2], [0, 0, 0, 0, 0, 1], [0, 1, 0, 1, 0, 0], [0, 0, 1, 1, 0, 0]]
    xpats = [[0, 0, 1, 1, 2, 2, 3, 3, 4, 4], [0, 0, 3, 3, 1, 1, 4, 4, 2, 2]]
    todo = [(lv, y, z, x) for lv in levels for y in ypat for z in zpat for x in xpats]
    rnd.shuffle(todo)
    # the referee r1086a's order first: all patterns for the first levels
    notcase = {}; shown = 0
    for (lv, y, z, x) in todo:
        if time.time() - t0 > tl: break
        X, Y, Z, n = build(*lv, y, z, x)
        r = one(X, Y, Z, n, st)
        if isinstance(r, str): notcase[r] = notcase.get(r, 0) + 1; continue
        if r[4] and r[5] and shown < 4:
            shown += 1
            print('  levels (j_Y, v_Z, j_X, v_6) =', lv, 'Y at 5', y, 'Z at 5', z, ': T_C', r[0], '<= once', r[1], '<= as returned', r[2], '; below j_X', r[3], '= case L', r[4], '+ case K', r[5], '- both', r[6], '; w_Y', r[7], 'ZB_Y(v_Z)', r[8], "n'", r[9])
    print('level choices', len(levels), 'built in all', len(todo))
    print(st)
    print('not counted:', notcase)
    print('every assertion held; %.0f s' % (time.time() - t0))
