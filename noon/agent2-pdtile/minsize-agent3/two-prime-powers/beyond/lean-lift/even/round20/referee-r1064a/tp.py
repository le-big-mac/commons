# referee's test of Lemma A / A+ on pairs of classes (ten, six), with Facts K, II10, O10+, U10 asserted on the classes.
import sys, time, random, math
import numpy as np
import rf
O10 = {(10,):0,(9,1):0,(7,2,1):0,(8,2):16,(8,1,1):26,(7,3):36,(6,4):12,(6,3,1):24,(6,2,2):38,(5,5):32,(5,4,1):20,(5,3,2):28,(4,4,2):32,(4,3,3):36}
C2B = {(6,2,2):824,(4,4,2):784,(5,5):768,(4,3,3):768,(7,3):720,(8,2):632,(5,3,2):624,(8,1,1):520,(6,4):504,(6,3,1):480,(5,4,1):400,(9,1):0,(7,2,1):0}
ZGE = {(6,):0,(5,1):0,(3,2,1):0,(4,2):12,(3,3):2,(4,1,1):0,(2,2,2):8}
II3 = {(8,1,1):26,(7,2,1):0,(6,3,1):24,(5,4,1):20,(6,2,2):110,(4,4,2):104,(5,3,2):10,(4,3,3):24}
INF = 99
def facts(C, n, ds):
    k = len(C); bt = rf.badtable(C, n, ds); s = rf.sums(k)
    j, parts, sp = rf.split3(C, n); jj = INF if j is None else j
    z = np.zeros(1 << k, dtype=bool)
    anyb = z.copy(); N = z.copy(); ge = z.copy(); II = z.copy()
    for d in ds:
        anyb |= bt[d]; v = rf.v3(d)
        if v == 0: N |= bt[d]
        if v >= jj: ge |= bt[d]
        if v == jj: II |= bt[d]
    O = anyb & (s != 0)
    vO = set()
    for d in ds:
        if (bt[d] & O).any(): vO.add(rf.v3(d))
    return dict(C=C, k=k, bt=bt, s=s, j=jj, parts=parts, sp=sp, O=O, nO=int(O.sum()), vO=vO, Ostar=int((O & ge).sum()), Zge=int((ge & (s == 0)).sum()),
                II=int(II.sum()), N=int(N.sum()), Np=int((N & (s != 0)).sum()), Npset=N & (s != 0), bad=int(anyb.sum()), ge=ge)
def check_six(f, n, ds, stats):
    sp = f['sp']; C = f['C']
    assert f['nO'] <= 2 and f['Zge'] <= ZGE[sp], ('K6', C, n)
    vK = None
    if f['nO'] > 0:
        assert sp in ((2,2,2),(4,1,1),(3,3)), ('K(i) split', C, n)
        assert len(f['vO']) == 1, ('K(i) one level', C, n, f['vO'])
        vK = min(f['vO'])
        if sp != (3,3): assert vK == f['j'], ('K(i) v=j', C, n)
        else:
            j1 = rf.split3([C[i] for i in f['parts'][0]], n)[0]; j2 = rf.split3([C[i] for i in f['parts'][1]], n)[0]
            assert j1 == j2 == vK and vK > f['j'], ('K(i) (3,3)', C, n, j1, j2, vK)
        stats['K_O_' + str(sp)] = stats.get('K_O_' + str(sp), 0) + 1
    if sp == (2,2,2): assert f['nO'] > 0 or rf.v3(n) < f['j'], ('K(ii)', C, n)
    # (iii)
    for d in ds:
        v = rf.v3(d)
        if v < f['j']: continue
        e = d // 3 ** v
        w = f['bt'][d] & (f['s'] == 0) & ~f['bt'][e]
        if w.any():
            assert f['nO'] > 0 and ((sp == (2,2,2) and v == f['j']) or (sp == (3,3) and v == vK)), ('K(iii)', C, n, d)
            stats['K_iii_' + str(sp)] = stats.get('K_iii_' + str(sp), 0) + 1
    stats['Zge_' + str(sp)] = max(stats.get('Zge_' + str(sp), 0), f['Zge'])
    return vK
