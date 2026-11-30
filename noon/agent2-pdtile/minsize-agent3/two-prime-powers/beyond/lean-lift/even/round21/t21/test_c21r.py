"""Role T21.  Test of the crude lemmas (Lemma B21 with Lemma L21, Lemma D21, Lemma S21, the first three cases of
Theorem 1) on multisets of twenty-one elements: random trees at every prime of the modulus (generator below, my own),
multisets of the setting M with one structure spoiled, and families built for the structures that are new at
twenty-one (a second live level of 7 with signings; a full group (3^7); (2^7) beside (1^7); classes (13,3,1^5) of 7).
Exact sets of bad signings by lib21, divisor by divisor.  The functions live_levels, pieces, struct5 are those of the
nineteen-element text's test_c19r.py (copied, with lib21).  usage: test_c21.py SEED SECONDS"""
import sys, time, random
import numpy as np
import lib21, setm21, tab21
M = 21; TARGET = 248462
rng = random.Random(int(sys.argv[1])); SECS = float(sys.argv[2]); t0 = time.time()
MODS = [3 * 5 * 7 * 11 * 13, 9 * 5 * 7 * 11, 3 * 25 * 7 * 11, 3 * 5 * 49 * 11, 9 * 25 * 7, 3 * 25 * 49, 27 * 5 * 7, 3 * 125 * 7, 5 * 7 * 11 * 13, 25 * 49 * 11, 3 * 5 * 7 * 11 * 13 * 17, 3 * 5 * 7 * 13 * 17 * 19, 3 * 5 * 7 * 121, 3 * 5 * 7 * 169, 9 * 5 * 7 * 11 * 13, 3 * 25 * 7 * 13, 3 * 5 * 343, 3 * 625 * 7, 3 * 5 * 49 * 13, 9 * 5 * 7, 3 * 5 * 7, 9 * 5 * 7 * 19 * 17]
def live_levels(B, n, q):
    """dict level -> list of full groups as (sizes largest first, R)"""
    out = {}; m = len(B); a = lib21.factor(n).get(q, 0)
    for i in range(1, a + 1):
        fulls = []
        for g in lib21.classes(B, q ** (i - 1)).values():
            sub = {}
            for t in g: sub.setdefault(B[t] % q ** i, []).append(t)
            if len(sub) == q: fulls.append((tuple(sorted((len(c) for c in sub.values()), reverse=True)), m - len(g)))
        if fulls: out[i] = fulls
    return out
def pieces(B, n):
    """dict q -> boolean vector: N_q(B), the signings bad at some e > 1 prime to 3 with all levels live and largest
    prime q; 'pure5': dict level -> vector (bad at 5^i, i live); 'N': bad at some divisor prime to 3; 'L': dict
    (q, level) -> vector (bad at some such e with q the largest prime and that level of q)"""
    f = lib21.factor(n); A = lib21.signs(len(B)); Z = np.zeros(A.shape[0], bool)
    live = {q: live_levels(B, n, q) for q in f if q != 3}
    out = {'N': Z.copy(), 'pure5': {}, 'live': live, 'L': {}}
    for q in live: out[q] = Z.copy()
    n3 = n // 3 ** f.get(3, 0)
    for d in lib21.divisors(n3):
        ix = lib21.bad_at(B, d, A)
        if ix.size == 0: continue
        out['N'][ix] = True
        if d == 1: continue
        fd = lib21.factor(d)
        if live.get(7) and fd.get(7, 0) > min(live[7]) and fd[7] in live[7]: out.setdefault('deep7any', Z.copy())[ix] = True
        if all(e in live[q] for q, e in fd.items()):
            out[max(fd)][ix] = True
            if len(fd) == 1 and 5 in fd: v = Z.copy(); v[ix] = True; out['pure5'][fd[5]] = v
            out['L'].setdefault((max(fd), fd[max(fd)]), Z.copy())[ix] = True
    return out
T5 = {}
for (groups, R), v in tab21.T5.items(): T5[(tuple(sorted(groups)), R)] = v
def struct5(fulls, m):
    if any(len({r % 2 for r in s}) > 1 for s, R in fulls): return None
    return (tuple(sorted(s for s, R in fulls)), m - sum(sum(s) for s, R in fulls))
