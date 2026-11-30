"""Role O21.  Test of the statements outside the setting M for twenty-one elements (Lemma L21, Lemma B21, Lemma D21,
Lemma S21, Theorem O) on multisets counted exactly over all signings (lib19, a copy of T19's counter by slices; the
exact set of bad signings divisor by divisor).  Form taken from T19's test_c19.py; generators written here, except
ref17.random_tree_multiset (T17's, copied by T19).   usage: test_o21.py SEED SECONDS [FAMILY]
Families: tree (random trees at every prime), pic (the brief's multiset, reduced to a divisor of its modulus, with
one structure spoiled), kind (single structures or near ones at each prime, level 1), lev7 (two live levels of 7:
the four structures of Lemma L21 and the two that carry nothing), ns7 (a full group of 7 without a single element,
all shapes of 21 = seven sizes of at least 2; and (2^7) with (1^7) at one level), d20 (3-split (19,1,1), heavy at
5, the twenty elements D rich at 7 or at 5)."""
import sys, time, random
import numpy as np
import lib19, ref17, setm19, tab21
rng = random.Random(int(sys.argv[1])); SECS = float(sys.argv[2]); FAMS = sys.argv[3].split(',') if len(sys.argv) > 3 else ['tree', 'pic', 'kind', 'lev7', 'ns7', 'd20']
t0 = time.time(); m = 21
PIC = [2722720, 2858856, 2339337, 4117113, 2066064, 218505, 3403400, 3680250, 2802660, 166335, 4500435, 2545725, 3174930, 1708245, 3061065, 2605845, 553770, 2321550, 2325750, 2589795, 3585945]
L = 4849845
MODS = [3 * 5 * 7 * 11 * 13, 9 * 5 * 7 * 11, 3 * 25 * 7 * 11, 3 * 5 * 49 * 11, 9 * 25 * 7, 3 * 25 * 49, 27 * 5 * 7, 3 * 125 * 7, 5 * 7 * 11 * 13, 25 * 49 * 11, 3 * 5 * 7 * 13 * 17, 3 * 5 * 7 * 17 * 19, 3 * 5 * 7 * 121, 9 * 5 * 7 * 13, 3 * 25 * 7 * 13, 3 * 5 * 343, 3 * 5 * 49 * 13, 3 * 7 * 11 * 13, 3 * 5 * 11 * 13, 9 * 5 * 49]
def live_levels(B, n, q):
    """dict level -> list of full groups as (sizes largest first, R)"""
    out = {}; a = lib19.factor(n).get(q, 0)
    for i in range(1, a + 1):
        fulls = []
        for g in lib19.classes(B, q ** (i - 1)).values():
            sub = {}
            for t in g: sub.setdefault(B[t] % q ** i, []).append(t)
            if len(sub) == q: fulls.append((tuple(sorted((len(c) for c in sub.values()), reverse=True)), len(B) - len(g)))
        if fulls: out[i] = fulls
    return out
def pieces(B, n, with3=False):
    """'N': bad at some divisor prime to 3; q: N_q(B), bad at some e > 1 prime to 3 with all levels live for B and
    largest prime q; 'pure5': level -> bad at 5^i (i live); 'L7': level l' -> bad at some 7^l' 5^k with all levels
    live; 'Lq': for q >= 11, level -> bad at some e with all levels live, largest prime q, q^level || e;
    'all': bad at some divisor of n (only with3)."""
    f = lib19.factor(n); A = lib19.signs(len(B)); Z = np.zeros(A.shape[0], bool)
    live = {q: live_levels(B, n, q) for q in f if q != 3}
    out = {'N': Z.copy(), 'pure5': {}, 'live': live, 'L7': {}, 'Lq': {}, 'all': Z.copy()}
    for q in live: out[q] = Z.copy()
    n3 = n // 3 ** f.get(3, 0)
    for d in lib19.divisors(n if with3 else n3):
        ix = lib19.bad_at(B, d, A)
        if ix.size == 0: continue
        out['all'][ix] = True
        if d % 3 == 0: continue
        out['N'][ix] = True
        if d == 1: continue
        fd = lib19.factor(d)
        if all(e in live[q] for q, e in fd.items()):
            q = max(fd); out[q][ix] = True
            if len(fd) == 1 and 5 in fd: v = Z.copy(); v[ix] = True; out['pure5'][fd[5]] = v
            if q == 7: out['L7'].setdefault(fd[7], Z.copy())[ix] = True
            if q >= 11: out['Lq'].setdefault((q, fd[q]), Z.copy())[ix] = True
    return out