def check_ten(f, n, ds, stats):
    sp = f['sp']; C = f['C']
    assert f['Ostar'] <= O10[sp], ('O10+', C, n, f['Ostar'], sp)
    assert f['Np'] <= 2 and f['N'] <= 254 and f['nO'] <= 40 and f['bad'] <= 292, ('ten', C, n)
    if f['j'] < INF:
        assert f['II'] <= 252 + f['Np'], ('II10', C, n, f['II'], f['Np'])
        if len(sp) == 3: assert f['II'] <= II3[sp], ('II10 three classes', C, n, f['II'], sp)
        k = 'II_' + str(sp); stats[k] = max(stats.get(k, 0), f['II'])
    k = 'Ostar_' + str(sp); stats[k] = max(stats.get(k, 0), f['Ostar'])
    stats['Np_max'] = max(stats.get('Np_max', 0), f['Np'])
    # (U10)
    if f['Np']:
        for i in np.nonzero(f['Npset'])[0]:
            D = [d for d in ds if d % 3 and f['bt'][d][i]]
            g = 0
            for d in D: g = math.gcd(g, d)
            assert g in D, ('U10', C, n, int(i), D)
            if len(D) > 1: stats['U10_multi'] = stats.get('U10_multi', 0) + 1
        stats['U10_sets'] = stats.get('U10_sets', 0) + 1
def pairs(fx, fy, n, ds, m):
    BX, BY = fx['bt'], fy['bt']; sX, sY = fx['s'], fy['s']
    Pst = np.zeros((1 << fx["k"], 1 << fy["k"]), dtype=bool); Ppl = Pst.copy(); Pmx = Pst.copy(); T0 = Pst.copy(); ALL = Pst.copy(); ALL3 = Pst.copy()
    em = rf.divisors(m); J = {}
    def joint(e2):
        if e2 not in J:
            a = rf.values(fx['C'], e2); b = rf.values(fy['C'], e2)
            J[e2] = ~np.any(a[:, None, :] + b[None, :, :], axis=2)
        return J[e2]
    for d in ds:
        v = rf.v3(d)
        if not BX[d].any() or not BY[d].any(): continue
        both = np.outer(BX[d], BY[d]); e = d // 3 ** v
        ALL |= both
        if v < 2: continue
        ALL3 |= both
        Pst |= both & ~np.outer(BX[e], BY[e])
        blk = np.zeros_like(both); jb = np.zeros_like(both)
        for e2 in rf.divisors(e):
            blk |= np.outer(BX[e2], BY[e2]); jb |= joint(e2)
        Ppl |= both & ~blk; Pmx |= both & ~jb; T0 |= both
    nb0 = ~np.outer(sX == 0, sY == 0); snz = (sX[:, None] + sY[None, :]) != 0
    Pst &= nb0; Ppl &= nb0; Pmx &= snz; T0 &= snz
    pairs.extra = (int((ALL & nb0).sum()), int((ALL3 & nb0).sum()))     # the set of T18's Lemma P106 / the report's E2: one common d (any; with 9 | d), not both of sum 0
    if T0.any():
        ja = np.zeros_like(T0)
        for e2 in em: ja |= joint(e2)
        T0 &= ~ja
    return Pst, Ppl, Pmx, T0
def case(fx, fy, vY):
    if fy['nO'] == 0: return 'C1', 20 * O10[fx['sp']], 20 * O10[fx['sp']]
    if vY <= fx['j']:
        a = 2 * (252 + fx['Np']) + fy['Zge'] * (fx['Ostar'] + fx['Np'])
        ap = 2 * (252 + fx['Np']) + fy['Zge'] * fx['Ostar'] + 2 * fx['Np']
        cap = {(2,2,2):828,(4,1,1):508,(3,3):588}[fy['sp']]
        assert a <= cap
        return 'C2a Y=' + str(fy['sp']), a, min(a, ap)
    return 'C2b X=' + str(fx['sp']), C2B[fx['sp']], C2B[fx['sp']]
