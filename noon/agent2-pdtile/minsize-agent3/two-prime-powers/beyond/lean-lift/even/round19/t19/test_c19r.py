"""Role T19.  Test of the crude lemmas (Lemma B19, Lemma C18, Lemma S19, Theorem 1's cases outside the setting M) on
random multisets of nineteen elements with random trees at every prime (generator: ref17.random_tree_multiset, the
seventeen-element text's; and the builders of setm19 with one structure spoiled).  Exact sets of bad signings by
lib19, divisor by divisor.  usage: test_c19.py SEED SECONDS"""
import sys, time, random
import numpy as np
import lib19, ref17, setm19, tab19
rng = random.Random(int(sys.argv[1])); SECS = float(sys.argv[2]); t0 = time.time()
MODS = [3 * 5 * 7 * 11 * 13, 9 * 5 * 7 * 11, 3 * 25 * 7 * 11, 3 * 5 * 49 * 11, 9 * 25 * 7, 3 * 25 * 49, 27 * 5 * 7, 3 * 125 * 7, 5 * 7 * 11 * 13, 25 * 49 * 11, 3 * 5 * 7 * 11 * 13 * 17, 3 * 5 * 7 * 13 * 17 * 19, 3 * 5 * 7 * 121, 3 * 5 * 7 * 169, 9 * 5 * 7 * 11 * 13, 3 * 25 * 7 * 13, 3 * 5 * 343, 3 * 625 * 7, 3 * 5 * 49 * 13]
def live_levels(B, n, q):
    """dict level -> list of full groups as (sizes largest first, R)"""
    out = {}; m = len(B); a = lib19.factor(n).get(q, 0)
    for i in range(1, a + 1):
        fulls = []
        for g in lib19.classes(B, q ** (i - 1)).values():
            sub = {}
            for t in g: sub.setdefault(B[t] % q ** i, []).append(t)
            if len(sub) == q: fulls.append((tuple(sorted((len(c) for c in sub.values()), reverse=True)), m - len(g)))
        if fulls: out[i] = fulls
    return out
def pieces(B, n):
    """dict q -> boolean vector: N_q(B), the signings bad at some e > 1 prime to 3 with all levels live and largest
    prime q; 'pure5': dict level -> vector (bad at 5^i, i live); 'N': bad at some divisor prime to 3"""
    f = lib19.factor(n); A = lib19.signs(len(B)); Z = np.zeros(A.shape[0], bool)
    live = {q: live_levels(B, n, q) for q in f if q != 3}
    out = {'N': Z.copy(), 'pure5': {}, 'live': live, 'L7': {}}
    for q in live: out[q] = Z.copy()
    n3 = n // 3 ** f.get(3, 0)
    for d in lib19.divisors(n3):
        ix = lib19.bad_at(B, d, A)
        if ix.size == 0: continue
        out['N'][ix] = True
        if d == 1: continue
        fd = lib19.factor(d)
        if all(e in live[q] for q, e in fd.items()):
            out[max(fd)][ix] = True
            if len(fd) == 1 and 5 in fd: v = Z.copy(); v[ix] = True; out['pure5'][fd[5]] = v
            if max(fd) == 7: out['L7'].setdefault(fd[7], Z.copy())[ix] = True
    return out
T5 = {}
for (groups, R), v in tab19.T5_19.items(): T5[(tuple(sorted(groups)), R)] = v
T5D = {}
for (groups, R), v in tab19.T5_18.items(): T5D[(tuple(sorted(groups)), R)] = v
def struct5(fulls, m):
    """key of the first tool for a level of 5, or None if some full group has sizes of both parities"""
    if any(len({r % 2 for r in s}) > 1 for s, R in fulls): return None
    return (tuple(sorted(s for s, R in fulls)), m - sum(sum(s) for s, R in fulls))