T5 = {(tuple(sorted(groups)), R): v for (groups, R), v in tab21.T5_21.items()}
def struct5(fulls, mm):
    if any(len({r % 2 for r in s}) > 1 for s, R in fulls): return None
    return (tuple(sorted(s for s, R in fulls)), mm - sum(sum(s) for s, R in fulls))
def setres(B, n, i, q, r):
    m2 = n // q
    B[i] = lib19.crt([r % q, B[i] % m2], [q, m2]) if m2 > 1 else r % q
def single_digits(p, S, big=None):
    """residues modulo p: the elements of S (p - 1 of them) alone in p - 1 classes, the others in one class"""
    cls = rng.sample(range(p), p); res = {t: cls[0] for t in range(m)}
    for k, s in enumerate(S): res[s] = cls[k + 1]
    return res
def comp(total, k, low):
    parts = [low] * k
    for _ in range(total - low * k): parts[rng.randrange(k) if rng.random() < 0.6 else 0] += 1
    return parts
def by_sizes(p, sizes, order=None):
    order = order or rng.sample(range(m), m); cls = rng.sample(range(p), len(sizes)); res = {}; pos = 0; blocks = []
    for c, s in zip(cls, sizes):
        for t in order[pos:pos + s]: res[t] = c
        blocks.append(order[pos:pos + s]); pos += s
    return res, blocks