def check_pair(X, Y, n, m, ds, stats, tag=''):
    fx = facts(X, n, ds); fy = facts(Y, n, ds)
    check_ten(fx, n, ds, stats); vY = check_six(fy, n, ds, stats)
    for part in fx['parts']:
        if len(part) == 6: check_six(facts([X[i] for i in part], n, ds), n, ds, stats)
    Pst, Ppl, Pmx, T0 = pairs(fx, fy, n, ds, m)
    c, numA, numAp = case(fx, fy, vY)
    t2, tp, t1, t0 = int(Pst.sum()), int(Ppl.sum()), int(Pmx.sum()), int(T0.sum())
    assert t0 <= t1 <= tp <= t2, ('order', X, Y, n, t0, t1, tp, t2)
    assert t2 <= numA <= 828, ('LEMMA A', c, X, Y, n, t2, numA)
    assert tp <= numAp <= 824, ('LEMMA A+', c, X, Y, n, tp, numAp)
    tall, tall3 = pairs.extra
    assert tall <= 928, ('E2 of the report on the table text: 928', X, Y, n, tall)
    stats['P106/E2 set: one common d, not both of sum 0: largest'] = max(stats.get('P106/E2 set: one common d, not both of sum 0: largest', 0), tall)
    stats['P106/E2 set with 9 | d: largest'] = max(stats.get('P106/E2 set with 9 | d: largest', 0), tall3)
    if rf.v3(n) <= 3:
        assert t2 <= 784, ('referee E1: 27 || n gives at most 784', c, X, Y, n, t2)
        stats['E1: largest P* with 81 not dividing n'] = max(stats.get('E1: largest P* with 81 not dividing n', 0), t2)
    st = stats.setdefault(c, dict(n=0, nz=0, t2=(-1,), tp=(-1,), t1=(-1,), t0=(-1,), bound=0))
    st['n'] += 1; st['nz'] += (t2 > 0)
    for key, val in (('t2', t2), ('tp', tp), ('t1', t1), ('t0', t0)):
        if val > st[key][0]: st[key] = (val, numA, numAp, n, list(X), list(Y))
    stats['pairs'] = stats.get('pairs', 0) + 1
    return t0, t1, tp, t2, c
# ---------- builders
def comp(rng, sz, nparts, even):
    while True:
        cuts = sorted(rng.sample(range(1, sz), nparts - 1)); parts = [b - a for a, b in zip([0] + cuts, cuts + [sz])]
        if not even or all(p % 2 == 0 for p in parts) or rng.random() < 0.3: return parts
def tree(rng, sz, l, K, even, first=None, firstlevel=None, pstop=0.15):
    # digits for levels l..K of sz elements
    L = K - l + 1
    if L <= 0: return [[] for _ in range(sz)]
    if first is None and (sz == 1 or rng.random() < pstop): return [[0] * L for _ in range(sz)]
    ll = firstlevel if firstlevel is not None else rng.randint(l, K)
    if first is not None: parts = list(first)
    else:
        npar = 2 if sz == 2 else rng.choice([2, 3, 3])
        parts = comp(rng, sz, npar, even and sz % 2 == 0 and sz >= 2 * npar)
    digs = rng.sample(range(3), len(parts)); out = []
    for p, dg in zip(parts, digs):
        for t in tree(rng, p, ll + 1, K, even, pstop=pstop): out.append([0] * (ll - l) + [dg] + t)
    return out
def val3(first, digs):
    x = first; q = 3
    for dg in digs: x += dg * q; q *= 3
    return x
def residues(rng, addrs, m, style):
    k = len(addrs)
    if m == 1 or style == 'zero': return [0] * k
    if style == 'pal':
        pal = rng.sample(range(m), min(m, rng.choice([2, 2, 3, 5]))); mp = {}
        return [mp.setdefault(a, rng.choice(pal)) if rng.random() < 0.8 else rng.choice(pal) for a in addrs]
    if style == 'five' and k == 10:      # two elements in each class modulo 5 (ten equal signs bad at 5)
        base = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4]
        if rng.random() < 0.5:
            order = sorted(range(10), key=lambda i: (addrs[i], rng.random()))
            r5 = [0] * 10
            for pos, i in enumerate(order): r5[i] = base[pos]
        else: r5 = rng.sample(base, 10)
        if m % 5: return [0] * k
        q = m // 5; other = rng.choice([0, 0, 1])
        return [rf.crt(r, 5, (other * rng.randrange(q)) % q if q > 1 else 0, q) if q > 1 else r for r in r5]
    return [rng.randrange(m) for _ in range(k)]
