# Referee's own tests on twenty elements with first split (8,6,6): Lemma S866 (a) to (d), Theorem R866, and what is used of
# T14 (unions of fourteen), T12 (Y u Z) and T20 (Lemma N20) -- all by exact counts from the definition (cyc.py, pieces20.py).
# usage: t20.py SEED SECONDS MODE
#   MODE 'list'  : every one of the 133 classes of triples of case (c), on Z_15 and with lifts / structures of 7, 11, 13, 25
#   MODE 'one'   : built multisets with exactly one large union, then climbs for |S'| outside case (c)
#   MODE 'free'  : built multisets of all kinds, climbs for |S'| + |N'(B)| and for the number of bad signings
import sys, time, random, itertools, json
import numpy as np
import cyc, pieces20, list_c, list_c2

seed = int(sys.argv[1]); secs = float(sys.argv[2]); mode = sys.argv[3]
random.seed(seed)
T0 = time.time()
ST14 = cyc.sums_table(14)
CONST14 = np.zeros(1 << 14, dtype=bool); CONST14[0] = True; CONST14[(1 << 14) - 1] = True
stats = {}
records = []


def bump(kind, **kw):
    d = stats.setdefault(kind, dict(n=0))
    d['n'] += 1
    for k, v in kw.items():
        if k.startswith('min_'):
            d[k] = min(d.get(k, 10 ** 9), v)
        else:
            d[k] = max(d.get(k, -1), v)


def crt(res, mods):
    n = 1
    for m in mods:
        n *= m
    x = 0
    for r, m in zip(res, mods):
        M = n // m
        x += r * M * pow(M, -1, m)
    return x % n


def full_group_5(B, n):
    """(i, k_X, k_Y, k_Z) if B (ordered X, Y, Z) is one full group at level i of 5, else None"""
    for i in range(1, cyc.v_p(n, 5) + 1):
        if len(set(b % 5 ** (i - 1) for b in B)) == 1:
            cl = sorted(set(b % 5 ** i for b in B))
            if len(cl) == 5:
                kX = tuple(sum(1 for b in B[0:8] if b % 5 ** i == c) for c in cl)
                kY = tuple(sum(1 for b in B[8:14] if b % 5 ** i == c) for c in cl)
                kZ = tuple(sum(1 for b in B[14:20] if b % 5 ** i == c) for c in cl)
                return i, kX, kY, kZ
        else:
            break
    return None


