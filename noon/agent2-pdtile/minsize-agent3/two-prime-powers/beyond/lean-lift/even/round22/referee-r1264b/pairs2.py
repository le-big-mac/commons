"""Referee, second look: the statements added after the reports, on pairs (X, Y) of a class of twelve and a class of six
(classes taken with j_0 = 0, so the levels are 1..K on Z_(3^K m)).  Counter cnt.py (mine).
P  = the set that the proof of Lemma A22 counts: pairs (eta, kappa), bad at one common d with 3 | d, not both bad at the
     part e of that d prime to 3, sum(eta) + sum(kappa) != 0.
P+ = the pairs bad at one common d with 3 | d, with no common divisor prime to 3 at which both are bad, sums not adding to 0.
ASSERTED: Remark E1 (208, 56 and the two sums, in case (C2b)); Lemma A22+ for P+ in case (C2a) (the proof's count and 3048);
Remark E2 (1) K = 1: at most 2600, (2) K = 2: at most 3032, (3) who has more than 3096, (4) 2792; and Lemma A22's (C1), (C2a).
usage: pairs2.py seed seconds mode(random|c2a|few)"""
import sys, time, random
import numpy as np
import cnt
from w16 import crt_list


def split(M, K, start=1):
    for j in range(start, K + 1):
        cl = {}
        for pos, b in enumerate(M):
            cl.setdefault(b % 3 ** j, []).append(pos)
        if len(cl) > 1:
            return j, sorted(cl.values(), key=len, reverse=True)
    return None, None


def masks(M, n, divs):
    m = len(M)
    out = {}
    for d in divs:
        a = np.zeros(1 << m, bool)
        a[cnt.bad_at(M, d)] = True
        out[d] = a
    return out


def by_level(b, divs, K, size):
    lv = [np.zeros(size, bool) for _ in range(K + 1)]
    for d in divs:
        lv[cnt.v3(d)] |= b[d]
    return lv


def stats(X, Y, n):
    K = cnt.v3(n)
    divs = cnt.divisors(n)
    sX = cnt.class_sum(12, set(range(12))); sY = cnt.class_sum(6, set(range(6)))
    bx = masks(X, n, divs); by = masks(Y, n, divs)
    nz = (sX[:, None].astype(np.int16) + sY[None, :]) != 0
    P = np.zeros((4096, 64), bool); c3 = np.zeros((4096, 64), bool); c0 = np.zeros((4096, 64), bool)
    for d in divs:
        o = np.outer(bx[d], by[d])
        if d % 3 == 0:
            e = d // 3 ** cnt.v3(d)
            P |= o & ~np.outer(bx[e], by[e])
            c3 |= o
        else:
            c0 |= o
    P &= nz
    Pp = c3 & ~c0 & nz
    r = dict(P=int(P.sum()), Pp=int(Pp.sum()), K=K)
    xl = by_level(bx, divs, K, 4096); yl = by_level(by, divs, K, 64)
    jX, clX = split(X, K); jY, clY = split(Y, K)
    OY = np.zeros(64, bool)
    for v in range(K + 1):
        OY |= yl[v]
    OY &= (sY != 0)
    lvY = sorted(v for v in range(K + 1) if (yl[v] & OY).any())
    r['OY'] = int(OY.sum())
    assert r['OY'] <= 2 and len(lvY) <= 1, ('Fact K (i)', X, Y, n)
    vY = lvY[0] if lvY else None
    NX = xl[0] & (sX != 0)
    OX = np.zeros(4096, bool)
    for v in range(K + 1):
        OX |= xl[v]
    OX &= (sX != 0)
    OsX = np.zeros(4096, bool)
    if jX is not None:
        for v in range(jX, K + 1):
            OsX |= xl[v]
        OsX &= (sX != 0)
        IIX = xl[jX] & (sX != 0)
    else:
        IIX = np.zeros(4096, bool)
    ZY = np.zeros(64, bool)
    if jY is not None:
        for v in range(jY, K + 1):
            ZY |= yl[v]
        ZY &= (sY == 0)
    r.update(NX=int(NX.sum()), OX=int(OX.sum()), OsX=int(OsX.sum()), IIX=int(IIX.sum()), ZY=int(ZY.sum()), jX=jX, jY=jY, vY=vY)
    r['splitX'] = tuple(len(c) for c in clX) if clX else (12,)
    if vY is None:
        case = 'C1'
    elif jX is None or vY <= jX:
        case = 'C2a'
    else:
        case = 'C2b'
    r['case'] = case
    # Lemma A22 as returned
    if case == 'C1':
        assert r['P'] <= 20 * r['OsX'] <= 2920, ('C1', X, Y, n, r)
    if case == 'C2a':
        assert r['P'] <= 2 * (924 + r['NX']) + r['ZY'] * r['OX'] <= 3096, ('C2a', X, Y, n, r)
        b = 2 * (924 + r['NX']) + r['ZY'] * r['OsX'] + 2 * int((NX & ~OsX).sum())
        r['a22plus_bound'] = b
        assert r['Pp'] <= b <= 3048, ('LEMMA A22+ FAILS for P+', X, Y, n, r)
    assert r['P'] <= 3112, ('3112', X, Y, n, r)
    # Remark E2 (1), (2)
    if K == 1:
        assert r['P'] <= 2600, ('E2 (1) FAILS', X, Y, n, r)
    if K == 2:
        assert r['P'] <= 3032, ('E2 (2) FAILS', X, Y, n, r)
    sub = None
    if case == 'C2b' and r['splitX'] in ((8, 2, 2), (6, 4, 2)):
        big = clX[0]
        XB = [X[p] for p in big]
        mb = len(XB)
        bb = masks(XB, n, divs)
        sB = cnt.class_sum(mb, set(range(mb)))
        pr = np.zeros((1 << mb, 64), bool)
        for d in divs:
            pr |= np.outer(bb[d], by[d])
        pr &= ~np.outer(sB == 0, sY == 0)
        r['pairs_big'] = int(pr.sum())
        if mb == 8:
            assert r['pairs_big'] <= 208, ('P86\' 208 FAILS', X, Y, n, r)
            assert r['P'] <= 20 * r['IIX'] + 4 * r['pairs_big'] <= 20 * 114 + 832, ('E1 (8,2,2) FAILS', X, Y, n, r)
            j8, cl8 = split(XB, K, jX + 1)
            bl = by_level(bb, divs, K, 256)
            O8 = np.zeros(256, bool)
            for v in range(K + 1):
                O8 |= bl[v]
            O8 &= (sB != 0)
            lv8 = sorted(v for v in range(K + 1) if (bl[v] & O8).any())
            r.update(j8=j8, split8=tuple(len(c) for c in cl8) if cl8 else (8,), O8=int(O8.sum()), lv8=lv8)
            if not lv8:
                sub = 'i'
            elif min(lv8) < jY:
                sub = 'ii'
            else:
                sub = 'iii-low' if vY < j8 else 'iii-high'
            if sub == 'iii-high':
                assert r['P'] <= 2792, ('E2 (4) 2792 FAILS', X, Y, n, r)
        else:
            assert r['pairs_big'] <= 56, ('Remark 66 (b\') 56 FAILS', X, Y, n, r)
            assert r['P'] <= 20 * r['IIX'] + 12 * r['pairs_big'] <= 20 * 120 + 672, ('E1 (6,4,2) FAILS', X, Y, n, r)
    r['sub'] = sub
    if r['P'] > 3096:
        ok = (case == 'C2b' and r['splitX'] == (8, 2, 2) and r['IIX'] == 114 and r.get('split8') == (4, 2, 2) and r['jX'] < r['j8'] < r['jY'])
        assert ok, ('E2 (3) FAILS', X, Y, n, r)
    return r