def gen(fam):
    if fam == 'tree':
        n = rng.choice(MODS); return ref17.random_tree_multiset(rng, m, n, heavy_bias=rng.choice([0.3, 0.6, 0.9])), n
    if fam == 'pic':
        n = 105 * rng.choice([1, 11, 13, 11 * 13, 11 * 13, 11 * 13 * 17, 11 * 17, 13 * 17 * 19, 11 * 13 * 17 * 19]); B = [b % n for b in PIC]
        for _ in range(rng.choice([1, 1, 2, 3])):
            p = rng.choice([3, 5, 7, 7, 5, 3] + [q for q in (11, 13) if n % q == 0]); t = rng.randrange(m)
            setres(B, n, t, p, B[rng.randrange(m)] % p if rng.random() < 0.8 else rng.randrange(p))
        return B, n
    if fam == 'kind':
        ps = [3, 5, 7] + rng.choice([[], [11], [11, 13], [13], [11, 13, 17], [17, 19]]); cols = []
        if rng.random() < 0.15: ps.remove(rng.choice([3, 5, 7]))
        for p in ps:
            r = rng.random()
            if r < 0.55: res = single_digits(p, rng.sample(range(m), p - 1))
            elif r < 0.8 and m - p - 1 >= 1: res, _ = by_sizes(p, [m - p - 1, 3] + [1] * (p - 2))
            elif r < 0.9 and m - p - 3 >= 1: res, _ = by_sizes(p, [m - p - 3, 5] + [1] * (p - 2))
            else: res = {t: rng.randrange(p) for t in range(m)}
            cols.append(res)
        n = 1
        for p in ps: n *= p
        return [lib19.crt([c[t] for c in cols], ps) for t in range(m)], n
    if fam == 'lev7':
        # level 1 of 7: one of six lists of classes; level 2: the class of at least seven is split, the others mostly not
        kind = rng.choice(['9', '74', '72+2', '2^7+7', '83', '733', '9', '74'])
        sizes = {'9': [9, 2, 2, 2, 2, 2, 2], '74': [7, 4, 2, 2, 2, 2, 2], '83': [8, 3, 2, 2, 2, 2, 2], '733': [7, 3, 3, 2, 2, 2, 2]}.get(kind)
        with3 = rng.random() < 0.3; n = 49 * 5 * (3 if with3 else 1); order = rng.sample(range(m), m); r49 = {}; r5 = {}
        if kind == '72+2':
            # modulus 343: modulo 7 one class of 19 and one of 2 (not full); modulo 49 the 19 in (7,2^6); modulo 343 the seven split
            n = 343 * 5; big, two = order[:19], order[19:]; c0, c1 = rng.sample(range(7), 2); d = rng.sample(range(7), 7)
            blocks = [big[:7]] + [big[7 + 2 * j:9 + 2 * j] for j in range(6)]
            for j, bl in enumerate(blocks):
                for t in bl: r49[t] = c0 + 7 * d[j] + 49 * (0 if rng.random() < 0.9 else rng.randrange(7))
            for k, t in enumerate(blocks[0]): r49[t] = c0 + 7 * d[0] + 49 * k
            x = rng.randrange(49)
            for t in two: r49[t] = c1 + 7 * (x if rng.random() < 0.9 else rng.randrange(49))
            blocks.append(two)
        elif kind == '2^7+7':
            n = 343 * 5; big, seven = order[:14], order[14:]; c0, c1 = rng.sample(range(7), 2); d = rng.sample(range(7), 7)
            blocks = [seven] + [big[2 * j:2 * j + 2] for j in range(7)]
            for j in range(7):
                for t in blocks[j + 1]: r49[t] = c0 + 7 * d[j] + 49 * (0 if rng.random() < 0.9 else rng.randrange(7))
            y = rng.randrange(7)
            for k, t in enumerate(seven): r49[t] = c1 + 7 * y + 49 * k
        else:
            cls = rng.sample(range(7), 7); blocks = []; pos = 0
            for c, s in zip(cls, sizes):
                bl = order[pos:pos + s]; pos += s; blocks.append(bl); dg = rng.randrange(7)
                for t in bl: r49[t] = c + 7 * (dg if rng.random() < 0.92 else rng.randrange(7))
            star = blocks[0]; digs = rng.sample(range(7), 7)
            for k, t in enumerate(star): r49[t] = cls[0] + 7 * (digs[k] if k < 7 else digs[0] if rng.random() < 0.8 else rng.randrange(7))
            if kind == '74' and rng.random() < 0.3:
                a, b = rng.sample(range(7), 2)
                for k, t in enumerate(blocks[1]): r49[t] = cls[1] + 7 * (a if k < 2 else b)
        for bl in blocks:
            c5 = rng.randrange(5)
            for t in bl: r5[t] = c5 if rng.random() < 0.93 else rng.randrange(5)
        q7 = n // 5 // (3 if n % 3 == 0 else 1); ms = [q7, 5] + ([3] if n % 3 == 0 else [])
        return [lib19.crt([r49[t], r5[t]] + ([rng.randrange(3)] if n % 3 == 0 else []), ms) for t in range(m)], n
    if fam == 'ns7':
        r = rng.random()
        if r < 0.25:
            n = 49 * 5; order = rng.sample(range(m), m); c0, c1 = rng.sample(range(7), 2); d = rng.sample(range(7), 7); r49 = {}; blocks = []
            for j in range(7):
                bl = order[2 * j:2 * j + 2]; blocks.append(bl)
                for t in bl: r49[t] = c0 + 7 * d[j]
            d2 = rng.sample(range(7), 7)
            for k, t in enumerate(order[14:]): r49[t] = c1 + 7 * d2[k]
            blocks.append(order[14:]); ms = [49, 5]
        else:
            n = 7 * 5 * rng.choice([1, 1, 3]); sizes = [3] * 7 if r < 0.45 else [4, 3, 3, 3, 3, 3, 2] if r < 0.55 else comp(21, 7, 2)
            r49, blocks = by_sizes(7, sizes); ms = [7, 5] + ([3] if n % 3 == 0 else [])
        r5 = {}; allsame = rng.random() < 0.35; c5 = rng.randrange(5)
        for bl in blocks:
            if not allsame: c5 = rng.randrange(5)
            for t in bl: r5[t] = c5 if rng.random() < 0.95 else rng.randrange(5)
        return [lib19.crt([r49[t], r5[t]] + ([rng.randrange(3)] if n % 3 == 0 else []), ms) for t in range(m)], n
    if fam == 'd20':
        # 3-split (19,1,1); heavy at 5; D = B less u_2: modulo 7 classes of even size, or (14,1^6), or (4,4,4,2,2,2,2); 11 at times
        n = 3 * 5 * 7 * rng.choice([1, 1, 11, 13]); order = rng.sample(range(m), m); u1, u2 = order[0], order[1]
        r3 = {t: 0 for t in range(m)}; r3[u1] = 1; r3[u2] = 2
        r5 = single_digits(5, rng.sample(range(m), 4))
        rest = [t for t in order if t != u2]; rng.shuffle(rest); k = rng.random()
        sizes = [14, 1, 1, 1, 1, 1, 1] if k < 0.3 else [4, 4, 4, 2, 2, 2, 2] if k < 0.5 else [2 * x for x in comp(10, 7, 1)] if k < 0.8 else comp(20, 7, 1)
        cls = rng.sample(range(7), 7); r7 = {}; pos = 0
        for c, s in zip(cls, sizes):
            for t in rest[pos:pos + s]: r7[t] = c
            pos += s
        r7[u2] = r7[u1] if rng.random() < 0.5 else rng.randrange(7)
        cols = [r3, r5, r7]; ps = [3, 5, 7]
        for q in (11, 13):
            if n % q == 0:
                cols.append(single_digits(q, rng.sample(range(m), q - 1)) if rng.random() < 0.6 else {t: rng.randrange(q) for t in range(m)}); ps.append(q)
        return [lib19.crt([c[t] for c in cols], ps) for t in range(m)], n