SP10 = [s for s in O10]; SP6 = [(2,2,2),(4,1,1),(3,3),(4,2),(3,2,1),(5,1),(6,)]
def build(rng, K, m, kind):
    q3 = 3 ** K
    if kind == 'random':
        ax = tree(rng, 10, 2, K, rng.random() < 0.7, pstop=0.08); ay = tree(rng, 6, 2, K, rng.random() < 0.7, pstop=0.08)
    else:
        spx = rng.choice(SP10); spy = rng.choice(SP6 if rng.random() < 0.25 else SP6[:3])
        ax = tree(rng, 10, 2, K, rng.random() < 0.6, pstop=0.1) if spx == (10,) else tree(rng, 10, 2, K, rng.random() < 0.6, first=spx, firstlevel=rng.randint(2, K), pstop=0.1)
        if spy == (6,): ay = [[0] * (K - 1)] * 6
        elif spy == (3,3):
            jy = rng.randint(2, K - 1) if K > 2 else 2; vy = rng.randint(jy + 1, K) if K > jy else K
            d2 = rng.sample(range(3), 2); ay = []
            for dg in d2:
                lv = vy if rng.random() < 0.85 else rng.randint(jy + 1, K)
                for t in range(3): ay.append([0] * (jy - 2) + [dg] + [0] * (lv - jy - 1) + [t] + [0] * (K - lv))
            ay = [a[:K - 1] for a in ay]
        else: ay = tree(rng, 6, 2, K, True, first=spy, firstlevel=rng.randint(2, K), pstop=0.5)
    X3 = [val3(0, a) for a in ax]; Y3 = [val3(1, a) for a in ay]
    sx = rng.choice(['zero', 'pal', 'pal', 'five', 'five', 'rand']); sy = rng.choice(['zero', 'pal', 'pal', 'pal', 'rand'])
    rx = residues(rng, X3, m, sx); ry = residues(rng, Y3, m, sy)
    if sx == 'five' and m % 5 == 0 and rng.random() < 0.7:      # Y: congruent modulo 5 inside, or pairs (a, a') modulo 5
        a, b = rng.sample(range(5), 2); mp = {}
        r5 = [mp.setdefault(y, rng.choice([a, b])) if rng.random() < 0.5 else rng.choice([a, b]) for y in Y3]
        if rng.random() < 0.5:
            seen = {}; r5 = []
            for y in Y3:
                seen[y] = seen.get(y, 0) + 1; r5.append(a if seen[y] % 2 else b)
        qq = m // 5
        ry = [rf.crt(r, 5, 0, qq) if qq > 1 else r for r in r5]
    X = [rf.crt(a, q3, r, m) for a, r in zip(X3, rx)]; Y = [rf.crt(a, q3, r, m) for a, r in zip(Y3, ry)]
    return X, Y
if __name__ == '__main__':
    seed, secs, kind = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
    rng = random.Random(seed); t0 = time.time(); stats = {}
    MODS = [(3, 1), (4, 1), (5, 1), (4, 1), (5, 1), (3, 5), (4, 5), (5, 5), (3, 7), (4, 7), (3, 35), (4, 35), (5, 35), (5, 7), (4, 5)]
    dcache = {}
    while time.time() - t0 < secs:
        K, m = rng.choice(MODS); n = 3 ** K * m
        ds = dcache.setdefault(n, rf.divisors(n))
        X, Y = build(rng, K, m, kind)
        check_pair(X, Y, n, m, ds, stats)
    print('pairs (X, Y) checked, all assertions held: %d in %d s; seed %d kind %s' % (stats['pairs'], time.time() - t0, seed, kind))
    for k in sorted(stats, key=str):
        v = stats[k]
        if isinstance(v, dict):
            print('%-18s met %6d, with pairs %6d | P* max %4d (bound %4d) | P+ max %4d (A+ bound %4d) | Pmax %4d | exact with Z=zzzz %4d' % (k, v['n'], v['nz'], v['t2'][0], v['t2'][1], v['tp'][0], v['tp'][2], v['t1'][0], v['t0'][0]))
            print('      P* max at Z_%d X=%s Y=%s' % (v['t2'][3], v['t2'][4], v['t2'][5]))
            print('      exact max at Z_%d X=%s Y=%s' % (v['t0'][3], v['t0'][4], v['t0'][5]))
        else: print('%-18s %s' % (k, v))