# ---------------------------------------------------------------- generators
def tree(rng, els, p, a, level=1, base=0, res=None, bias=0.5):
    """random residues modulo p^a for the elements els, level by level"""
    if res is None: res = {}
    if level > a:
        for x in els: res[x] = base
        return res
    k = len(els); r = rng.random(); els = list(els); rng.shuffle(els); digs = list(range(p)); rng.shuffle(digs); cls = {}
    if k == 1 or r < 0.25: cls[digs[0]] = els
    elif r < 0.25 + 0.35 * bias + 0.1:
        s = min(p - 1, k - 1) if rng.random() < 0.6 else rng.randint(1, min(p - 1, k - 1))     # single elements beside larger classes
        big = els[s:]; cut = len(big) if (rng.random() < 0.6 or len(big) < 4 or s + 2 > p) else rng.randint(2, len(big) - 2)
        j = 0
        for x in els[:s]: cls[digs[j]] = [x]; j += 1
        cls[digs[j]] = big[:cut]; j += 1
        if cut < len(big): cls[digs[j % p]] = cls.get(digs[j % p], []) + big[cut:]
    elif r < 0.8:
        nc = rng.randint(2, min(p, max(2, k // 2))); sizes = [2] * nc; left = k - 2 * nc                 # classes of at least two
        if left < 0: nc = max(1, k // 2); sizes = [2] * nc; left = k - 2 * nc
        for _ in range(left): sizes[rng.randrange(nc) if rng.random() < 0.6 else 0] += 1
        pos = 0
        for j, sz in enumerate(sizes): cls[digs[j]] = els[pos:pos + sz]; pos += sz
    else:
        for x in els: cls.setdefault(rng.randrange(p), []).append(x)
    for d, sub in cls.items(): tree(rng, sub, p, a, level + 1, base + d * p ** (level - 1), res, bias)
    return res
def random_tree_multiset(rng, m, n, bias):
    f = lib21.factor(n); mods = [p ** a for p, a in f.items()]; cols = [tree(rng, range(m), p, a, bias=bias) for p, a in f.items()]
    return [lib21.crt([c[t] for c in cols], mods) for t in range(m)]
def by_sizes(rng, els, sizes, p):
    digs = rng.sample(range(p), len(sizes)); r = {}; pos = 0
    for d, sz in zip(digs, sizes):
        for x in els[pos:pos + sz]: r[x] = d
        pos += sz
    return r
stat = {'all': 0, 'kinds': {}, 'split': {}, 'heavy5': 0, 'heavy7': 0, 'main': 0, 'not5': 0, 'h5not7': 0, 'deep7': 0, 'deep7pos': 0, 'second11': 0, 'pure_levels2': 0, 'D': 0}
mx = {'cnt': 0, 'N': 0, 5: 0, 7: 0, 11: 0, 13: 0, 17: 0, 19: 0, 'not5_N5': 0, 'not7_N7': 0, 'deep7': 0, 'cnt_other': 0, 'cnt_not5': 0, 'cnt_h5not7': 0, 'ND': 0, 'ND_heavy5': 0, 'slack_row': 10 ** 9, '3^7': 0, 'nosingle': 0}
CAP7 = dict(zip(tab21.FURTHER, (256, 384, 384, 256))); mx7 = {k: 0 for k in tab21.FURTHER}; mxout = 0; n_out = n_in = n_any = 0; nmod = {7: 0, 5: 0, 3: 0}
while time.time() - t0 < SECS:
    r = rng.random(); kindname = 'random trees'
    if r < 0.12:
        # a second live level of 7 with signings: the four structures of Lemma L21
        which = rng.choice(['(7,2^6);2', '(9,2^6);0', '(7,4,2^5);0', '(2^7);7']); kindname = 'second level of 7: ' + which
        n = 49 * rng.choice([1, 5, 5, 3, 15]); els = list(range(M)); rng.shuffle(els); cls = rng.sample(range(7), 7); r49 = {}; r5 = {}; c5 = rng.randrange(5)
        def pair(a, b, c7):
            dg = rng.randrange(7); r49[a] = c7 + 7 * dg; r49[b] = c7 + 7 * (dg if rng.random() < 0.92 else rng.randrange(7))
            r5[a] = rng.randrange(5); r5[b] = r5[a] if rng.random() < 0.92 else rng.randrange(5)
        def seven(xs, c7):
            for t, x in enumerate(xs): r49[x] = c7 + 7 * t; r5[x] = c5 if rng.random() < 0.95 else rng.randrange(5)
        if which == '(7,2^6);2':
            seven(els[:7], cls[0])
            for j in range(6): pair(els[7 + 2 * j], els[8 + 2 * j], cls[j + 1])
            # the two outside elements: another class modulo 7 is not possible (seven classes are taken): the group must be
            # at level 2 -- so level 1 is not live here; build it one level up: all residues multiplied by 7 is not
            # possible modulo 49; this family is therefore built modulo 343 below
            which = None
        if which is None:
            n = 343 * rng.choice([1, 5]); r343 = {}
            c0 = rng.sample(range(7), 2)                       # two classes modulo 7: the nineteen and the two
            for x in els[:19]: r343[x] = c0[0] + 7 * (r49[x] % 7) + 49 * (r49[x] // 7)
            dg = rng.randrange(49)
            for x in els[19:]: r343[x] = c0[1] + 7 * dg; r5[x] = rng.randrange(5)
            if rng.random() < 0.9: r5[els[20]] = r5[els[19]]
            ms = [343] + ([5] if n % 5 == 0 else [])
            B = [lib21.crt([r343[t]] + ([r5[t]] if n % 5 == 0 else []), ms) for t in range(M)]
        else:
            if which == '(9,2^6);0':
                seven(els[:7], cls[0])
                if rng.random() < 0.6:                       # (3,1^6) at level 2
                    for x in els[7:9]: r49[x] = r49[els[0]]; r5[x] = r5[els[0]] if rng.random() < 0.9 else rng.randrange(5)
                else: r49[els[7]] = r49[els[0]]; r49[els[8]] = r49[els[1]]; r5[els[7]] = r5[els[8]] = c5
                for j in range(6): pair(els[9 + 2 * j], els[10 + 2 * j], cls[j + 1])
            elif which == '(7,4,2^5);0':
                seven(els[:7], cls[0])
                pair(els[7], els[8], cls[1]); pair(els[9], els[10], cls[1])
                if rng.random() < 0.5:
                    for x in els[8:11]: r49[x] = r49[els[7]]; r5[x] = r5[els[7]]
                for j in range(5): pair(els[11 + 2 * j], els[12 + 2 * j], cls[j + 2])
            else:                                            # (2^7);7 : needs level 1 not full for the seven: modulo 343
                n = 343 * rng.choice([1, 5]); r343 = {}; c0 = rng.sample(range(7), 2)
                for j in range(7):
                    a, b = els[2 * j], els[2 * j + 1]; dg = rng.randrange(7)
                    r343[a] = c0[0] + 7 * cls[j] + 49 * dg; r343[b] = c0[0] + 7 * cls[j] + 49 * (dg if rng.random() < 0.92 else rng.randrange(7))
                    r5[a] = rng.randrange(5); r5[b] = r5[a] if rng.random() < 0.92 else rng.randrange(5)
                d1 = rng.randrange(7)
                for t, x in enumerate(els[14:]): r343[x] = c0[1] + 7 * d1 + 49 * t; r5[x] = c5 if rng.random() < 0.95 else rng.randrange(5)
                r49 = None
            if r49 is not None:
                ps = [49] + [p for p in (5, 3) if n % p == 0]
                B = [lib21.crt([r49[t]] + [r5[t] if p == 5 else rng.randrange(3) for p in ps[1:]], ps) for t in range(M)]
            else:
                ms = [343] + ([5] if n % 5 == 0 else [])
                B = [lib21.crt([r343[t]] + ([r5[t]] if n % 5 == 0 else []), ms) for t in range(M)]
    elif r < 0.20:
        # full groups of 7 without a single element: (3^7), (4,3^5,2), (5,4,4,2^4), (2^7) beside (1^7) (modulo 49)
        which = rng.choice(['3^7', '3^7', '(4,3^5,2)', '(5,4,4,2^4)', '(2^7)+(1^7)', '(6,5,2^5)']); kindname = 'no single element at 7: ' + which
        els = list(range(M)); rng.shuffle(els)
        if which == '(2^7)+(1^7)':
            n = 49 * rng.choice([1, 5, 3]); c0 = rng.sample(range(7), 2); r49 = {}
            for j in range(7): r49[els[2 * j]] = r49[els[2 * j + 1]] = c0[0] + 7 * j
            for t, x in enumerate(els[14:]): r49[x] = c0[1] + 7 * t
            ps = [49] + [p for p in (5, 3) if n % p == 0]
            B = [lib21.crt([r49[t]] + [(0 if rng.random() < 0.8 else rng.randrange(p)) for p in ps[1:]], ps) for t in range(M)]
        else:
            sizes = {'3^7': [3] * 7, '(4,3^5,2)': [4, 3, 3, 3, 3, 3, 2], '(5,4,4,2^4)': [5, 4, 4, 2, 2, 2, 2], '(6,5,2^5)': [6, 5, 2, 2, 2, 2, 2]}[which]
            n = 7 * rng.choice([1, 5, 15, 3]); r7 = by_sizes(rng, els, sizes, 7); ps = [7] + [p for p in (5, 3) if n % p == 0]
            r5 = {t: (r7[t] % 5 if rng.random() < 0.5 else 0) if rng.random() < 0.85 else rng.randrange(5) for t in range(M)}
            B = [lib21.crt([r7[t]] + [r5[t] if p == 5 else (0 if rng.random() < 0.7 else rng.randrange(3)) for p in ps[1:]], ps) for t in range(M)]
    elif r < 0.32:
        # 3-split (19,1,1), heavy at 5 or not, classes (13,3,1^5) or others modulo 7
        kindname = '3-split (19,1,1), the structures of 5 and 7 varied'
        n = 3 * 5 * 7 * rng.choice([1, 11, 13, 11 * 13]); els = list(range(M)); rng.shuffle(els); res = {}
        res[3] = {t: 0 for t in range(M)}; res[3][els[0]] = 1; res[3][els[1]] = 2
        o5 = list(range(M)); rng.shuffle(o5); res[5] = by_sizes(rng, o5, rng.choice([[17, 1, 1, 1, 1], [17, 1, 1, 1, 1], [15, 3, 1, 1, 1], [13, 5, 1, 1, 1], [16, 2, 1, 1, 1], [4, 4, 4, 4, 5], [6, 4, 4, 4, 3]]), 5)
        o7 = list(range(M)); rng.shuffle(o7); res[7] = by_sizes(rng, o7, rng.choice([[13, 3, 1, 1, 1, 1, 1], [13, 3, 1, 1, 1, 1, 1], [15, 1, 1, 1, 1, 1, 1], [11, 5, 1, 1, 1, 1, 1], [14, 2, 1, 1, 1, 1, 1], [5, 4, 4, 2, 2, 2, 2]]), 7)
        for q in (11, 13):
            oq = list(range(M)); rng.shuffle(oq); res[q] = by_sizes(rng, oq, [M + 1 - q] + [1] * (q - 1), q) if rng.random() < 0.6 else {t: rng.randrange(q) for t in range(M)}
        ps = [p for p in (3, 5, 7, 11, 13) if n % p == 0]
        B = [lib21.crt([res[p][t] for p in ps], ps) for t in range(M)]
    elif r < 0.72:
        n = rng.choice(MODS); B = random_tree_multiset(rng, M, n, rng.choice([0.3, 0.6, 0.9]))
    else:
        kindname = 'setting M with one structure spoiled'
        exps = {3: rng.choice([1, 2]), 5: rng.choice([1, 2]), 7: rng.choice([1, 1, 2]), 11: 1, 13: rng.choice([0, 1])}
        B, n = setm21.build(rng, exps, disjoint=rng.random() < 0.7, m=M)
        for _ in range(rng.choice([1, 1, 2, 3])):
            p = rng.choice([3, 5, 7, 5, 7]); pe = p ** exps[p]; t = rng.randrange(M); u = rng.randrange(M)
            newr = B[u] % pe if rng.random() < 0.6 else rng.randrange(pe)
            B[t] = lib21.crt([newr, B[t] % (n // pe)], [pe, n // pe])
    stat['all'] += 1; stat['kinds'][kindname] = stat['kinds'].get(kindname, 0) + 1
    exact = lib21.badset(B, n); cnt = 2 * int(exact.sum()); mx['cnt'] = max(mx['cnt'], cnt)
    assert cnt <= TARGET, (B, n, cnt)
    pc = pieces(B, n); live = pc['live']; A = lib21.signs(M)
    # Lemma B21: N(B) is the union of the N_q(B); the bounds prime by prime
    un = np.zeros(A.shape[0], bool)
    for q in live: un |= pc[q]
    assert (un == pc['N']).all(), ('N is the union of the N_q', B, n)
    sz = {q: 2 * int(pc[q].sum()) for q in live}; nN = 2 * int(pc['N'].sum()); mx['N'] = max(mx['N'], nN)
    assert nN <= tab21.N21, (B, n)
    for q in sz: mx[q] = max(mx.get(q, 0), sz[q])
    heavy5 = any(fl == [((17, 1, 1, 1, 1), 0)] for fl in live.get(5, {}).values())
    heavy7 = any(fl == [((15, 1, 1, 1, 1, 1, 1), 0)] for fl in live.get(7, {}).values())
    stat['heavy5'] += heavy5; stat['heavy7'] += heavy7
    if 5 in live:
        nonempty = [i for i, v in pc['pure5'].items() if v.any()]
        assert len(nonempty) <= 1, ('one level of 5', B, n)
        for i, v in pc['pure5'].items():
            key = struct5(live[5][i], M)
            assert 2 * int(v.sum()) <= (T5[key] if key is not None else 0), ('first tool', B, n, i)
        assert sz[5] <= 48620 and (heavy5 or sz[5] <= 38610) and (not heavy5 or sz[5] == 48620), ('(B5)', B, n, sz[5])
        if not heavy5: mx['not5_N5'] = max(mx['not5_N5'], sz[5])
    if live.get(7):
        l = min(live[7]); firstv = pc['L'].get((7, l)); nfirst = 2 * int(firstv.sum()) if firstv is not None else 0
        for key in live[7][l]:
            assert nfirst <= tab21.T7_first[key], ('second tool at 7', B, n, key, nfirst)
            if key[0] == (3,) * 7: mx['3^7'] = max(mx['3^7'], nfirst)
            if 1 not in key[0]: mx['nosingle'] = max(mx['nosingle'], nfirst)
        deep = np.zeros(A.shape[0], bool)
        for (q, lv), v in pc['L'].items():
            if q == 7 and lv > l: deep |= v
        nd = 2 * int(deep.sum())
        if len(live[7]) > 1: stat['deep7'] += 1
        if nd:
            stat['deep7pos'] += 1; mx['deep7'] = max(mx['deep7'], nd)
            assert nd <= 384 and len(live[7][l]) == 1 and live[7][l][0] in tab21.FURTHER, ('Lemma L21', B, n, nd, live[7][l])
        dany = pc.get('deep7any'); nda = 2 * int(dany.sum()) if dany is not None else 0
        if nda:
            key7 = live[7][l][0]; assert len(live[7][l]) == 1 and key7 in CAP7 and nda <= CAP7[key7], ('Lemma L21, any cofactor prime to 3', B, n, nda, key7)
            mx7[key7] = max(mx7[key7], nda); n_any += 1
        assert sz[7] <= 13006 and (heavy7 or sz[7] <= 10398), ('(B7)', B, n, sz[7])
        if not heavy7: mx['not7_N7'] = max(mx['not7_N7'], sz[7])
    for q, T, cap in ((11, tab21.T11, 932), (13, tab21.T13, 254), (17, tab21.T17, 20), (19, tab21.T19, 6)):
        if live.get(q):
            l = min(live[q]); assert sz[q] <= cap, (q, B, n)
            for key in live[q][l]: assert sz[q] <= T[key], ('second tool', q, B, n, key, sz[q])
            for (qq, lv), v in pc['L'].items():
                if qq == q and lv > l: assert not v.any(), ('a second level of a prime >= 11', q, B, n)
            if len(live[q]) > 1: stat['second11'] += 1
    # the 3-split
    f = lib21.factor(n); split = (M,); j0 = None
    for j in range(1, f.get(3, 0) + 1):
        s3 = lib21.sizes(B, 3 ** j)
        if len(s3) > 1: split = s3; j0 = j; break
    stat['split'][split] = stat['split'].get(split, 0) + 1
    if split == (19, 1, 1) and heavy5 and heavy7: assert cnt >= 246246, ('the setting M', B, n, cnt); n_in += 1
    else: assert cnt <= 246038, ('outside the setting M', B, n, cnt); mxout = max(mxout, cnt); n_out += 1
    if n % 7: assert cnt <= 246038; nmod[7] += 1
    if n % 5: assert cnt <= 245886; nmod[5] += 1
    if n % 3: assert cnt <= 62838; nmod[3] += 1
    if split != (19, 1, 1):
        N, II, III = tab21.row(split); assert cnt <= N + II + III, ('Lemma S21', split, B, n, cnt)
        mx['cnt_other'] = max(mx['cnt_other'], cnt); mx['slack_row'] = min(mx['slack_row'], N + II + III - cnt)
    else:
        stat['main'] += 1
        cl = lib21.classes(B, 3 ** j0); C = max(cl.values(), key=len); us = [c[0] for c in cl.values() if len(c) == 1]
        X = lib21.bad_at(B, 3 ** j0, A); assert 2 * X.size == 184756, ('X', B, n)
        Dm = [B[t] for t in C] + [B[us[0]]]; pd = pieces(Dm, n); AD = lib21.signs(20); F0 = AD.sum(axis=1) == 0
        ND = 2 * int((pd['N'] & ~F0).sum()); stat['D'] += 1; mx['ND'] = max(mx['ND'], ND)
        assert ND <= 2178, ('Lemma N20 (quoted)', B, n, ND)
        assert cnt <= 184756 + nN + ND, ('Lemma D21', B, n, cnt)
        if heavy5:
            assert 5 not in pd['live'] or not pd[5].any(), ('(E5)', B, n)
            assert ND <= 1052, ('heavy at 5: N\'(D)', B, n, ND); mx['ND_heavy5'] = max(mx['ND_heavy5'], ND)
        if not heavy5: assert cnt <= 239762, ('Theorem 1, second case', B, n, cnt); stat['not5'] += 1; mx['cnt_not5'] = max(mx['cnt_not5'], cnt)
        elif not heavy7: assert cnt <= 246038, ('Theorem 1, third case', B, n, cnt); stat['h5not7'] += 1; mx['cnt_h5not7'] = max(mx['cnt_h5not7'], cnt)
print('seed %s, %d s: multisets of twenty-one elements: %d; by family: %s' % (sys.argv[1], int(time.time() - t0), stat['all'], sorted(stat['kinds'].items())))
print('  by 3-split: %d different; (19,1,1): %d (not heavy at 5: %d; heavy at 5 and not at 7: %d); heavy at 5: %d, heavy at 7: %d' % (len(stat['split']), stat['main'], stat['not5'], stat['h5not7'], stat['heavy5'], stat['heavy7']))
print('  asserted in every one: count <= 248462; N(B) = the union of the N_q(B); |N(B)| <= 62838; at most one level of 5 with signings, each level within the number of its structure (first tool); |N_5| <= 48620, <= 38610 when not heavy at 5, = 48620 when heavy; the first live level of 7 within the number of each of its full groups (second tool; without a single element: the rule); further levels of 7: at most 384 in all and only in the four structures (Lemma L21); |N_7| <= 13006, <= 10398 when not heavy at 7; |N_11| <= 932, |N_13| <= 254, |N_17| <= 20, |N_19| <= 6, each within the number of its structure; no signing at a second live level of a prime >= 11')
print('  asserted: 3-split other than (19,1,1): count <= the row of Lemma S21; (19,1,1): |X| = 184756, count <= 184756 + |N(B)| + |N\'(D)| (Lemma D21, with the exact sets), |N\'(D)| <= 2178, and when B is heavy at 5: N_5(D) empty and |N\'(D)| <= 1052; not heavy at 5: count <= 239762; heavy at 5, not at 7: count <= 246038')
print('  largest met: count %d; |N| %d; |N_q| %s; not heavy at 5: |N_5| %d; not heavy at 7: |N_7| %d; further levels of 7: live %d times, with signings %d times, at most %d signings; a second live level of a prime >= 11: %d times' % (mx['cnt'], mx['N'], {q: mx[q] for q in (5, 7, 11, 13, 17, 19)}, mx['not5_N5'], mx['not7_N7'], stat['deep7'], stat['deep7pos'], mx['deep7'], stat['second11']))
print('  first level of 7 with a full group (3^7): at most %d met (rule: 4376); with a full group without a single element: at most %d met' % (mx['3^7'], mx['nosingle']))
print('  other 3-splits: largest count %d, least distance to its row %d; (19,1,1) not heavy at 5: largest count %d; heavy at 5, not at 7: largest count %d; |N\'(D)| at most %d met (B heavy at 5: %d)' % (mx['cnt_other'], mx['slack_row'], mx['cnt_not5'], mx['cnt_h5not7'], mx['ND'], mx['ND_heavy5']))
print('  3-splits met:', sorted(stat['split'].items(), key=lambda kv: -kv[1])[:60])
print("  added after the referees' reports, asserted in every one: further levels of 7 with ANY cofactor prime to 3: signings only in the four structures of Lemma L21 and at most 256, 384, 384, 256 there (with signings: %d times; largest met by structure: %s); outside the setting M: count <= 246038 (%d multisets, largest %d); in it: count >= 246246 (%d); modulus prime to 7: count <= 246038 (%d multisets), prime to 5: <= 245886 (%d), prime to 3: <= 62838 (%d)" % (n_any, [(k, mx7[k]) for k in tab21.FURTHER], n_out, mxout, n_in, nmod[7], nmod[5], nmod[3]))