def analyse(elems, n):
    p = pieces20.pieces(elems, n, want_sets=True)
    B = p['B']
    res = pieces20.tx_image_check(p['sets'], B, n)      # asserts the two maps of Lemma S866 (a) for T_X, T_Y, T_Z
    info = {}
    for w in ('XY', 'XZ'):
        A, Np, by = res[w]
        i1, N5 = cyc.n5_small(A, n, by)
        nn = int(Np.sum()); n5 = int(N5.sum())
        large = n5 > 20
        # what is used of T14
        assert nn <= 34
        if n5 > 0:
            assert not (Np & ~N5 & ~CONST14).any(), ('N5 nonempty, N\' outside N5 and constants', B, n, w)
        if large:
            st = cyc.structure(A, n, 5, i1)
            assert len(st) == 1 and st[0][0] and st[0][1] in ((4, 4, 2, 2, 2), (6, 2, 2, 2, 2)), (B, n, w, st)
        else:
            assert nn <= 22, ('union not large with more than 22', B, n, w, nn, n5)
        # Fact X14 for the union
        has6 = i1 is not None and max(np.unique([b % 5 ** i1 for b in A], return_counts=True)[1]) >= 6
        if not has6:
            assert not (Np & ~N5 & ~CONST14).any(), ('Fact X14 fails for a union', B, n, w)
        info[w] = dict(n=nn, n5=n5, large=large, i1=i1)
    nYZ = int(res['YZ'][1].sum())
    assert nYZ <= 8, ('Lemma N12 as used fails', B, n, nYZ)
    nXY, nXZ = info['XY']['n'], info['XZ']['n']
    TX, TY, TZ, Sp, Np = p['TX'], p['TY'], p['TZ'], p['Sp'], p['Np']
    # (a)
    assert TX <= nXY * nXZ // 2 and TY <= nXY * nYZ // 2 and TZ <= nXZ * nYZ // 2, ('(a) product', B, n)
    if info['XY']['n5'] > 0:
        assert TX <= 16 * nXZ, ('(a) count 16', B, n)
    if info['XZ']['n5'] > 0:
        assert TX <= 16 * nXY, ('(a) count 16, exchanged', B, n)
    fg = full_group_5(B, n)
    is44444 = fg is not None and tuple(x + y + z for x, y, z in zip(fg[1], fg[2], fg[3])) == (4, 4, 4, 4, 4)
    nlarge = int(info['XY']['large']) + int(info['XZ']['large'])
    # Lemma N20 as used
    assert Np <= 2178
    if not is44444:
        assert Np <= 2076, ('N20: more than 2076 outside (4,4,4,4,4)', B, n, Np)
    kind = None
    if nlarge == 2:
        kind = 'c: both large'
        assert fg is not None and fg[0] == info['XY']['i1'] == info['XZ']['i1'], ('(c): not one full group at one level', B, n)
        i, kX, kY, kZ = fg
        tau = list_c.FF(kX, kY, kZ) + list_c.FC(kX, kY) + list_c.FC(kX, kZ) + 2
        s = tuple(x + y + z for x, y, z in zip(kX, kY, kZ))
        assert TX <= tau, ('(c): T_X above tau', B, n, TX, tau)
        assert TX <= list_c.FF(kX, kY, kZ) + 2, ('Claim K: T_X above FF + 2', B, n, TX)
        bump('c: FF + 2', min_FF2_minus_TX=list_c.FF(kX, kY, kZ) + 2 - TX)
        assert Sp <= tau + 4 * (nXY + nXZ)
        assert Sp <= 768 and Sp + list_c.NB(s) <= 2624
        fine = tau + min(4 * nXY, 8 * list_c2.max_restr(kY, kX)) + min(4 * nXZ, 8 * list_c2.max_restr(kZ, kX))
        assert TY <= 8 * list_c2.max_restr(kY, kX) and TZ <= 8 * list_c2.max_restr(kZ, kX), ('finer T_Y, T_Z fail', B, n)
        assert Sp <= fine <= 528, ('finer (c) fails', B, n, Sp, fine)
        bump('c: finer bound', min_fine_minus_Sp=fine - Sp)
        assert Np <= list_c.NB(s), ('N20 number for the sizes fails', B, n, s, Np)
        assert p['SpNp'] <= Sp + Np <= 2624
        bump(kind, Sp=Sp, TX=TX, SpNp=Sp + Np, Np=Np, min_tau_minus_TX=tau - TX, min_tauFF_minus_TX=list_c.FF(kX, kY, kZ) - TX,
             total=p['total'], III=p['III'], min_room=tau + 4 * (nXY + nXZ) - Sp)
        if is44444:
            assert Sp <= 322
            bump('c: both large, (4,4,4,4,4)', Sp=Sp, Np=Np, SpNp=Sp + Np, total=p['total'])
        info['tau'] = tau; info['s'] = s; info['k'] = (kX, kY, kZ)
    elif is44444:
        kind = 'd: (4,4,4,4,4), not both large'
        assert Sp <= 178, ('(d) fails', B, n, Sp)
        assert Sp + Np <= 2356
        bump(kind, Sp=Sp, Np=Np, SpNp=Sp + Np, total=p['total'], nXY=nXY, nXZ=nXZ)
    elif nlarge == 1:
        kind = 'b: exactly one large'
        assert Sp <= 576, ('(b) one large fails', B, n, Sp)
        wl = 'XY' if info['XY']['large'] else 'XZ'
        wo = 'XZ' if wl == 'XY' else 'XY'
        # the referee's sharper number (unrefereed): 568, and 444 if the large union has 32
        assert Sp <= (444 if info[wl]['n5'] == 32 else 568)
        assert Sp <= 456, ('the referee\'s 456 fails', B, n, Sp)
        assert Sp <= (324 if info[wl]['n5'] == 32 else 448), ('the referee\'s 448 / 324 fails', B, n, Sp)
        bump(kind, Sp=Sp, TX=TX, TY=TY, TZ=TZ, Np=Np, SpNp=Sp + Np, total=p['total'], n_other=info[wo]['n'],
             n_other_n5empty=(info[wo]['n'] if info[wo]['n5'] == 0 else 0))
    else:
        kind = 'b: neither large'
        assert Sp <= 418, ('(b) neither large fails', B, n, Sp)
        bump(kind, Sp=Sp, TX=TX, Np=Np, SpNp=Sp + Np, total=p['total'], n_max=max(nXY, nXZ), n_prod=nXY * nXZ // 2)
    if is44444:
        assert Sp <= 90, ('the referee\'s 90 under (4,4,4,4,4) fails', B, n, Sp)
        _i, _kX, _kY, _kZ = fg
        assert TX <= list_c.FF(_kX, _kY, _kZ) + 2 and TY <= list_c.FF(_kY, _kX, _kZ) and TZ <= list_c.FF(_kZ, _kX, _kY), ('Claim K under (4,4,4,4,4) fails', B, n, TX, TY, TZ)
        assert Sp <= 66, ('the referee\'s 66 under (4,4,4,4,4) fails', B, n, Sp)
        bump('(4,4,4,4,4), all', Sp=Sp, Np=Np, SpNp=Sp + Np, total=p['total'], outside=p['outside'])
    # Theorem R866
    assert p['E'] == 27232 and p['III'] <= 4544
    assert Sp + Np <= 2652 and p['outside'] <= 34428 and p['total'] <= 219184, ('Theorem R866 fails', B, n, p['total'])
    if p['total'] > 219190:
        print('MORE THAN 219190:', p['total'], n, B, flush=True)
    bump('all', Sp=Sp, Np=Np, SpNp=Sp + Np, total=p['total'], outside=p['outside'], III=p['III'])
    out = dict(kind=kind, Sp=Sp, Np=Np, total=p['total'], TX=TX, TY=TY, TZ=TZ, nXY=nXY, nXZ=nXZ, nYZ=nYZ, III=p['III'],
               n5XY=info['XY']['n5'], n5XZ=info['XZ']['n5'], outside=p['outside'])
    out.update({k: info[k] for k in ('tau', 's', 'k') if k in info})
    return out


# ---------- builders ----------
def col_from_vectors(kX, kY, kZ, q):
    """residues modulo q (5 or 25) for the twenty elements (X, Y, Z in this order) with the given class vectors modulo 5"""
    cl = random.sample(range(5), 5)
    col = []
    lifts = [random.randrange(q // 5) for _ in range(5)]
    for k in (kX, kY, kZ):
        part = []
        for c in range(5):
            for _ in range(k[c]):
                if q > 5 and random.random() < 0.25:
                    part.append(cl[c] + 5 * random.randrange(q // 5))
                else:
                    part.append(cl[c] + 5 * lifts[c])
        random.shuffle(part)
        col += part
    return col


def col_template(q, style):
    """residues modulo q (7, 49, 11, 13, ...) for the twenty elements in the order X, Y, Z"""
    p = [pp for pp in (7, 11, 13) if q % pp == 0][0]
    if style == 'one':
        return [random.randrange(q)] * 20
    if style == 'random':
        pool = random.sample(range(q), random.randrange(2, min(q, 9)))
        return [random.choice(pool) for _ in range(20)]
    if style == 'sizes':
        sizes = random.choice({7: [(4, 4, 4, 2, 2, 2, 2), (6, 4, 2, 2, 2, 2, 2), (8, 2, 2, 2, 2, 2, 2), (4, 4, 4, 4, 2, 1, 1), (14, 1, 1, 1, 1, 1, 1)],
                               11: [(10, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1), (2, 2, 2, 2, 2, 2, 2, 2, 2, 1, 1), (20,)],
                               13: [(8, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1), (20,)]}[p])
        cl = random.sample(range(p), len(sizes))
        col = []
        for c, s in zip(cl, sizes):
            col += [c + p * random.randrange(q // p)] * s
        r = random.random()
        if r < 0.6:
            random.shuffle(col)
        return col
    if style == 'unionXZ' or style == 'unionXY':
        # a structure of 7 on a union of fourteen with one full group and single elements, the third class in one class
        sizes = random.choice([(8, 1, 1, 1, 1, 1, 1), (5, 4, 1, 1, 1, 1, 1), (6, 3, 1, 1, 1, 1, 1), (4, 3, 3, 1, 1, 1, 1), (2, 2, 2, 2, 2, 2, 2)])
        cl = random.sample(range(p), len(sizes))
        u = []
        for c, s in zip(cl, sizes):
            u += [c + p * random.randrange(q // p)] * s
        if random.random() < 0.5:
            random.shuffle(u)
        elif random.random() < 0.5:
            u = u[8:] + u[:8]
        third = [random.choice(u)] * 6 if random.random() < 0.5 else [random.randrange(q) for _ in range(6)]
        if style == 'unionXZ':
            return u[:8] + third + u[8:]
        return u[:8] + u[8:] + third
    raise ValueError(style)


def rand_vec(total, parts=5):
    v = [0] * parts
    for _ in range(total):
        v[random.randrange(parts)] += 1
    return tuple(v)


def build(kX, kY, kZ, mods3, modlist, styles=None):
    """a multiset on Z_(3^a * prod(modlist)); mods3 = 3 or 9 (split level 1, with random second residues if 9)"""
    cols = [col_from_vectors(kX, kY, kZ, modlist[0])]
    for q in modlist[1:]:
        st = random.choice(styles or ['one', 'random', 'sizes', 'sizes', 'unionXZ', 'unionXY'])
        cols.append(col_template(q, st))
    if mods3 == 3:
        c3 = [0] * 8 + [1] * 6 + [2] * 6
    else:
        r = random.random()
        if r < 0.5:   # split level 1, deeper residues by pairs or random
            c3 = [0 + 3 * random.randrange(3) for _ in range(8)] + [1 + 3 * random.randrange(3) for _ in range(6)] + [2 + 3 * random.randrange(3) for _ in range(6)]
        else:         # split level 2
            c0 = random.randrange(3)
            c3 = [c0] * 8 + [c0 + 3] * 6 + [c0 + 6] * 6
    mods = [mods3] + list(modlist)
    n = 1
    for m in mods:
        n *= m
    return [crt([c3[t]] + [c[t] for c in cols], mods) for t in range(20)], n, mods


def mutate(B, n, mods):
    """change one element's residue modulo one of the moduli prime to 3 (copy from another element, or a fresh residue)"""
    B2 = list(B)
    t = random.randrange(20)
    q = random.choice(mods[1:])
    if random.random() < 0.6:
        newr = B[random.randrange(20)] % q
    else:
        newr = random.randrange(q)
    res = [newr if m == q else B[t] % m for m in mods]
    B2[t] = crt(res, mods)
    if random.random() < 0.3:
        # move a pair together: a second element of the same class modulo 3 gets the same residue
        cand = [u for u in range(20) if u != t and B[u] % 3 == B[t] % 3]
        u = random.choice(cand)
        res = [newr if m == q else B[u] % m for m in mods]
        B2[u] = crt(res, mods)
    return B2


MODL = [(5,), (25,), (5, 7), (5, 7), (5, 11), (5, 13), (25, 7), (5, 49), (5, 7, 11)]

if mode == 'list':
    rows = json.load(open('list_c.json'))
    rows.sort(key=lambda r: -r['tot'])
    done = 0
    # first: every class of triples once on Z_15
    for r in rows:
        B, n, mods = build(r['kX'], r['kY'], r['kZ'], 3, (5,))
        o = analyse(B, n)
        assert o['kind'].startswith('c'), o
        records.append((o['Sp'] + o['Np'], o['Sp'], o['Np'], o['TX'], o['tau'], r['tot'], n, tuple(r['kX']), tuple(r['kY']), tuple(r['kZ'])))
        done += 1
    print('all', done, 'classes of triples on Z_15: done; largest |S\'| + |N\'|:', max(x[0] for x in records), flush=True)
    top = [r for r in rows if r['tot'] >= 2500]
    rnd = 0
    while time.time() - T0 < secs:
        r = random.choice(top) if random.random() < 0.6 else random.choice(rows)
        ml = random.choice(MODL)
        B, n, mods = build(r['kX'], r['kY'], r['kZ'], random.choice([3, 3, 9]), ml)
        o = analyse(B, n)
        records.append((o['Sp'] + o['Np'], o['Sp'], o['Np'], o['TX'], o.get('tau', -1), r['tot'], n, tuple(r['kX']), tuple(r['kY']), tuple(r['kZ'])))
        rnd += 1
    print('random lifts and structures:', rnd)
else:
    rows = json.load(open('list_c.json'))
    while time.time() - T0 < secs:
        ml = random.choice(MODL[2:])
        if mode == 'one':
            a = random.choice(list_c.A_LIST)
            while True:
                kX = tuple(random.randrange(x + 1) for x in a)
                if sum(kX) == 8:
                    break
            kY = tuple(x - y for x, y in zip(a, kX))
            r = random.random()
            if r < 0.3:
                kZ = rand_vec(6)
            elif r < 0.6:
                c = random.randrange(5); kZ = tuple(6 if i == c else 0 for i in range(5))
            else:
                c = random.sample(range(5), 2); kZ = tuple(4 if i == c[0] else (2 if i == c[1] else 0) for i in range(5))
            if random.random() < 0.5:
                kY, kZ = kZ, kY
            styles = ['unionXZ', 'unionXY', 'sizes', 'one']
            target = lambda o: o['Sp'] if not o['kind'].startswith('c') else -1
        else:
            r = random.random()
            if r < 0.35:
                rr = random.choice(rows); kX, kY, kZ = rr['kX'], rr['kY'], rr['kZ']
            elif r < 0.6:
                kX = random.choice([(2, 2, 2, 2, 0), (4, 4, 0, 0, 0), (2, 2, 2, 1, 1), (4, 2, 2, 0, 0), (4, 1, 1, 1, 1)]); kY = random.choice([(2, 2, 2, 0, 0), (0, 0, 2, 2, 2), (0, 0, 0, 2, 4), (2, 1, 1, 1, 1), (6, 0, 0, 0, 0)]); kZ = random.choice([(0, 0, 2, 2, 2), (2, 0, 0, 2, 2), (0, 2, 0, 0, 4), (0, 0, 0, 0, 6), (2, 2, 0, 0, 2)])
            else:
                kX, kY, kZ = rand_vec(8), rand_vec(6), rand_vec(6)
            styles = None
            which = random.random()
            target = (lambda o: o['Sp'] + o['Np']) if which < 0.5 else (lambda o: o['total'])
        B, n, mods = build(kX, kY, kZ, random.choice([3, 3, 9]), ml, styles)
        o = analyse(B, n)
        cur = target(o)
        for step in range(60):
            if time.time() - T0 > secs:
                break
            B2 = mutate(B, n, mods)
            try:
                pieces20.reorder(B2, n)
            except AssertionError:
                continue
            o2 = analyse(B2, n)
            val = target(o2)
            if val >= cur:
                if val > cur:
                    records.append((val, o2['kind'], o2['Sp'], o2['Np'], o2['total'], o2['TX'], o2['nXY'], o2['nXZ'], o2['n5XY'], o2['n5XZ'], n, tuple(sorted(B2))))
                B, cur, o = B2, val, o2

print('mode', mode, 'seed', seed, 'seconds', round(time.time() - T0))
for k, v in sorted(stats.items()):
    print(k, v)
records.sort(reverse=True, key=lambda x: x[0])
print('records, at most fifteen:')
for r in records[:15]:
    print(r)
if mode == 'one':
    print('records outside case (c), at most ten:')
    k = 0
    for r in records:
        if not r[1].startswith('c'):
            print(r); k += 1
            if k == 10:
                break
