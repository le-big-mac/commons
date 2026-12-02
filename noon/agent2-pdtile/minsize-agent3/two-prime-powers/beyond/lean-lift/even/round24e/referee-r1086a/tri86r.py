# Referee's exact count of the set T of Lemma F86 for a triple X (ten), Y (eight), Z (six) on Z_n,
# from the definition, with the three bounds of Lemma F86 formed from the actual numbers of the triple.
# usage: tri86r.py built | family | seven | random N SEED NREP
import sys, time, random
import numpy as np
from rlib86 import divisors, v3, bad_set, sums, split_level, three_split, crt

INF = 10 ** 6


def class_data(elems, n):
    m = len(elems)
    k = v3(n)
    B = {d: bad_set(elems, d) for d in divisors(n)}
    lev = [np.zeros(1 << m, dtype=bool) for _ in range(k + 1)]
    for d in B:
        lev[v3(d)] |= B[d]
    return B, lev


def count_T(X, Y, Z, n, check=True, verbose=False):
    k = v3(n)
    BX, LX = class_data(X, n)
    BY, LY = class_data(Y, n)
    BZ, LZ = class_data(Z, n)
    sx, sy, sz = sums(10), sums(8), sums(6)
    T = np.zeros((1024, 256, 64), dtype=bool)
    for d in divisors(n):
        v = v3(d)
        if v == 0:
            continue
        e = d // 3 ** v
        ix, iy, iz = np.nonzero(BX[d])[0], np.nonzero(BY[d])[0], np.nonzero(BZ[d])[0]
        if len(ix) == 0 or len(iy) == 0 or len(iz) == 0:
            continue
        alle = BX[e][ix][:, None, None] & BY[e][iy][None, :, None] & BZ[e][iz][None, None, :]
        T[np.ix_(ix, iy, iz)] |= ~alle
    zero = (sx == 0)[:, None, None] & (sy == 0)[None, :, None] & (sz == 0)[None, None, :]
    T &= ~zero
    tot = int(T.sum())
    TA = int(T[:, sy != 0, :].sum())
    T0 = T[:, sy == 0, :]
    TB = int(T0[:, :, sz != 0].sum())
    TC = int(T0[:, :, sz == 0].sum())
    assert TA + TB + TC == tot
    res = {'T': tot, 'A': TA, 'B': TB, 'C': TC}
    # the numbers of the three classes
    jX, jY, jZ = split_level(X, n), split_level(Y, n), split_level(Z, n)
    JX = INF if jX is None else jX
    alpha = [int(l.sum()) for l in LX]
    NX = np.zeros(1024, dtype=bool)
    for d in BX:
        if d % 3:
            NX |= BX[d]
    nprime = int((NX & (sx != 0)).sum())
    # O*(X) with mu
    mu = {}
    if jX is not None:
        for v in range(k, jX - 1, -1):
            for i in np.nonzero(LX[v] & (sx != 0))[0]:
                mu[int(i)] = v
    # Y
    anyY = np.zeros(256, dtype=bool)
    for l in LY:
        anyY |= l
    OY = np.nonzero(anyY & (sy != 0))[0]
    aY = {}
    for i in OY:
        ls = [v for v in range(k + 1) if LY[v][i]]
        assert len(ls) == 1, ('a signing of O(Y) on two levels', Y, ls)
        assert jY is not None and ls[0] >= jY, ('level of O(Y) below j_Y', Y)
        aY[int(i)] = ls[0]

    def ZB(w):
        acc = np.zeros(256, dtype=bool)
        for v in range(max(w, 0), k + 1):
            acc |= LY[v]
        return int((acc & (sy == 0)).sum())
    wY = ZB(jY) if jY is not None else 0
    # Z
    anyZ = np.zeros(64, dtype=bool)
    for l in LZ:
        anyZ |= l
    OZ = np.nonzero(anyZ & (sz != 0))[0]
    vZ = None
    if len(OZ):
        ls = set(v for i in OZ for v in range(k + 1) if LZ[v][i])
        assert len(ls) == 1 and len(OZ) <= 2, ('O(Z)', Z, ls)
        vZ = ls.pop()
        assert jZ is not None and vZ >= jZ

    def qb(w):
        return 8 if (vZ is not None and w >= jZ) else 20
    bA = sum(alpha[a] * (qb(a) + (2 if (vZ is not None and a == vZ) else 0)) for a in aY.values())
    bB = 2 * alpha[vZ] * ZB(vZ) if vZ is not None else 0
    bC1 = sum(ZB(m) * qb(m) for m in mu.values())
    t2 = nprime * 8 * ZB(vZ) if (vZ is not None and vZ < JX) else 0
    t3 = nprime * 20 * wY if (jY is not None and jY < JX) else 0
    res.update({'bA': bA, 'bB': bB, 'bC1': bC1, 't2': t2, 't3': t3, 'nprime': nprime, 'jX': jX, 'jY': jY, 'jZ': jZ,
                'vZ': vZ, 'aY': sorted(set(aY.values())), 'nOY': len(OY), 'wY': wY,
                'sX': three_split(X, n), 'sY': three_split(Y, n), 'sZ': three_split(Z, n)})
    if check:
        assert TA <= bA, ('F86, T_A', X, Y, Z, res)
        assert TB <= bB, ('F86, T_B', X, Y, Z, res)
        assert TC <= bC1 + t2 + t3, ('F86, T_C', X, Y, Z, res)
        # my remark (the two brackets counted once when j_Y <= v_Z < j_X); added after the first runs
        res['once'] = bool(vZ is not None and jY is not None and jY <= vZ < JX)
        if res['once']:
            assert TC <= bC1 + nprime * 20 * wY, ('the brackets counted once', X, Y, Z, res)
        assert tot <= 61472, ('III1086', X, Y, Z, res)
        if nprime == 0:
            assert tot <= 60176, ('III1086, n-prime 0', X, Y, Z, res)
        assert nprime <= 2
        # numbers of the classes that the evaluation uses
        for v in range(k + 1):
            if v < JX:
                assert alpha[v] <= 252 + nprime
        assert len(OY) <= 8
        if len(OY):
            mY = min(aY.values())
            assert ZB(mY) <= 24, ('L8: 24 at or above m_Y', Y)
            if three_split(Y, n) == (6, 2):
                assert len(OY) <= 4 and len(set(aY.values())) == 1 and mY > jY and wY <= 40
            else:
                assert wY <= 24, ('w_Y <= 24', Y)
        else:
            assert wY <= 40
        if three_split(X, n) == (6, 2, 2):
            assert alpha[jX] <= 110
            cl = {}
            for b in X:
                cl.setdefault(b % 3 ** jX, []).append(b)
            X6 = [c for c in cl.values() if len(c) == 6][0]
            j6 = split_level(X6, n)
            B6, L6 = class_data(X6, n)
            s6 = sums(6)
            any6 = np.zeros(64, dtype=bool)
            for l in L6:
                any6 |= l
            O6 = np.nonzero(any6 & (s6 != 0))[0]
            v6 = None
            if len(O6):
                v6 = [v for v in range(k + 1) if L6[v][O6[0]]][0]
            for v in range(jX + 1, k + 1):
                if j6 is None or v < j6:
                    assert alpha[v] <= 80
                elif v6 is None:
                    assert alpha[v] <= 48
                elif v == v6:
                    assert alpha[v] <= 40
                else:
                    assert alpha[v] <= 32, ('L622 (4): 32', X, v, alpha)
            res['j6'], res['v6'] = j6, v6
    return res