stat = {'all': 0, 'fam': {}, 'split': {}, 'inM': 0, 'heavy5': 0, 'heavy7': 0, 'main': 0, 'not5': 0, 'h5not7': 0, 'twolev7': 0, 'nosingle7': 0, 'deep7': {}, 'deep7_zero_structs': 0, 'twolev11': 0, 'D': 0, 'D_E5': 0, 'twofull7': 0, 'shape333': 0}
mx = {'N': 0, 5: 0, 7: 0, 11: 0, 13: 0, 17: 0, 19: 0, 'not5_N5': 0, 'not7_N7': 0, 'ND': 0, 'ND_E5': 0, 'cnt_other_split': 0, 'cnt_not5': 0, 'cnt_h5not7': 0, 'cnt_inM': 0, 'deep7': {}, 'nosingle7': 0, 'best_outside': (0, None, None)}
TAB = {11: tab21.T11_21, 13: tab21.T13_21, 17: tab21.T17_21, 19: tab21.T19_21}
while time.time() - t0 < SECS:
    fam = rng.choice(FAMS); B, n = gen(fam); stat['all'] += 1; stat['fam'][fam] = stat['fam'].get(fam, 0) + 1
    assert len(B) == m
    pc = pieces(B, n, with3=True); exact = pc['all']; cnt = 2 * int(exact.sum())
    assert cnt <= 248462, (B, n, cnt)
    S3, S5, S7 = (setm19.single_structure(B, n, p) if n % p == 0 else None for p in (3, 5, 7))
    h5 = S5 is not None; h7 = S7 is not None; inM = S3 is not None and h5 and h7
    stat['heavy5'] += h5; stat['heavy7'] += h7; stat['inM'] += inM
    if inM: mx['cnt_inM'] = max(mx['cnt_inM'], cnt)
    else:
        assert cnt <= 246038, ('Theorem O', B, n, cnt)
        if cnt > mx['best_outside'][0]: mx['best_outside'] = (cnt, n, sorted(B))
    # Lemma B21
    nN = 2 * int(pc['N'].sum()); assert nN <= tab21.N21, (B, n); mx['N'] = max(mx['N'], nN)
    un = np.zeros(len(exact), bool)
    for q in pc['live']: un |= pc[q]
    assert (un == pc['N']).all(), ('N is not the union of the N_q', B, n)
    assert all(q in (5, 7, 11, 13, 17, 19) for q in pc['live'] if pc['live'][q]), (B, n)
    if pc['live'].get(5):
        n5 = 2 * int(pc[5].sum()); mx[5] = max(mx[5], n5)
        assert n5 <= (48620 if h5 else 38610), (B, n)
        if h5: assert n5 == 48620
        else: mx['not5_N5'] = max(mx['not5_N5'], n5)
        lev = [i for i, v in pc['pure5'].items() if v.any()]; assert len(lev) <= 1, ('two levels of 5', B, n)
        for i, v in pc['pure5'].items():
            key = struct5(pc['live'][5][i], m)
            assert 2 * int(v.sum()) <= (T5[key] if key is not None else 0), ('first tool', B, n, i)
    if pc['live'].get(7):
        n7 = 2 * int(pc[7].sum()); mx[7] = max(mx[7], n7); l = min(pc['live'][7]); fulls = pc['live'][7][l]
        bound = min(tab21.T7_21[(s, R)] for s, R in fulls)
        assert n7 <= bound, ('second tool at 7', B, n, n7, bound)
        first7 = 2 * int(pc['L7'][l].sum()) if l in pc['L7'] else 0
        assert first7 <= min(tab21.T7_21_first[(s, R)] for s, R in fulls), ('first level of 7', B, n)
        if any(1 not in s for s, R in fulls):
            stat['nosingle7'] += 1; mx['nosingle7'] = max(mx['nosingle7'], first7)
            if any(s == (3,) * 7 for s, R in fulls): stat['shape333'] += 1
        if len(fulls) > 1: stat['twofull7'] += 1
        if len(pc['live'][7]) > 1: stat['twolev7'] += 1
        deep = [c for c, v in pc['L7'].items() if c > l and v.any()]          # Lemma L21
        if deep:
            assert len(fulls) == 1 and fulls[0] in tab21.UPPER7 and len(deep) == 1, ('Lemma L21', B, n, fulls, deep)
            dv = 2 * int(pc['L7'][deep[0]].sum()); assert dv <= tab21.UPPER7[fulls[0]], ('Lemma L21', B, n, dv)
            if fulls[0][1] > 0:      # the elements outside the full group form one class modulo 7^l
                g = [t for t in range(m)]; cl7 = lib19.sizes(B, 7 ** l); assert sorted(cl7) == sorted(fulls[0][0] + (fulls[0][1],)), ('Lemma L21, one class outside', B, n)
            stat['deep7'][fulls[0]] = stat['deep7'].get(fulls[0], 0) + 1; mx['deep7'][fulls[0]] = max(mx['deep7'].get(fulls[0], 0), dv)
        elif len(pc['live'][7]) > 1 and len(fulls) == 1 and fulls[0] in (((8, 3, 2, 2, 2, 2, 2), 0), ((7, 3, 3, 2, 2, 2, 2), 0)): stat['deep7_zero_structs'] += 1
        if not h7: assert n7 <= 10398, (B, n); mx['not7_N7'] = max(mx['not7_N7'], n7)
    for q in (11, 13, 17, 19):
        if pc['live'].get(q):
            nq = 2 * int(pc[q].sum()); mx[q] = max(mx[q], nq); i = min(pc['live'][q]); fulls = pc['live'][q][i]
            assert len(fulls) == 1 and 1 in fulls[0][0], (B, n)
            assert nq <= TAB[q][fulls[0]], ('second tool', q, B, n)
            if len(pc['live'][q]) > 1:
                assert q == 11; stat['twolev11'] += 1
                assert not any(v.any() for (qq, lv), v in pc['Lq'].items() if qq == q and lv > i), ('Remark 6.1 at 11', B, n)
    # the 3-split
    fs = setm19.first_split(B, n, 3) if n % 3 == 0 else None
    split = (m,) if fs is None else tuple(len(c) for c in fs[1])
    stat['split'][split] = stat['split'].get(split, 0) + 1
    if split != (19, 1, 1):
        N, II, III = tab21.row(split)
        assert cnt <= N + II + III and 2 * int((exact & ~pc['N']).sum()) <= II + III, ('row', split, B, n)
        mx['cnt_other_split'] = max(mx['cnt_other_split'], cnt)
        continue
    # 3-split (19,1,1): Lemma D21, with T20's Lemma N20 and Lemma C20 for the twenty elements D
    stat['main'] += 1
    j0, cl = fs; u1, u2 = cl[1][0], cl[2][0]
    X = np.zeros(len(exact), bool); X[lib19.bad_at(B, 3 ** j0)] = True; assert 2 * int(X.sum()) == 184756
    D = [B[t] for t in range(m) if t != u2]; pd = pieces(D, n); stat['D'] += 1
    AD = lib19.signs(20); F0 = AD.sum(axis=1) == 0
    nprime = 2 * int((pd['N'] & ~F0).sum()); mx['ND'] = max(mx['ND'], nprime)
    assert nprime <= 2178, ('Lemma N20', B, n)
    assert cnt <= 184756 + nN + nprime and 2 * int((exact & ~X & ~pc['N']).sum()) <= nprime, ('Lemma D21', B, n)
    if h5:
        stat['D_E5'] += 1; mx['ND_E5'] = max(mx['ND_E5'], nprime)
        assert not (pd['live'].get(5) and pd[5].any()), ('(E5)', B, n)
        assert nprime <= 1052, ('(E5), Lemma C20', B, n)
    if not h5: stat['not5'] += 1; assert cnt <= 239762, (B, n, cnt); mx['cnt_not5'] = max(mx['cnt_not5'], cnt)
    elif not h7: stat['h5not7'] += 1; assert cnt <= 246038, (B, n, cnt); mx['cnt_h5not7'] = max(mx['cnt_h5not7'], cnt)
