# Referee: Lemma S1086 (a), (b), (c) and the sums of Theorem R1086 against exact counts on multisets of the row.
# Every clause is ASSERTED for every multiset (see check()).
import sys, time, random
import numpy as np
import refcore as rc
import placeref as pr

def crt(res, mods):
    n = 1
    for m in mods: n *= m
    x = 0
    for r, m in zip(res, mods):
        q = n // m
        x += r * q * pow(q, -1, m)
    return x % n

PL = {}
def placements():
    if PL: return PL
    for L in pr.LISTS:
        for kZ in pr.vecs(6, L):
            rest = tuple(a - b for a, b in zip(L, kZ))
            for kY in pr.vecs(8, rest):
                kX = tuple(a - b for a, b in zip(rest, kY))
                a = pr.kind(tuple(x + z for x, z in zip(kX, kZ))); b = pr.kind(tuple(y + z for y, z in zip(kY, kZ)))
                PL.setdefault((a, b), []).append((L, kX, kY, kZ))
    return PL

NB = dict(zip(pr.LISTS, pr.N24B))
STAT = {}
def bump(k, v=1): STAT[k] = STAT.get(k, 0) + v
def mx(k, v): STAT[k] = max(STAT.get(k, -10 ** 9), v)
def mn(k, v): STAT[k] = min(STAT.get(k, 10 ** 9), v)

def check(X, Y, Z, n, tag):
    r = rc.analyse(X, Y, Z, n)
    assert r['low_in_N'] and r['E_in_II'] and r['cover_equal'] and r['E'] == 393840, (tag, X, Y, Z, n)
    assert r['C86_XZ'] and r['C86_YZ'], ('C86', tag, X, Y, Z, n)
    assert r['a_ok'], ('(a)', tag, X, Y, Z, n, r)
    # the referee's own sharper clause, for EVERY B: wX <= 7280, wY <= 6390
    assert r['wX'] <= 7280 and r['wY'] <= 6390, ('referee clause', tag, X, Y, Z, n, r['wX'], r['wY'])
    assert r['IIIo'] <= 61472
    bump('multisets'); mx('max S\'', r['Sp']); mx('max SX', r['SX']); mx('max SY', r['SY']); mx('max SZ+D', r['SZ'] + r['D'])
    mx('max wX', r['wX']); mx('max wY', r['wY']); mx('max pairs', r['pairs']); mx('max union', r['union'])
    if r['D']: bump('D nonempty')
    if r['SZ']: bump('S_Z nonempty')
    if r['SY']: bump('S_Y nonempty')
    if r['SX']: bump('S_X nonempty')
    if r['heavy']:
        kX, kY, kZ = r['k']
        SXb, SYb, SZb, a, b = pr.bounds(kX, kY, kZ)
        bump('heavy'); bump('kinds %s/%s' % (a, b))
        vXZ = tuple(x + z for x, z in zip(kX, kZ)); vYZ = tuple(y + z for y, z in zip(kY, kZ))
        q = r['n5']['XZ']
        if a == 'full':
            assert q['same'] and q['n5'] == pr.n5(vXZ) and q['n5'] in (128, 120, 112) and q['outside'] <= 8 and q['n5_in_N'], ('(b) XZ full', tag, X, Y, Z, n, q)
            mx('max outside N_5, XZ full', q['outside'])
        elif a == 'small':
            assert r['nXZ'] <= 96, ('(b) 96', tag, X, Y, Z, n, r['nXZ']); mx('max nXZ small', r['nXZ'])
        else:
            assert r['nXZ'] <= 136; mx('max nXZ inclass', r['nXZ'])
        q = r['n5']['YZ']
        if b == 'full':
            assert q['same'] and q['n5'] == pr.n5(vYZ) and q['n5'] in (32, 30) and q['outside_nonconst'] == 0 and q['n5_in_N'], ('(b) YZ full', tag, X, Y, Z, n, q)
            mx('max outside N_5, YZ full', q['outside'])
        elif b == 'small':
            assert r['nYZ'] <= 22, ('(b) 22', tag, X, Y, Z, n, r['nYZ']); mx('max nYZ small', r['nYZ'])
        else:
            assert r['nYZ'] <= 34; mx('max nYZ inclass', r['nYZ'])
        # (c): as the proof has it (the weighted sums), and the sets themselves
        assert r['wX'] <= SXb and r['wY'] <= SYb and r['pairs'] <= SZb, ('(c) sums', tag, X, Y, Z, n, r['wX'], SXb, r['wY'], SYb, r['pairs'], SZb)
        assert r['SX'] <= SXb and r['SY'] <= SYb and r['SZ'] + r['D'] <= SZb, ('(c)', tag, X, Y, Z, n)
        mn('min spare SX', SXb - r['SX']); mn('min spare SY', SYb - r['SY']); mn('min spare SZ', SZb - r['SZ'] - r['D'])
        mn('min spare of the sums wX', SXb - r['wX']); mn('min spare of the sums wY', SYb - r['wY']); mn('min spare of pairs', SZb - r['pairs'])
        bound = 393840 + 61472 + SXb + SYb + SZb + NB[r['list']]
        assert r['Np'] <= NB[r['list']]
        assert r['union'] <= bound <= 500952
        mn('min spare of the row sum', bound - r['union'])
    else:
        bump('not heavy'); assert r['Np'] <= 17440 and r['Sp'] <= 20400 and r['union'] <= 493152
        mx('max nXZ, B not heavy', r['nXZ']); mx('max nYZ, B not heavy', r['nYZ'])
    return r

