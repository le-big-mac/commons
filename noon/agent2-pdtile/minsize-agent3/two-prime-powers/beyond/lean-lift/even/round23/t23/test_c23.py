"""Role T23.  Test of the crude lemmas (Lemma B23 with Lemma L23 and Rule R7; Lemma D23; Lemma S23; the first three
cases of Theorem 1) on multisets of twenty-three elements.  Exact sets of bad signings by lib23, divisor by divisor.
usage: test_c23.py SEED SECONDS.   The functions live_levels and the plan of pieces are the twenty-one-element text's
(test_c21.py); the generator of random trees is that text's (trees23.py); the families and the assertions are this text's.
ASSERTED for every multiset:  N(B) = the union of the N_q(B);  at most one level of 5 has pure signings, |N_5| <= the
table value of that level's structure, = 184756 if heavy at 5 and <= 145860 if not;  the level of 7: first live level
<= the table value of its structure, the further levels together <= further7 of it (and none if the first live level
has a single element or two full groups), |N_7| <= 51032, <= 39018 if not heavy at 7;  11: only the first live level
has signings, <= the table value;  13, 17, 19, 23 <= the table value;  |N(B)| <= 240278;
3-split (21,1,1):  |Bad| <= 705432 + |N(B)| + |N'(D)| with the exact N'(D) of the twenty-two elements D (Lemma D23),
and the case bounds 906814 + |N'(D)| (not heavy at 5), 933696 + |N'(D)| (heavy at 5, not at 7);
any other 3-split: |Bad| <= the row of Lemma S23, and |Bad| - |N(B)| <= its II + III."""
import sys, time, random
import numpy as np
import lib23, tab23, tab22, trees23, build23, desc23
M = 23
rng = random.Random(int(sys.argv[1])); SECS = float(sys.argv[2]); t0 = time.time()
MODS = [3 * 5 * 7 * 11 * 13, 9 * 5 * 7 * 11, 3 * 25 * 7 * 11, 3 * 5 * 49 * 11, 9 * 25 * 7, 3 * 25 * 49, 27 * 5 * 7, 3 * 125 * 7, 5 * 7 * 11 * 13, 25 * 49 * 11, 3 * 5 * 7 * 11 * 17, 3 * 5 * 7 * 13 * 19, 3 * 5 * 7 * 121, 3 * 5 * 7 * 169, 3 * 25 * 7 * 13, 3 * 5 * 343, 3 * 5 * 49 * 13, 9 * 5 * 7, 3 * 5 * 7, 3 * 5 * 7 * 23, 3 * 5 * 49, 3 * 25 * 49]
def live_levels(B, n, q):
    out = {}; m = len(B); a = lib23.factor(n).get(q, 0)
    for i in range(1, a + 1):
        fulls = []
        for g in lib23.classes(B, q ** (i - 1)).values():
            sub = {}
            for t in g: sub.setdefault(B[t] % q ** i, []).append(t)
            if len(sub) == q: fulls.append((tuple(sorted((len(c) for c in sub.values()), reverse=True)), m - len(g)))
        if fulls: out[i] = fulls
    return out
def pieces(B, n):
    f = lib23.factor(n); A = lib23.signs(len(B)); Z = np.zeros(A.shape[0], bool)
    live = {q: live_levels(B, n, q) for q in f if q != 3}
    out = {'N': Z.copy(), 'pure5': {}, 'live': live, 'L': {}, 'bad': Z.copy()}
    for q in live: out[q] = Z.copy()
    for d in lib23.divisors(n):
        ix = lib23.bad_at(B, d, A)
        if ix.size == 0: continue
        out['bad'][ix] = True
        if d % 3 == 0: continue
        out['N'][ix] = True
        if d == 1: continue
        fd = lib23.factor(d)
        if all(e in live[q] for q, e in fd.items()):
            out[max(fd)][ix] = True
            if len(fd) == 1 and 5 in fd: v = Z.copy(); v[ix] = True; out['pure5'][fd[5]] = v
            out['L'].setdefault((max(fd), fd[max(fd)]), Z.copy())[ix] = True
    return out