print('seed %s, families %s, %d s: multisets of twenty-one elements counted exactly: %d; by family: %s; by 3-split: %s' % (sys.argv[1], ','.join(FAMS), int(time.time() - t0), stat['all'], sorted(stat['fam'].items()), sorted(stat['split'].items(), key=lambda kv: -kv[1])))
print('  in the setting M: %d; heavy at 5: %d, heavy at 7: %d; 3-split (19,1,1): %d (not heavy at 5: %d; heavy at 5 and not at 7: %d); the twenty elements D counted: %d (with B heavy at 5: %d)' % (stat['inM'], stat['heavy5'], stat['heavy7'], stat['main'], stat['not5'], stat['h5not7'], stat['D'], stat['D_E5']))
print('  a full group of 7 without a single element at the first live level: %d (of shape (3^7): %d); two full groups at the first live level of 7: %d; two live levels of 7: %d; a second level of 7 with signings, by the structure of the first level: %s (the largest numbers of such signings: %s); second level live under (8,3,2^5) or (7,3,3,2^4), no signing there: %d; two live levels of 11: %d' % (stat['nosingle7'], stat['shape333'], stat['twofull7'], stat['twolev7'], stat['deep7'], mx['deep7'], stat['deep7_zero_structs'], stat['twolev11']))
print('  the largest met:', {k: v for k, v in mx.items() if k not in ('deep7',)})
print('  ASSERTED in every multiset: count <= 248462; outside the setting M count <= 246038; |N(B)| <= 62838 and N(B) = the union of the N_q(B); |N_5| <= 48620 (= 48620 if heavy at 5, <= 38610 if not), at most one level of 5 with a signing, each level <= the first tool; |N_7| <= the table of the first live level with the second level added (<= 10398 if not heavy at 7); the first live level of 7 alone <= its table; a second level of 7 with signings only under the four structures of Lemma L21, one such level, at most 384, 384, 256, 256; |N_q| <= the table for q = 11, 13, 17, 19, one full group with a single element, no signing at a second live level of 11; for a 3-split other than (19,1,1): count <= its row and |Bad outside N| <= II + III; for (19,1,1): |X| = 184756, |Bad| <= 184756 + |N(B)| + |N\'(D)|, |Bad outside X and N| <= |N\'(D)|, |N\'(D)| <= 2178, and if B is heavy at 5: N_5(D) empty and |N\'(D)| <= 1052; count <= 239762 if not heavy at 5, <= 246038 if heavy at 5 and not at 7')