def show(tag, X, Y, Z, n):
    r = count_T(X, Y, Z, n)
    print('%s: Z_%d X %s %s Y %s %s Z %s %s' % (tag, n, X, r['sX'], Y, r['sY'], Z, r['sZ']))
    print('   |T| = %d = %d + %d + %d (A, B, C); frame %d + %d + %d + %d + %d = %d; n\' = %d; levels jX %s j6 %s v6 %s jY %s aY %s vZ %s wY %d' % (
        r['T'], r['A'], r['B'], r['C'], r['bA'], r['bB'], r['bC1'], r['t2'], r['t3'],
        r['bA'] + r['bB'] + r['bC1'] + r['t2'] + r['t3'], r['nprime'], r['jX'], r.get('j6'), r.get('v6'), r['jY'], r['aY'], r['vZ'], r['wY']))
    return r


def fam(jX, v6, aY, vZ, K, M, xres, yres, zres):
    """X = (6,2,2) at level jX with its class of six (2,2,2) at level v6; Y = (4,2,2) at level aY; Z = (2,2,2) at level vZ;
    residues modulo M: xres (five, one for each pair of X), yres (eight), zres (six)"""
    q = 3 ** K
    a, b = 3 ** (jX - 1), 3 ** (v6 - 1)
    x3 = [0, b, 2 * b, a, 2 * a]
    X = []
    for i in range(5):
        X += [crt([(x3[i], q), (xres[i], M)])] * 2
    c = 3 ** (aY - 1)
    y3 = [0, 0, 0, 0, c, c, 2 * c, 2 * c]
    Y = [crt([(y3[i], q), (yres[i], M)]) for i in range(8)]
    z = 3 ** (vZ - 1)
    z3 = [0, 0, z, z, 2 * z, 2 * z]
    Z = [crt([(z3[i], q), (zres[i], M)]) for i in range(6)]
    return X, Y, Z


def randclass(m, K, M, rng, pool):
    q = 3 ** K
    out = []
    pairs = rng.random() < 0.6
    natoms = m // 2 if pairs else m
    p0 = rng.choice([0.3, 0.5, 0.7])
    depth = rng.randint(1, K)
    for _ in range(natoms):
        r = 0
        for t in range(depth):
            if rng.random() > p0:
                r += rng.randint(0, 2) * 3 ** (K - depth + t) if rng.random() < 0.5 else rng.randint(0, 2) * 3 ** t
        el = crt([(r % q, q), (rng.choice(pool), M)])
        out += [el] * (2 if pairs else 1)
    return out