def nprime(D, n):
    """|N'(D)|: the signings of D, not of sum 0, bad at some divisor > 1 of n prime to 3"""
    A = lib23.signs(len(D)); v = np.zeros(A.shape[0], bool); n3 = n
    while n3 % 3 == 0: n3 //= 3
    for d in lib23.divisors(n3):
        if d == 1: continue
        ix = lib23.bad_at(D, d, A)
        if ix.size: v[ix] = True
    v &= A.sum(axis=1, dtype=np.int16) != 0
    return 2 * int(v.sum())
T5 = {}
for (groups, R), v in tab23.T5.items(): T5[(tuple(sorted(groups)), R)] = v
def struct5(fulls, m):
    if any(len({r % 2 for r in s}) > 1 for s, R in fulls): return None
    return (tuple(sorted(s for s, R in fulls)), m - sum(sum(s) for s, R in fulls))
def by_sizes(rng, els, sizes, p):
    digs = rng.sample(range(p), len(sizes)); r = {}; pos = 0
    for d, sz in zip(digs, sizes):
        for x in els[pos:pos + sz]: r[x] = d
        pos += sz
    return r
NOSINGLE = [(3,) * 7, (4,) + (3,) * 6, (5,) + (3,) * 6, (4, 4) + (3,) * 5, (5, 4, 4, 4, 2, 2, 2), (4, 4, 4, 4, 3, 2, 2), (11,) + (2,) * 6, (7, 6) + (2,) * 5, (9, 4) + (2,) * 5, (7, 4, 4, 2, 2, 2, 2), (9,) + (2,) * 6, (7,) + (2,) * 6, (8, 5) + (2,) * 5, (6, 5, 4, 2, 2, 2, 2)]
stat = {}; mx = {}
def bump(d, k, v=1): d[k] = d.get(k, 0) + v
def top(k, v): mx[k] = max(mx.get(k, 0), v)
done = 0
while time.time() - t0 < SECS:
    r = rng.random()
    if r < 0.12:
        kind = 'random trees'; n = rng.choice(MODS); B = trees23.random_tree_multiset(rng, M, n, rng.random())
    elif r < 0.12 + 0.30:
        # (second version) 3-split (21,1,1) and heavy at 5 imposed, random trees at 7 (up to 343) and at one further prime: Lemma C22
        kind = "(21,1,1), heavy at 5, trees elsewhere"; n = rng.choice([3 * 5 * 343, 3 * 5 * 49, 3 * 5 * 49 * 11, 3 * 5 * 7 * 11, 3 * 5 * 7 * 13, 3 * 5 * 49 * 13, 3 * 25 * 49])
        f = lib23.factor(n); S3 = set(rng.sample(range(M), 2)); S5 = set(rng.sample(range(M), 4)); cols = []; mods = []
        for p, a in f.items():
            mods.append(p ** a)
            if p == 3: cols.append(build23.digits_single(rng, M, 3, a, S3, rng.randint(1, a)))
            elif p == 5: cols.append(build23.digits_single(rng, M, 5, a, S5, rng.randint(1, a)))
            else:
                t = trees23.tree(rng, range(M), p, a, bias=rng.random()); cols.append([t[x] for x in range(M)])
        B = [lib23.crt([c[t] for c in cols], mods) for t in range(M)]
    elif r < 0.50:
        # 3-split (21,1,1) imposed, random trees at the other primes
        kind = '(21,1,1), random trees elsewhere'; n = rng.choice([3 * 5 * 7 * 11, 3 * 25 * 7, 3 * 5 * 49, 3 * 5 * 7 * 13, 9 * 5 * 7, 3 * 5 * 7, 3 * 25 * 49, 3 * 5 * 7 * 11 * 13])
        f = lib23.factor(n); S3 = set(rng.sample(range(M), 2)); cols = []; mods = []
        for p, a in f.items():
            mods.append(p ** a)
            if p == 3: cols.append(build23.digits_single(rng, M, 3, a, S3, rng.randint(1, a)))
            else:
                t = trees23.tree(rng, range(M), p, a, bias=rng.random()); cols.append([t[x] for x in range(M)])
        B = [lib23.crt([c[t] for c in cols], mods) for t in range(M)]
    elif r < 0.72:
        # the setting M with the structure at 5 or at 7 spoiled (one or two elements moved)
        kind = 'setting M spoiled at 5 or 7'; exps = {3: 1, 5: 1, 7: 1}
        for q in rng.sample([11, 13, 17, 19], rng.choice([1, 1, 2])): exps[q] = 1
        B, n = build23.build(rng, exps, disjoint=rng.random() < 0.8)
        p = rng.choice([5, 7]); rest = n // p; k = rng.choice([1, 1, 2]); moved = rng.sample(range(M), k); tgt = rng.randrange(p)
        B = [lib23.crt([b % rest, (tgt if (t in moved) else b % p)], [rest, p]) for t, b in enumerate(B)]
    else:
        # a full group of 7 without a single element, at level 1 or 2, with a second level inside its largest class
        kind = 'level of 7 without a single element'; s = rng.choice(NOSINGLE); els = list(range(M)); rng.shuffle(els)
        e7 = 2; n7 = 49; cls = by_sizes(rng, els, list(s) + ([M - sum(s)] if sum(s) < M and rng.random() < 0.0 else []), 7)
        r49 = {}
        inside = els[:s[0]]; sub = rng.random() < 0.7 and s[0] >= 7
        dg = {c: rng.randrange(7) for c in range(7)}      # (second version) the elements of a class share the second digit, so that a further level can carry signings
        for x in els:
            if x in cls: r49[x] = cls[x] + 7 * (dg[cls[x]] if rng.random() < 0.95 else rng.randrange(7))
        outside = [x for x in els if x not in cls]
        if sub:      # the largest class: a full group at level 2 (singles first), the rest of it paired
            allzero = rng.random() < 0.6
            for t, x in enumerate(inside): r49[x] = cls[x] + 7 * (t if t < 7 else (0 if allzero else rng.choice([0, 0, 1, 7 - 1])))
        else:        # equal second digits inside each class: level 2 not live
            for x in els:
                if x in cls: r49[x] = cls[x]
        # the elements outside the group cannot lie at level 1 of 7 (seven classes are taken): put all into the classes
        for x in outside: r49[x] = r49[els[0]]
        p5 = rng.choice([5, 5, 25]); t5 = trees23.tree(rng, range(M), 5, 1 if p5 == 5 else 2, bias=rng.random())
        if rng.random() < 0.6:
            c = rng.randrange(p5)
            for x in range(M):
                if rng.random() < 0.97: t5[x] = c
        three = rng.choice([1, 3]); mods = [49, p5] + ([3] if three == 3 else [])
        cols = [[r49[x] for x in range(M)], [t5[x] for x in range(M)]] + ([[rng.choice([0, 0, 0, 1, 2]) for x in range(M)]] if three == 3 else [])
        n = 49 * p5 * three; B = [lib23.crt([c[t] for c in cols], mods) for t in range(M)]
    pc = pieces(B, n); cnt = 2 * int(pc['bad'].sum()); f = lib23.factor(n); live = pc['live']
    # N(B) = the union of the N_q
    u = np.zeros_like(pc['N'])
    for q in live: u |= pc[q]
    assert np.array_equal(u, pc['N']), ('N', B, n)
    NB = 2 * int(pc['N'].sum()); assert NB <= tab23.N23; top('N', NB)
    # the prime 5
    heavy5 = heavy7 = False
    if 5 in live:
        nz = [i for i, v in pc['pure5'].items() if v.any()]
        assert len(nz) <= 1, ('two levels of 5', B, n)
        n5 = 2 * int(pc[5].sum()); top(5, n5)
        for i in nz:
            st5 = struct5(live[5][i], M); assert st5 is not None, ('parity', B, n)
            assert 2 * int(pc['pure5'][i].sum()) <= T5[st5], ('T5', B, n)
        heavy5 = any(fl == [((19, 1, 1, 1, 1), 0)] for fl in live[5].values())
        if heavy5: assert n5 == 184756, ('heavy5', B, n)
        else: assert n5 <= 145860, ('not heavy 5', B, n); top('N5, not heavy', n5)
    # the prime 7
    if 7 in live and live[7]:
        lv = sorted(live[7]); l = lv[0]; fulls = live[7][l]
        first = 2 * int(pc['L'][(7, l)].sum()) if (7, l) in pc['L'] else 0
        assert first <= min(tab23.T7_first[g] for g in fulls), ('T7 first', B, n, first, fulls)
        deep = np.zeros_like(pc['N'])
        for l2 in lv[1:]:
            if (7, l2) in pc['L']: deep |= pc['L'][(7, l2)]
        dz = 2 * int(deep.sum())
        if len(fulls) > 1 or 1 in fulls[0][0]: assert dz == 0, ('deep with single', B, n)
        else:
            assert dz <= tab23.further7(*fulls[0]), ('further7', B, n, dz, fulls)
            if dz: bump(stat, 'further level of 7 with signings'); top('further level of 7', dz); top('further7 ' + str(fulls[0]), dz)
            if 1 not in fulls[0][0]: bump(stat, 'first live level of 7 without a single element'); top('7 without single, first level', first)
            if first and 1 not in fulls[0][0]: top('first ' + str(fulls[0]), first)
        n7 = 2 * int(pc[7].sum()); assert n7 <= 51032; top(7, n7)
        heavy7 = fulls == [((17, 1, 1, 1, 1, 1, 1), 0)]
        if not heavy7: assert n7 <= 39018, ('not heavy 7', B, n); top('N7, not heavy', n7)
    for q in (11, 13, 17, 19, 23):
        if q in live and live[q]:
            lv = sorted(live[q]); l = lv[0]; fulls = live[q][l]; tq = {11: tab23.T11, 13: tab23.T13, 17: tab23.T17, 19: tab23.T19, 23: tab23.T23}[q]
            nq = 2 * int(pc[q].sum()); first = 2 * int(pc['L'][(q, l)].sum()) if (q, l) in pc['L'] else 0
            assert nq == first, ('deep level', q, B, n)
            assert nq <= min(tq[g] for g in fulls), ('T', q, B, n); top(q, nq)
    # the 3-split
    fs = desc23.first_split(B, n, 3); split = tuple(len(c) for c in fs[1]) if fs else (M,)
    bump(stat, kind); top('count', cnt)
    if split == (21, 1, 1):
        C = fs[1][0]; u1 = fs[1][1][0]; D = [B[t] for t in C] + [B[u1]]
        nd = nprime(D, n); top("N'(D)", nd)
        assert cnt <= 705432 + NB + nd, ('D23', B, n)
        if heavy5:                                   # Lemma C22 (second version of this test)
            assert nd <= tab22.C22 == 5400, ('C22', B, n, nd); bump(stat, 'Lemma C22 asserted'); top("N'(D), heavy at 5", nd)
        if 5 not in live or not live[5]:             # case (B0)
            assert nd <= 1968 and cnt <= 762922, ('B0', B, n, nd, cnt); bump(stat, 'case (B0) asserted'); top("N'(D), 5 without a live level", nd)
        inM = heavy5 and heavy7
        if not heavy5: assert cnt <= 906814 + nd; bump(stat, '(21,1,1), not heavy at 5'); top('count, (21,1,1) not heavy at 5', cnt)
        elif not heavy7: assert cnt <= 933696 + nd; bump(stat, '(21,1,1), heavy at 5, not at 7'); top('count, heavy at 5, not at 7', cnt); top("N'(D), heavy at 5, not at 7", nd)
        else: bump(stat, 'setting M'); assert cnt <= 947100
    else:
        N, II, III = tab23.row(split) if len(split) <= 3 else (tab23.N23, 0, 0)
        assert len(split) <= 3
        assert cnt <= N + II + III and cnt - NB <= II + III, ('row', split, B, n, cnt, NB)
        bump(stat, 'other 3-split'); top('count, other 3-split', cnt)
    done += 1
    if done % 5 == 0: print(done, 'multisets; %.0f s' % (time.time() - t0), flush=True)
print('DONE: %d multisets, no failure; seconds %.0f' % (done, time.time() - t0))
print('by kind and case:', sorted(stat.items()))
print('the largest numbers seen:', sorted(mx.items(), key=str))