def three(rnd, a3, j0):
    # digits modulo 3^a3 for X, Y, Z
    q = 3 ** a3
    if j0 == 1:
        base = [0, 1, 2]; rnd.shuffle(base)
        def dig(c): return (base[c] + 3 * rnd.randrange(q // 3)) % q if a3 > 1 and rnd.random() < 0.5 else base[c]
    else:
        c0 = rnd.randrange(3); base = [c0, c0 + 3, c0 + 6]; rnd.shuffle(base)
        def dig(c): return (base[c] + 9 * rnd.randrange(max(1, q // 9))) % q
    return [dig(0) for _ in range(10)], [dig(1) for _ in range(8)], [dig(2) for _ in range(6)]

def classdigits(rnd, kX, kY, kZ):
    perm = list(range(5)); rnd.shuffle(perm)
    out = []
    for k in (kX, kY, kZ):
        d = []
        for c in range(5): d += [perm[c]] * k[c]
        rnd.shuffle(d); out.append(d)
    return out

def other(rnd, q, style, sizes=(10, 8, 6)):
    # residues modulo q (7, 11, 13, 49) for the 24 elements, as three lists
    tot = sum(sizes)
    if style == 'const':
        d = [0] * tot
    elif style == 'pool':
        pool = [rnd.randrange(q) for _ in range(rnd.choice((2, 2, 3)))]
        d = [rnd.choice(pool) for _ in range(tot)]
    elif style == 'pairs':
        d = []
        for s in sizes:
            x = [rnd.randrange(q) for _ in range(s // 2)]
            d += [v for v in x for _ in (0, 1)]
    elif style == 'rand':
        d = [rnd.randrange(q) for _ in range(tot)]
    return d[:10], d[10:18], d[18:]

def groupat(rnd, q, sizes, m):
    # m elements as one full group at q with the sizes given (classes at random)
    cls = list(range(q)); rnd.shuffle(cls)
    d = []
    for c, s in zip(cls, sizes): d += [c] * s
    assert len(d) == m
    rnd.shuffle(d); return d

def gen(rnd, mode):
    P = placements()
    a3 = rnd.choice((1, 1, 2)); j0 = 1 if a3 == 1 else rnd.choice((1, 2))
    D3 = three(rnd, a3, j0)
    mods = [3 ** a3]; digs = [D3]
    if mode in ('heavy', 'heavy25', 'seven', 'eleven', 'small78', 'small22', 'small22b'):
        kp = rnd.choice(sorted(P.keys()))
        L, kX, kY, kZ = rnd.choice(P[kp])
    if mode == 'heavy':
        mods.append(5); digs.append(classdigits(rnd, kX, kY, kZ))
        q = rnd.choice((7, 11)); mods.append(q); digs.append(other(rnd, q, rnd.choice(('const', 'pool', 'pairs', 'pairs'))))
    elif mode == 'heavy25':
        # second digits of 5: inside each class of 5 the elements get second digits from a structure
        c5 = classdigits(rnd, kX, kY, kZ)
        style = rnd.choice(('pairs', 'pool', 'spread'))
        cnt = {}
        out = []
        for part in c5:
            o = []
            for c in part:
                t = cnt.get(c, 0); cnt[c] = t + 1
                if style == 'spread': s = (t // 2) % 5        # pairs through the five subclasses: class of 14 -> (4,4,2,2,2)
                elif style == 'pairs': s = (t // 2) % rnd.choice((2, 5))
                else: s = rnd.choice((0, 1))
                o.append(c + 5 * s)
            out.append(o)
        mods.append(25); digs.append(out)
        if rnd.random() < 0.6:
            mods.append(7); digs.append(other(rnd, 7, rnd.choice(('const', 'pool', 'pairs'))))
    elif mode in ('seven', 'eleven'):
        mods.append(5); digs.append(classdigits(rnd, kX, kY, kZ))
        # one union laid as a full group of even sizes at 7 (or 7 and 11), the third class by a pool
        which = rnd.choice(('XZ', 'YZ'))
        def lay(q):
            if which == 'XZ':
                sz = rnd.choice(((4, 2, 2, 2, 2, 2, 2), (4, 4, 2, 2, 2, 1, 1), (10, 1, 1, 1, 1, 1, 1), (7, 4, 1, 1, 1, 1, 1))) if q == 7 else rnd.choice(((6,) + (1,) * 10, (4, 2, 2) + (1,) * 8))
                sz = sz if sum(sz) == 16 else (6,) + (1,) * 10
                d = groupat(rnd, q, sz, 16); dx, dz = d[:10], d[10:]; dy = [rnd.choice(d) for _ in range(8)]
            else:
                sz = rnd.choice(((2,) * 7, (8, 1, 1, 1, 1, 1, 1), (5, 4, 1, 1, 1, 1, 1), (6, 3, 1, 1, 1, 1, 1))) if q == 7 else (4,) + (1,) * 10
                d = groupat(rnd, q, sz, 14); dy, dz = d[:8], d[8:]; dx = [rnd.choice(d) for _ in range(10)]
            return dx, dy, dz
        mods.append(7); digs.append(lay(7))
        if mode == 'eleven':
            mods.append(11); digs.append(lay(11) if rnd.random() < 0.5 else other(rnd, 11, 'pairs'))
    elif mode == 'small78':
        # X u Z = sixteen elements (7,1^4) with (1^5) at 25 and (4,2^6) at 7 (|N'| = 78), cut at random; Y makes B heavy (12,6,2,2,2)
        d25 = [0] * 7 + [5, 10, 15, 20] + [1, 6, 11, 16, 21]
        d7 = [0, 0, 0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6]
        idx = list(range(16)); rnd.shuffle(idx)
        xi, zi = idx[:10], idx[10:]
        y25 = [0, 1, 2, 2, 3, 3, 4, 4]; y25 = [c + 5 * rnd.randrange(5) for c in y25]
        mods.append(25); digs.append(([d25[t] for t in xi], y25, [d25[t] for t in zi]))
        y7 = [rnd.randrange(7) for _ in range(8)] if rnd.random() < 0.5 else [rnd.choice((0, 1))] * 8
        mods.append(7); digs.append(([d7[t] for t in xi], y7, [d7[t] for t in zi]))
    elif mode in ('small22', 'small22b'):
        if mode == 'small22':
            A = [1, 75, 78, 105, 135, 150, 170, 230, 232, 275, 305, 309, 310, 345]   # T14's Remark N14', Z_385: (10,1,1,1,1) at 5
            idx = list(range(14)); rnd.shuffle(idx); yi, zi = idx[:8], idx[8:]
            # X: one more element in each of the classes 1..4 of 5 and six more, in pairs
            x5 = [1, 2, 3, 4] + rnd.choice(([0] * 6, [1, 1, 2, 2, 0, 0], [1, 1, 2, 2, 3, 3], [0, 0, 0, 0, 4, 4]))
            mods += [5, 7, 11]
            digs.append((x5, [A[t] % 5 for t in yi], [A[t] % 5 for t in zi]))
            digs.append(([rnd.randrange(7) for _ in range(10)], [A[t] % 7 for t in yi], [A[t] % 7 for t in zi]))
            digs.append(([rnd.randrange(11) for _ in range(10)], [A[t] % 11 for t in yi], [A[t] % 11 for t in zi]))
        else:
            d25 = [0, 0, 0, 0, 0, 5, 10, 15, 20, 1, 6, 11, 16, 21]; d7 = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6]
            idx = list(range(14)); rnd.shuffle(idx); yi, zi = idx[:8], idx[8:]
            x25 = [0, 1, 2, 2, 3, 3, 4, 4, 2, 2]; x25 = [c + 5 * rnd.randrange(5) for c in x25]
            mods += [25, 7]
            digs.append((x25, [d25[t] for t in yi], [d25[t] for t in zi]))
            digs.append(([rnd.randrange(7) for _ in range(10)], [d7[t] for t in yi], [d7[t] for t in zi]))
    elif mode == 'any':
        for q in rnd.choice(((5, 7), (5, 11), (25,), (7, 11), (5, 7, 11))):
            mods.append(q); digs.append(other(rnd, q, rnd.choice(('pool', 'pairs', 'pairs'))))
    n = 1
    for q in mods: n *= q
    X = [crt([d[0][t] for d in digs], mods) for t in range(10)]
    Y = [crt([d[1][t] for d in digs], mods) for t in range(8)]
    Z = [crt([d[2][t] for d in digs], mods) for t in range(6)]
    return X, Y, Z, n

if __name__ == '__main__':
    mode = sys.argv[1]; seed = int(sys.argv[2]); tl = float(sys.argv[3])
    rnd = random.Random(seed); t0 = time.time(); big = None; mods_seen = {}
    while time.time() - t0 < tl:
        X, Y, Z, n = gen(rnd, mode)
        r = check(X, Y, Z, n, mode)
        mods_seen[n] = mods_seen.get(n, 0) + 1
        bump('j0 = %d' % r['j0'])
        if big is None or r['Sp'] > big[0]:
            big = (r['Sp'], (r['SX'], r['SY'], r['SZ'], r['D']), r.get('list'), r.get('k'), n, X, Y, Z)
    print('mode', mode, 'seed', seed, 'moduli', dict(sorted(mods_seen.items())))
    print('  ', dict(sorted(STAT.items())))
    print("   the largest S' met:", big)
    print('   every assertion held; %.0f s' % (time.time() - t0))