PRIMES = [5, 7, 11, 13]


def gen(rnd, mode):
    if mode == 'few':
        K = rnd.choice((1, 2, 2))
    elif mode == 'c2a':
        K = rnd.choice((2, 3, 3))
    else:
        K = rnd.choice((2, 3, 4, 4))
    np_ = rnd.choice((0, 1, 1, 2, 2, 3)) if mode != 'c2a' else rnd.choice((1, 2, 2, 3))
    ps = PRIMES[:np_] if rnd.random() < 0.7 else rnd.sample(PRIMES, np_)
    # X: six pairs, base-3 digits
    xd = [[0] * K for _ in range(6)]
    yd = [[0] * K for _ in range(3)]
    shape = rnd.random()
    if mode == 'c2a':
        # Y splits (2,2,2) at level jY; X does not split below jY
        jY = rnd.randrange(1, K + 1)
        for t in range(3):
            yd[t][jY - 1] = t
            for l in range(jY, K):
                yd[t][l] = rnd.choice((0, 0, rnd.randrange(3)))
        for l in range(jY - 1, K):
            pal = rnd.choice(([0, 0, 0, 0, 1, 2], [0, 0, 0, 0, 0, 0], [0, 0, 1, 1, 2, 2], [0, 0, 0, 1, 1, 2], [0, 0, 0, 0, 0, 1]))
            pal = pal[:]
            rnd.shuffle(pal)
            for t in range(6):
                xd[t][l] = pal[t] if rnd.random() < 0.9 else rnd.randrange(3)
    else:
        if shape < 0.5 and K >= 3:
            # the tree of the pair with 3112: (8,2,2), then (4,2,2), then (2,2); Y (2,2,2) at a level above
            l1, l2, l3 = sorted(rnd.sample(range(K), 3)) if K >= 3 else (0, 1, 1)
            a = [0, 0, 0, 0, 1, 2]
            for t in range(6):
                xd[t][l1] = a[t]
            b = [0, 0, 1, 2]
            for t in range(4):
                xd[t][l2] = b[t]
            xd[0][l3] = 0; xd[1][l3] = 1
            jl = rnd.choice((l2, l3, l3, min(K - 1, l3 + 1), l1))
            for t in range(3):
                yd[t][jl] = t
        else:
            for l in range(K):
                pal = rnd.choice(([0, 0, 0, 0, 1, 2], [0, 0, 0, 1, 1, 2], [0, 0, 1, 1, 2, 2], [0] * 6, [0, 0, 0, 0, 0, 1], [0, 0, 0, 1, 1, 1]))
                pal = pal[:]
                rnd.shuffle(pal)
                for t in range(6):
                    xd[t][l] = pal[t]
            jl = rnd.randrange(K)
            ysh = rnd.choice(([0, 1, 2], [0, 1, 2], [0, 0, 1], [0, 0, 0]))
            for t in range(3):
                yd[t][jl] = ysh[t]
                for l in range(jl + 1, K):
                    yd[t][l] = rnd.choice((0, 0, rnd.randrange(3)))
    x3 = [sum(dg * 3 ** l for l, dg in enumerate(row)) for row in xd]
    y3 = [sum(dg * 3 ** l for l, dg in enumerate(row)) for row in yd]
    xr = [x3]; yr = [(y3, y3)]
    mods = [3 ** K]
    for p in ps:
        m = rnd.random()
        if p == 5 and m < 0.6:
            a = rnd.sample(range(5), 5)
            v = a + [rnd.choice(a)]
            rnd.shuffle(v)
        elif m < 0.8:
            v = [rnd.randrange(p)] * 6
        else:
            v = [rnd.randrange(p) for _ in range(6)]
        xr.append(v)
        m = rnd.random()
        if m < 0.35:
            c = rnd.randrange(p); ya = [c] * 3; yb = [c] * 3
        elif m < 0.75:
            # the device: the two elements of a pair differ modulo p, by a sign pattern
            al, be = rnd.sample(range(p), 2)
            pat = rnd.choice(((1, 1, 1), (1, 1, -1), (1, -1, 1), (-1, 1, 1)))
            ya = [al if s > 0 else be for s in pat]; yb = [be if s > 0 else al for s in pat]
        else:
            ya = [rnd.randrange(p) for _ in range(3)]; yb = ya[:] if rnd.random() < 0.5 else [rnd.randrange(p) for _ in range(3)]
        yr.append((ya, yb))
        mods.append(p)
    n = 1
    for q in mods:
        n *= q
    X = []
    for t in range(6):
        b = crt_list([xr[k][t] for k in range(len(mods))], mods)
        X += [b, b]
    Y = []
    for t in range(3):
        Y.append(crt_list([yr[k][0][t] for k in range(len(mods))], mods))
        Y.append(crt_list([yr[k][1][t] for k in range(len(mods))], mods))
    return X, Y, n