def main():
    mode = sys.argv[1]
    t0 = time.time()
    if mode == 'built':
        r = show('the triple of the statement', [0, 0, 9, 9, 18, 18, 1, 1, 2, 2], [0, 0, 0, 0, 3, 3, 6, 6], [0, 0, 27, 27, 54, 54], 81)
        assert r['T'] == 60176
        print('ASSERTED: 60176')
    elif mode == 'family':
        K, M = 5, 5
        n = 3 ** K * M
        over = []
        allv = {}
        cnt = 0
        for jX in range(1, 6):
            for v6 in range(jX + 1, 6):
                for aY in range(1, 6):
                    for vZ in range(1, 6):
                        X, Y, Z = fam(jX, v6, aY, vZ, K, M, [0, 1, 2, 3, 4], [0] * 8, [0] * 6)
                        r = count_T(X, Y, Z, n)
                        cnt += 1
                        allv[(jX, v6, aY, vZ)] = (r['T'], r['A'], r['B'], r['C'], r['bA'] + r['bB'] + r['bC1'] + r['t2'] + r['t3'])
                        if r['T'] > 60176:
                            over.append((jX, v6, aY, vZ))
        print('family on Z_%d: %d orders (j_X < v_6; all a_Y, v_Z in 1..5); largest |T| = %d' % (n, cnt, max(v[0] for v in allv.values())))
        print('orders (j_X, v_6, a_Y, v_Z) with |T| > 60176: %d' % len(over))
        for o in over:
            print('  ', o, 'T, A, B, C, frame:', allv[o])
        top = sorted(set(v[0] for v in allv.values()), reverse=True)[:6]
        print('the six largest values of |T| in the family:', top)
    elif mode == 'seven':
        # the best order of the family, with a second prime 7: X = 0 modulo 7, Z = 0 modulo 35,
        # Y in one class of 5 and with slices 1 - w at 7 in each class
        K = 5
        n = 3 ** K * 35
        for (jX, v6, aY, vZ) in [(2, 4, 1, 5), (3, 4, 1, 5), (3, 4, 2, 5), (2, 3, 1, 4)]:
            X, Y, Z = fam(jX, v6, aY, vZ, K, 35, [crt([(i, 5), (0, 7)]) for i in range(5)], [0] * 8, [0] * 6)
            show('order %s, all of Y = 0 modulo 35' % ((jX, v6, aY, vZ),), X, Y, Z, n)
            u = crt([(0, 5), (1, 7)])
            for name, yres in [('Y: one element of each class moved at 7', [0, u, 0, 0, 0, u, 0, u]),
                               ('Y: two elements of the four, one of each pair moved at 7', [0, u, 0, u, 0, u, 0, u]),
                               ('Y: the pairs moved at 7', [0, 0, 0, 0, 0, u, 0, u])]:
                X, Y, Z = fam(jX, v6, aY, vZ, K, 35, [crt([(i, 5), (0, 7)]) for i in range(5)], yres, [0] * 6)
                show('order %s, %s' % ((jX, v6, aY, vZ), name), X, Y, Z, n)
    elif mode == 'random':
        n, seed, nrep = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
        K = v3(n)
        M = n // 3 ** K
        rng = random.Random(seed)
        st = {'triples': 0, 'max': 0, 'maxnp': 0, 'np>0': 0, 'maxA': 0, 'maxB': 0, 'maxC': 0, 'eqA': 0, 'eqB': 0, 'eqC': 0}
        bestrec = None
        while st['triples'] < nrep and time.time() - t0 < 600:
            pool = [rng.randrange(M) for _ in range(rng.choice([1, 1, 2, 3]))]
            if M % 5 == 0 and rng.random() < 0.4:
                # X five pairs in the five classes of 5
                Xc = randclass(10, K, 1, rng, [0])
                at = sorted(set(Xc))
                if len(at) == 5 and all(Xc.count(a) == 2 for a in at):
                    X = []
                    for i, a in enumerate(at):
                        X += [crt([(a, 3 ** K), (crt([(i, 5), (pool[0] % (M // 5), M // 5)]), M)])] * 2
                else:
                    X = randclass(10, K, M, rng, pool)
            else:
                X = randclass(10, K, M, rng, pool)
            Y = randclass(8, K, M, rng, pool)
            Z = randclass(6, K, M, rng, pool)
            r = count_T(X, Y, Z, n)
            st['triples'] += 1
            if r['T'] > st['max']:
                st['max'] = r['T']
                bestrec = (X, Y, Z, r['T'])
            st['maxA'] = max(st['maxA'], r['A'])
            st['maxB'] = max(st['maxB'], r['B'])
            st['maxC'] = max(st['maxC'], r['C'])
            st['eqA'] += r['A'] == r['bA'] and r['A'] > 0
            st['eqB'] += r['B'] == r['bB'] and r['B'] > 0
            st['eqC'] += r['C'] == r['bC1'] + r['t2'] + r['t3'] and r['C'] > 0
            if r['nprime']:
                st['np>0'] += 1
                st['maxnp'] = max(st['maxnp'], r['T'])
        print('Z_%d seed %d: %s' % (n, seed, st))
        print('   the largest:', bestrec)
    print('every assertion held; %d s' % (time.time() - t0))


if __name__ == '__main__':
    main()
