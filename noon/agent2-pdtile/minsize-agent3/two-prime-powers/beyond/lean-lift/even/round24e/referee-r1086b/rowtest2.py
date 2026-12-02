# Referee: unions that lie in ONE class of a heavy B and are full groups at the SECOND level of 5
# ((14,4,2,2,2) with Y u Z the class of fourteen; (16,2,2,2,2) with X u Z the class of sixteen), every split of the
# union into its two classes at random; with (2^7) / (4,2^6) at 7 half of the time.  All clauses of rowtest.check,
# among them the referee's own: wX <= 7280 and wY <= 6390 for every B.
import sys, time, random
import rowtest as rt
import placeref as pr

def gen(rnd):
    a3 = rnd.choice((1, 1, 2)); j0 = 1 if a3 == 1 else rnd.choice((1, 2))
    D3 = rt.three(rnd, a3, j0)
    mods = [3 ** a3, 25]
    if rnd.random() < 0.5:
        # Y u Z the class 0 of fourteen, X in the four others (4,2,2,2)
        L2 = rnd.choice(((4, 4, 2, 2, 2), (6, 2, 2, 2, 2))); L2 = list(L2); rnd.shuffle(L2)
        sub = [t for t, s in enumerate(L2) for _ in range(s)]
        if rnd.random() < 0.5: rnd.shuffle(sub)
        else:
            # put Z into the largest subclass as far as it goes (the split with the largest weight)
            big = max(range(5), key=lambda t: L2[t])
            sub.sort(key=lambda t: t != big)
            sub = sub[6:] + sub[:6] if L2[big] >= 6 else sub
        y = [0 + 5 * s for s in sub[:8]]; z = [0 + 5 * s for s in sub[8:]]
        xc = [1, 1, 1, 1, 2, 2, 3, 3, 4, 4]
        x = [c + 5 * rnd.choice((0, 0, 1)) for c in xc] if rnd.random() < 0.5 else list(xc)
        d25 = (x, y, z); which = 'YZ'
    else:
        # X u Z the class 0 of sixteen, Y in the four others (2,2,2,2)
        L2 = list(rnd.choice(((4, 4, 4, 2, 2), (6, 4, 2, 2, 2), (8, 2, 2, 2, 2)))); rnd.shuffle(L2)
        sub = [t for t, s in enumerate(L2) for _ in range(s)]
        if rnd.random() < 0.5: rnd.shuffle(sub)
        else:
            big = max(range(5), key=lambda t: L2[t])
            sub.sort(key=lambda t: t != big)
            sub = sub[6:] + sub[:6]
        x = [5 * s for s in sub[:10]]; z = [5 * s for s in sub[10:]]
        yc = [1, 1, 2, 2, 3, 3, 4, 4]
        y = [c + 5 * rnd.choice((0, 0, 1)) for c in yc] if rnd.random() < 0.5 else list(yc)
        d25 = (x, y, z); which = 'XZ'
    digs = [D3, d25]
    if rnd.random() < 0.5:
        mods.append(7)
        if which == 'YZ':
            d = rt.groupat(rnd, 7, (2,) * 7, 14); digs.append(([rnd.choice(d) for _ in range(10)], d[:8], d[8:]))
        else:
            d = rt.groupat(rnd, 7, (4, 2, 2, 2, 2, 2, 2), 16); digs.append((d[:10], [rnd.choice(d) for _ in range(8)], d[10:]))
    n = 1
    for q in mods: n *= q
    X = [rt.crt([d[0][t] for d in digs], mods) for t in range(10)]
    Y = [rt.crt([d[1][t] for d in digs], mods) for t in range(8)]
    Z = [rt.crt([d[2][t] for d in digs], mods) for t in range(6)]
    return X, Y, Z, n

if __name__ == '__main__':
    seed = int(sys.argv[1]); tl = float(sys.argv[2])
    rnd = random.Random(seed); t0 = time.time(); mods_seen = {}; top = {}
    while time.time() - t0 < tl:
        X, Y, Z, n = gen(rnd)
        r = rt.check(X, Y, Z, n, 'inclass')
        assert r['heavy'] and r['list'] in ((14, 4, 2, 2, 2), (16, 2, 2, 2, 2)), r.get('list')
        mods_seen[n] = mods_seen.get(n, 0) + 1
        rt.bump('j0 = %d' % r['j0'])
        for key in ('wX', 'wY', 'SX', 'SY', 'nXZ', 'nYZ', 'Sp'):
            if r[key] > top.get(key, (-1,))[0]: top[key] = (r[key], r['list'], r['k'], n, X, Y, Z)
    print('mode inclass seed', seed, 'moduli', dict(sorted(mods_seen.items())))
    print('  ', dict(sorted(rt.STAT.items())))
    for key in ('wX', 'wY', 'SX', 'SY', 'nXZ', 'nYZ'):
        print('   largest', key, ':', top[key][0], 'under', top[key][1], top[key][2], 'Z_%d' % top[key][3], top[key][4:])
    print('   every assertion held; %.0f s' % (time.time() - t0))