stat = {'all': 0, 'split': {}, 'heavy5': 0, 'heavy7': 0, 'main171': 0, 'not5': 0, 'h5not7': 0, 'twolev7': 0, 'nosingle7': 0, 'pure_levels2': 0, 'D': 0, 'deep7': 0, 'D_nosingle7': 0, 'kinds': {}}
mx = {'N': 0, 5: 0, 7: 0, 11: 0, 13: 0, 17: 0, 19: 0, 'not5_N5': 0, 'not7_N7': 0, 'Dq5': 0, 'Dq7': 0, 'Dq11': 0, 'Dq13': 0, 'cnt_not171': 0, 'cnt_not5': 0, 'cnt_h5not7': 0, 'cnt': 0, 'deep7': 0, 'Dq5_two_levels': 0, 'D7_nosingle': 0}
while time.time() - t0 < SECS:
    r = rng.random(); kindname = 'as before'
    if r < 0.10:
        # (added) the eighteen elements D = B less u_2 with two levels of 5: ten in one class modulo 5, in five
        # pairs modulo 25; four more pairs, each (mostly) in one class modulo 25; u_2 mostly congruent to u_1
        n = 3 * 25 * rng.choice([1, 7]); els = list(range(19)); rng.shuffle(els); u2 = els[0]; D = els[1:]; u1 = rng.choice(D)
        cls = rng.sample(range(5), 5); r25 = {}; dg = rng.sample(range(5), 5)
        for t in range(10): r25[D[t]] = cls[0] + 5 * dg[t // 2]
        for j in range(4):
            d0 = rng.randrange(5)
            for x in D[10 + 2 * j: 12 + 2 * j]: r25[x] = cls[j + 1] + 5 * (d0 if rng.random() < 0.95 else rng.randrange(5))
        r25[u2] = r25[u1] if rng.random() < 0.8 else rng.randrange(25)
        ms = [3, 25] + ([7] if n % 7 == 0 else []); z7 = rng.random() < 0.5
        B = [lib19.crt([1 if t == u1 else 2 if t == u2 else 0, r25[t]] + ([0 if z7 else rng.randrange(7)] if n % 7 == 0 else []), ms) for t in range(19)]
        kindname = 'two levels of 5 for the eighteen'
    elif r < 0.18:
        # (added) D in classes of even sizes at least two modulo 7 (no single element): (6,2^6) or (4,4,2^5)
        n = 3 * 7 * rng.choice([1, 5]); els = list(range(19)); rng.shuffle(els); u2 = els[0]; D = els[1:]; u1 = rng.choice(D)
        sizes7 = rng.choice([[6, 2, 2, 2, 2, 2, 2], [4, 4, 2, 2, 2, 2, 2]]); cls = rng.sample(range(7), 7); r7 = {}; pos = 0
        for c7, sz in zip(cls, sizes7):
            for x in D[pos:pos + sz]: r7[x] = c7
            pos += sz
        r7[u2] = r7[u1] if rng.random() < 0.8 else rng.randrange(7)
        ms = [3, 7] + ([5] if n % 5 == 0 else []); z5 = rng.random() < 0.5
        B = [lib19.crt([1 if t == u1 else 2 if t == u2 else 0, r7[t]] + ([0 if z5 else rng.randrange(5)] if n % 5 == 0 else []), ms) for t in range(19)]
        kindname = 'the eighteen in even classes of 7'
    elif r < 0.24:
        # (added) not heavy at 7 with |N_7| = 2796: classes (11,3,1^5) modulo 7; modulo 5 the eleven and one single
        # element b0 of 7 in classes (4,2,2,2,2), the seven other elements in the class of b0
        n = 3 * 5 * 7; els = list(range(19)); rng.shuffle(els); T11 = els[:11]; T3 = els[11:14]; S = els[14:]; b0 = S[0]
        cls = rng.sample(range(7), 7); r7 = {}
        for x in T11: r7[x] = cls[0]
        for x in T3: r7[x] = cls[1]
        for j, x in enumerate(S): r7[x] = cls[2 + j]
        A12 = T11 + [b0]; rng.shuffle(A12); c5 = rng.sample(range(5), 5); r5 = {}; pos = 0
        for cc, sz in zip(c5, [4, 2, 2, 2, 2]):
            for x in A12[pos:pos + sz]: r5[x] = cc
            pos += sz
        for x in T3 + S[1:]: r5[x] = r5[b0]
        r3 = {t: 0 for t in range(19)}
        if rng.random() < 0.5:
            a, b = rng.sample(range(19), 2); r3[a] = 1; r3[b] = 2
        B = [lib19.crt([r3[t], r5[t], r7[t]], [3, 5, 7]) for t in range(19)]
        kindname = 'classes (11,3,1^5) of 7 with (4,2,2,2,2) of 5'
    elif r < 0.30:
        # two live levels of 7: modulo 7 the classes (7,2^6); modulo 49 the class of seven in seven classes and
        # (mostly) each pair in one class; modulo 5 mostly the seven in one class and each pair in one class
        n = 49 * 5 * rng.choice([1, 3]); els = list(range(19)); rng.shuffle(els); cls = rng.sample(range(7), 7)
        r49 = {}; r5 = {}
        for t in range(7): r49[els[t]] = cls[0] + 7 * t
        c5 = rng.randrange(5)
        for t in range(7): r5[els[t]] = c5 if rng.random() < 0.9 else rng.randrange(5)
        for j in range(6):
            a, b = els[7 + 2 * j], els[8 + 2 * j]; dg = rng.randrange(7)
            r49[a] = cls[j + 1] + 7 * dg; r49[b] = cls[j + 1] + 7 * (dg if rng.random() < 0.9 else rng.randrange(7))
            r5[a] = rng.randrange(5); r5[b] = r5[a] if rng.random() < 0.9 else rng.randrange(5)
        ms = [49, 5] + ([3] if n % 3 == 0 else [])
        B = [lib19.crt([r49[t], r5[t]] + ([rng.randrange(3)] if n % 3 == 0 else []), ms) for t in range(19)]
    elif r < 0.45:
        # 3-split (17,1,1); modulo 5 the eighteen elements D = B less u_2 in classes of even sizes (or at random);
        # modulo 7 classes of at least two elements (or at random); u_2 mostly in the class of u_1
        n = 3 * 5 * 7 * rng.choice([1, 11]); els = list(range(19)); rng.shuffle(els); u1, u2 = els[0], els[1]
        def comp(total, k, low, step):
            parts = [low] * k
            for _ in range((total - low * k) // step): parts[rng.randrange(k) if rng.random() < 0.5 else 0] += step
            return parts
        res = {3: {}, 5: {}, 7: {}, 11: {}}
        for t in range(19): res[3][t] = 1 if t == u1 else 2 if t == u2 else 0
        if rng.random() < 0.8:
            order = els[:1] + els[2:]; rng.shuffle(order); pos = 0; digs = rng.sample(range(5), 5)
            for dg, sz in zip(digs, comp(18, 5, 2, 2)):
                for x in order[pos:pos + sz]: res[5][x] = dg
                pos += sz
            res[5][u2] = res[5][u1] if rng.random() < 0.7 else rng.randrange(5)
        else:
            for t in range(19): res[5][t] = rng.randrange(5)
        if rng.random() < 0.6:
            order = els[:]; rng.shuffle(order); pos = 0; digs = rng.sample(range(7), 7)
            for dg, sz in zip(digs, comp(19, 7, 2, 1)):
                for x in order[pos:pos + sz]: res[7][x] = dg
                pos += sz
            if rng.random() < 0.5: res[7][u2] = res[7][u1]
        else:
            for t in range(19): res[7][t] = rng.randrange(7)
        for t in range(19): res[11][t] = rng.randrange(11) if rng.random() < 0.5 else 0
        ps = [p for p in (3, 5, 7, 11) if n % p == 0]
        B = [lib19.crt([res[p][t] for p in ps], ps) for t in range(19)]
    elif r < 0.75:
        n = rng.choice(MODS); B = ref17.random_tree_multiset(rng, 19, n, heavy_bias=rng.choice([0.3, 0.6, 0.9]))
    else:
        exps = {3: rng.choice([1, 2]), 5: rng.choice([1, 2]), 7: rng.choice([1, 1, 2]), 11: 1, 13: rng.choice([0, 1])}
        B, n = setm19.build(rng, exps, disjoint=rng.random() < 0.7)
        k = rng.choice([1, 1, 2, 3])          # spoil: some elements redrawn modulo one prime power
        for _ in range(k):
            p = rng.choice([3, 5, 7, 5, 7]); pe = p ** exps[p]; t = rng.randrange(19); u = rng.randrange(19)
            newr = B[u] % pe if rng.random() < 0.6 else rng.randrange(pe)
            B[t] = lib19.crt([newr, B[t] % (n // pe)], [pe, n // pe])
    m = 19; stat['all'] += 1; stat['kinds'][kindname] = stat['kinds'].get(kindname, 0) + 1
    exact = lib19.badset(B, n); cnt = 2 * int(exact.sum()); mx['cnt'] = max(mx['cnt'], cnt)
    assert cnt <= 65526, (B, n, cnt)
    pc = pieces(B, n)
    # Lemma B19
    nN = 2 * int(pc['N'].sum()); assert nN <= tab19.N19, (B, n); mx['N'] = max(mx['N'], nN)
    un = np.zeros(len(exact), bool)
    for q in pc['live']: un |= pc[q]
    assert (un == pc['N']).all(), ('N is not the union of the N_q', B, n)
    h5 = setm19.single_structure(B, n, 5) is not None; h7 = setm19.single_structure(B, n, 7) is not None
    stat['heavy5'] += h5; stat['heavy7'] += h7
    if pc['live'].get(5):
        n5 = 2 * int(pc[5].sum()); mx[5] = max(mx[5], n5)
        assert n5 <= (12870 if h5 else 10296), (B, n)
        if h5: assert n5 == 12870
        else: mx['not5_N5'] = max(mx['not5_N5'], n5)
        lev = [i for i, v in pc['pure5'].items() if v.any()]; assert len(lev) <= 1, ('two levels of 5', B, n)
        for i, v in pc['pure5'].items():
            key = struct5(pc['live'][5][i], m)
            assert 2 * int(v.sum()) <= (T5[key] if key is not None else 0), ('first tool', B, n, i)
    if pc['live'].get(7):
        n7 = 2 * int(pc[7].sum()); mx[7] = max(mx[7], n7); l = min(pc['live'][7])
        bound = min(tab19.T7_19[(s, R)] for s, R in pc['live'][7][l])
        assert n7 <= bound, ('second tool at 7', B, n, n7, bound)
        if any(1 not in s for s, R in pc['live'][7][l]): stat['nosingle7'] += 1
        if len(pc['live'][7]) > 1: stat['twolev7'] += 1
        deep = [c for c, v in pc['L7'].items() if c > l and v.any()]          # Lemma L7
        if deep:
            assert pc['live'][7][l] == [((7, 2, 2, 2, 2, 2, 2), 0)] and len(deep) == 1 and 2 * int(pc['L7'][deep[0]].sum()) <= 128, ('Lemma L7', B, n)
            stat['deep7'] += 1; mx['deep7'] = max(mx['deep7'], 2 * int(pc['L7'][deep[0]].sum()))
        if not h7: assert n7 <= 2796, (B, n); mx['not7_N7'] = max(mx['not7_N7'], n7)
        if h5 and h7: assert n7 == 3432, (B, n)
    for q in (11, 13, 17, 19):
        if pc['live'].get(q):
            nq = 2 * int(pc[q].sum()); mx[q] = max(mx[q], nq); (i, fulls), = pc['live'][q].items()
            tb = {11: tab19.T11_19, 13: tab19.T13_19, 17: tab19.T17_19, 19: tab19.T19_19}[q]
            assert nq <= min(tb[(s, R)] for s, R in fulls), ('second tool', q, B, n)
    # the 3-split
    fs = setm19.first_split(B, n, 3)
    split = (19,) if fs is None else tuple(len(c) for c in fs[1])
    stat['split'][split] = stat['split'].get(split, 0) + 1
    if split != (17, 1, 1):
        N, II, III = tab19.row(split)
        assert cnt <= N + II + III and 2 * int((exact & ~pc['N']).sum()) <= II + III, ('row', split, B, n)
        mx['cnt_not171'] = max(mx['cnt_not171'], cnt)
        continue
    # 3-split (17,1,1): Lemma D19 and Lemma C18
    stat['main171'] += 1
    j0, cl = fs; u1, u2 = cl[1][0], cl[2][0]
    X = np.zeros(len(exact), bool); X[lib19.bad_at(B, 3 ** j0)] = True; assert 2 * int(X.sum()) == 48620
    D = [B[t] for t in range(19) if t != u2]; pd = pieces(D, n); stat['D'] += 1
    AD = lib19.signs(18); F0 = AD.sum(axis=1) == 0
    assert not pd['live'].get(17) or not pd[17].any()
    d5 = 2 * int((pd[5] & ~F0).sum()) if pd['live'].get(5) else 0
    d7 = 2 * int((pd[7] & ~F0).sum()) if pd['live'].get(7) else 0
    d11 = 2 * int(pd[11].sum()) if pd['live'].get(11) else 0; d13 = 2 * int(pd[13].sum()) if pd['live'].get(13) else 0
    mx['Dq5'] = max(mx['Dq5'], d5); mx['Dq7'] = max(mx['Dq7'], d7); mx['Dq11'] = max(mx['Dq11'], d11); mx['Dq13'] = max(mx['Dq13'], d13)
    if pd['live'].get(5):
        for i, v in pd['pure5'].items():
            key = struct5(pd['live'][5][i], 18)
            assert 2 * int((v & ~F0).sum()) <= (T5D[key] if key is not None else 0), ('first tool, eighteen', B, n, i)
        nlev5 = sum(1 for v in pd['pure5'].values() if (v & ~F0).any())
        assert nlev5 <= 2, ('three levels of 5 for the eighteen', B, n)
        if nlev5 > 1: stat['pure_levels2'] += 1; mx['Dq5_two_levels'] = max(mx['Dq5_two_levels'], d5)
    assert d5 <= 2 * 512 and d11 <= 26 and d13 <= 8, (B, n)
    if pd['live'].get(7):
        l = min(pd['live'][7]); assert d7 <= min(tab19.T7_18[(s, R)] for s, R in pd['live'][7][l]) and d7 <= 254, ('eighteen at 7', B, n)
        if any(1 not in s for s, R in pd['live'][7][l]): stat['D_nosingle7'] += 1; mx['D7_nosingle'] = max(mx['D7_nosingle'], d7)
    if h5: assert d5 == 0, ('(E5)', B, n)
    nprime = 2 * int((pd['N'] & ~F0).sum())
    assert cnt <= 48620 + nN + nprime and 2 * int((exact & ~X & ~pc['N']).sum()) <= nprime, ('Lemma D19', B, n)
    if not h5: stat['not5'] += 1; assert cnt <= 64026, (B, n, cnt); mx['cnt_not5'] = max(mx['cnt_not5'], cnt)
    elif not h7: stat['h5not7'] += 1; assert cnt <= 64906, (B, n, cnt); mx['cnt_h5not7'] = max(mx['cnt_h5not7'], cnt)
print('seed %s, %d s: multisets of nineteen elements: %d; by 3-split: %s' % (sys.argv[1], int(time.time() - t0), stat['all'], sorted(stat['split'].items(), key=lambda kv: -kv[1])))
print('  heavy at 5: %d, heavy at 7: %d; 3-split (17,1,1): %d (not heavy at 5: %d; heavy at 5 and not at 7: %d); a full group of 7 without a single element at the first live level: %d; two live levels of 7: %d (a second level of 7 with signings: %d; asserted then: the first level is ((7,2^6); 0), one such level, at most 128 signings); two levels of 5 with signings outside sum 0 for the eighteen: %d' % (stat['heavy5'], stat['heavy7'], stat['main171'], stat['not5'], stat['h5not7'], stat['nosingle7'], stat['twolev7'], stat['deep7'], stat['pure_levels2']))
print('  added after the reports: kinds of multisets: %s; the eighteen with two levels of 5 with signings outside sum 0: %d (asserted: never three such levels, and all levels together <= 1024); the eighteen with a full group of 7 without a single element at the first live level: %d; asserted also, in place of the numbers of the next line: the eighteen at 7 <= 254; count <= 64026 if not heavy at 5, <= 64906 if heavy at 5 and not at 7' % (sorted(stat['kinds'].items()), stat['pure_levels2'], stat['D_nosingle7']))
print('  asserted in every one: count <= 65526; |N(B)| <= 16668 and N(B) = the union of the N_q(B); |N_5| <= 12870 (= 12870 if heavy at 5, <= 10296 if not), at most one level of 5 with a signing, each level <= the first tool; |N_7| <= the second tool at the first live level (<= 2796 if not heavy at 7; = 3432 if heavy at 5 and at 7); |N_q| <= the second tool for q = 11, 13, 17, 19; for a 3-split other than (17,1,1): count <= its row and |Bad outside N| <= II + III; for (17,1,1): |X| = 48620, |Bad| <= 48620 + |N(B)| + |N\'(D)|, |Bad outside X and N| <= |N\'(D)|, the eighteen elements D: at 5 <= 2048 outside sum 0 (each level <= the first tool; 0 if B is heavy at 5), at 7 <= the table and <= 330, at 11 <= 26, at 13 <= 8, nothing at 17; count <= 65126 if not heavy at 5, <= 64982 if heavy at 5 and not at 7')
print('  the largest met:', mx)