if __name__ == '__main__':
    seed, secs, mode = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
    rnd = random.Random(seed)
    t0 = time.time()
    # named: the first referee's pair on Z_2297295 reduced modulo 135, 945, 10395 (case (C2a))
    X0 = [0, 0, 1837836, 1837836, 612612, 612612, 1684683, 1684683, 204204, 204204, 2246244, 2246244]
    Y0 = [1216215, 94095, 1093015, 812890, 386750, 2114750]
    for n in (135, 945, 10395):
        r = stats([x % n for x in X0], [y % n for y in Y0], n)
        print('named pair modulo', n, ': case', r['case'], 'P', r['P'], 'P+', r['Pp'], 'bound of the proof of A22+', r.get('a22plus_bound'), flush=True)
    best = {}
    cnts = {}
    nn = 0
    while time.time() - t0 < secs:
        X, Y, n = gen(rnd, mode)
        r = stats(X, Y, n)
        nn += 1
        key = r['case'] + ('' if r['case'] != 'C2b' else ' ' + str(r['splitX']) + (' ' + r['sub'] if r['sub'] else ''))
        cnts[key] = cnts.get(key, 0) + 1
        for name, val in (('P ' + key, r['P']), ('P+ ' + r['case'], r['Pp']), ('P with K=%d' % r['K'], r['P']), ('pairs(X_8 or X_6, Y) ' + str(r['splitX']), r.get('pairs_big', -1))):
            if val > best.get(name, (-1,))[0]:
                best[name] = (val, n, X, Y)
    print('pairs (X, Y) checked:', nn, 'in', round(time.time() - t0), 's, mode', mode, '; no assertion failed')
    for k in sorted(cnts):
        print('   case', k, ':', cnts[k])
    for k in sorted(best):
        if best[k][0] >= 0:
            print('   largest', k, ':', best[k][0], 'on Z_%d' % best[k][1], 'X', best[k][2], 'Y', best[k][3])
