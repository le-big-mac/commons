"""Role T23, after the referees' reports: exact counts (lib23, all divisors) for the statements added after the reports.
usage: test_add23.py SEED SECONDS KIND
 lev7 (added in the second version): any twenty-two elements on a power of 7, classes of even size; ASSERTED: at most one level
       of 7 has signings outside "sum 0" bad at its pure power, and they number at most 512.
 one7: (21,1,1) at 3; heavy at 5, or 5 not in the modulus; trees at 7 up to 343 or 2401 built so that pure powers of 7
       carry signings of nonzero sum (classes of even size, full groups with sizes of one parity).  For BOTH sets
       D = C + {u_1} and D = C + {u_2}, ASSERTED: at most one level of 7 has signings of D outside "sum 0" bad at its pure
       power; |Bad| <= 705432 + |N(B)| + |N'(D)| (Lemma D23 for either single element); heavy at 5: |N'(D)| <= 4376;
       5 without a live level: |N'(D)| <= 944 and |Bad| <= 761898.
 x:    the situations (e1), (e2) with S_5 and S_7 placed by plan.  ASSERTED: the two signings of X_13 lie in W exactly
       when the condition of Remark X holds; they lie in no set F_q of any prime (the union Z of desc23).
 s0:   11 with (3,2^10), S_3 in the class of three, modulus with 121, no class splitting at level 2.  ASSERTED: the
       signings bad at 121 * 3 are exactly the 2048 signings "the class of three has one sign, each class of two has two".
 e3 (added in the second version): pairwise disjoint, 11 at ((13,1^10); 0) with S_3, S_5, S_7 in T_11, 13 at ((11,1^12); 0)
       without S_3 and S_5 both in T_13, 17 and 19 at their largest structures.  ASSERTED: at most 947054.
 pi:   built multisets with (iv) and the conditions of (v) to (viii) at a random set of the primes 11, 13, 17, 19, with
       or without 23.  ASSERTED: the exact count equals the formula of Proposition 3'.
 d:    the setting M with S_5 and S_7 sharing one element (S_3 apart), large structures.  ASSERTED: at most 943676."""
import sys, time, random
from math import comb
import numpy as np
import lib23, desc23, build23, trees23
seed, SECS, kind = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
rng = random.Random(seed); t0 = time.time(); M = 23; done = 0; stat = {}; mx = {}
def bump(k, v=1): stat[k] = stat.get(k, 0) + v
def top(k, v): mx[k] = max(mx.get(k, 0), v)
def even_tree(els, p, a, level=1, base=0, res=None):
    """residues modulo p^a: at each level the elements go by pairs into classes (full or not), or all sizes odd"""
    if res is None: res = {}
    els = list(els); rng.shuffle(els)
    if level > a or len(els) <= 1 or rng.random() < 0.15:
        for x in els: res[x] = base + sum(0 for _ in ())
        return res
    r = rng.random(); digs = rng.sample(range(p), p); cls = {}
    if r < 0.55 and len(els) >= 2 * p:            # a full group with even sizes
        for j in range(p): cls[digs[j]] = els[2 * j:2 * j + 2]
        for i in range(2 * p, len(els) - 1, 2): cls[digs[rng.randrange(p)]] += els[i:i + 2]
        if len(els) % 2: cls[digs[0]].append(els[-1])
    elif r < 0.8 and len(els) >= p:               # a full group with odd sizes
        for j in range(p): cls[digs[j]] = [els[j]]
        for i in range(p, len(els) - 1, 2): cls[digs[rng.randrange(p)]] += els[i:i + 2]
        if (len(els) - p) % 2: cls[digs[0]].append(els[-1])
    else:                                         # a few classes of even size
        k = rng.randint(1, min(p - 1, max(1, len(els) // 2)))
        for j in range(k): cls[digs[j]] = []
        for i in range(0, len(els) - 1, 2): cls[digs[rng.randrange(k)]] += els[i:i + 2]
        if len(els) % 2: cls[digs[0]].append(els[-1])
    for d, sub in cls.items():
        if sub: even_tree(sub, p, a, level + 1, base + d * p ** (level - 1), res)
    return res
def pure7_levels(D, n):
    """the levels l of 7 at which some signing of D, not of sum 0, is bad at 7^l; and |N'(D)|"""
    A = lib23.signs(len(D)); tot = A.sum(axis=1, dtype=np.int16); v = np.zeros(A.shape[0], bool); lev = []; n3 = n
    while n3 % 3 == 0: n3 //= 3
    for d in lib23.divisors(n3):
        if d == 1: continue
        ix = lib23.bad_at(D, d, A)
        if ix.size == 0: continue
        ix = ix[tot[ix] != 0]
        if ix.size == 0: continue
        v[ix] = True; f = lib23.factor(d)
        if list(f) == [7]: lev.append(f[7])
    return lev, 2 * int(v.sum())
while time.time() - t0 < SECS:
    if kind == 'one7':
        heavy5 = rng.random() < 0.6; a7 = rng.choice([2, 3, 3, 4]); n = 3 * 7 ** a7 * (5 if heavy5 else 1)
        S3 = set(rng.sample(range(M), 2)); cols = [build23.digits_single(rng, M, 3, 1, S3, 1)]; mods = [3]
        u2 = max(S3)                                  # (second version) the tree of 7 is built on the twenty-two elements other than u_2, so that the set D with u_1 has classes of even size
        if rng.random() < 0.85:
            t7 = even_tree([x for x in range(M) if x != u2], 7, a7); t7[u2] = rng.randrange(7 ** a7)
        else: t7 = trees23.tree(rng, range(M), 7, a7, bias=rng.random())
        cols.append([t7[x] for x in range(M)]); mods.append(7 ** a7)
        if heavy5:
            S5 = set(rng.sample(range(M), 4)); cols.append(build23.digits_single(rng, M, 5, 1, S5, 1)); mods.append(5)
        B = [lib23.crt([c[t] for c in cols], mods) for t in range(M)]
        A = lib23.signs(M); bad = np.zeros(A.shape[0], bool); N = np.zeros(A.shape[0], bool)
        for d in lib23.divisors(n):
            ix = lib23.bad_at(B, d, A)
            if ix.size:
                bad[ix] = True
                if d % 3: N[ix] = True
        cnt = 2 * int(bad.sum()); NB = 2 * int(N.sum()); C = [t for t in range(M) if t not in S3]
        for u in sorted(S3):
            D = [B[t] for t in C] + [B[u]]; lev, nd = pure7_levels(D, n)
            assert len(lev) <= 1, ('two levels of 7', B, n, u, lev)
            assert cnt <= 705432 + NB + nd, ('D23', B, n, u)
            if heavy5: assert nd <= 4376, ('4376', B, n, u, nd); top("N'(D), heavy at 5", nd)
            else: assert nd <= 944 and cnt <= 761898, ('B0', B, n, u, nd, cnt); top("N'(D), 5 not in the modulus", nd); top('count, 5 not in the modulus', cnt)
            bump('sets D'); bump('sets D with a level of 7 carrying signings outside sum 0', int(len(lev) == 1))
        top('count', cnt)
    elif kind == 'lev7':
        # (second version) any twenty-two elements on a power of 7: at most one level with signings outside sum 0 bad at its pure power
        a7 = rng.choice([2, 3, 3, 4]); n = 7 ** a7; t7 = even_tree(range(22), 7, a7); D = [t7[x] for x in range(22)]
        lev, nd = pure7_levels(D, n); assert len(lev) <= 1, ('two levels of 7', D, n, lev); assert nd <= 512, ('512', D, n, nd)
        bump('with a level carrying signings outside sum 0', int(len(lev) == 1)); top('signings outside sum 0 bad at a power of 7', nd)
        live = sum(1 for l in range(1, a7 + 1) if any(len({D[t] % 7 ** l for t in g}) == 7 for g in lib23.classes(D, 7 ** (l - 1)).values())); bump('with two or more live levels of 7', int(live >= 2))
    elif kind == 'x':
        els = list(range(M)); rng.shuffle(els); S3 = els[:2]; e1 = rng.random() < 0.5
        if e1: T = S3 + els[2:11]; S13 = els[11:]; S11 = els[2:11]; big = None
        else: T10 = els[2:12]; S13 = els[12:]; S11 = T10
        mode = rng.choice(['c2', 'c2', 'c1', 'rand', 'near'])
        if mode == 'c2': S5 = rng.sample(S11, 4); S7 = rng.sample(S13, 6)
        elif mode == 'c1': S5 = rng.sample(S13 + S3, 4); S7 = rng.sample(range(M), 6)
        elif mode == 'near': S5 = rng.sample(S11, 3) + rng.sample(S13, 1); S7 = rng.sample(S13, 6)
        else: S5 = rng.sample(range(M), 4); S7 = rng.sample(range(M), 6)
        cols = {3: build23.by_classes(rng, 3, [[t for t in els if t not in S3]] + [[t] for t in S3]), 5: build23.by_classes(rng, 5, [[t for t in els if t not in S5]] + [[t] for t in S5]), 7: build23.by_classes(rng, 7, [[t for t in els if t not in S7]] + [[t] for t in S7])}
        if e1: cols[13] = build23.by_classes(rng, 13, [T] + [[t] for t in S13]); cols[11] = build23.by_classes(rng, 11, [S13, S3] + [[t] for t in S11])
        else: cols[13] = build23.by_classes(rng, 13, [T10, S3] + [[t] for t in S13]); cols[11] = build23.by_classes(rng, 11, [S13 + S3] + [[t] for t in T10])
        B, n = desc23.crt_build(cols); pr = desc23.predict(B, n); bad = lib23.badset(B, n)
        assert np.array_equal(bad, pr['all']); X = pr['X'][13]; assert int(X.sum()) == 1          # one signing with first sign +, two in all
        dis = not (set(S3) & set(S5) or set(S3) & set(S7) or set(S5) & set(S7))
        cond = (e1 and set(S5) <= set(S13) | set(S3)) or (dis and set(S5) <= set(S11) and set(S7) <= set(S13))
        assert bool((X & pr['W']).any()) == bool(cond), ('X in W', B, n, e1, mode)
        assert not any((X & z).any() for z in pr['Z'].values()), ('X in a set F_q', B, n)
        bump('(e1)' if e1 else '(e2)'); bump('X inside W', int(bool(cond)))
    elif kind == 's0':
        els = list(range(M)); rng.shuffle(els); right = rng.random() < 0.7; split = rng.random() < 0.25
        S3 = els[:2] if right else [els[0], els[5]]; tri = els[:3]; pairs = [els[3 + 2 * i:5 + 2 * i] for i in range(10)]
        r11 = build23.by_classes(rng, 11, [tri] + pairs); r121 = [r11[t] + 11 * 0 for t in range(M)]
        dg = {r: rng.randrange(11) for r in set(r11)}; r121 = [r11[t] + 11 * dg[r11[t]] for t in range(M)]
        if split: x = pairs[0][0]; r121[x] = r11[x] + 11 * ((dg[r11[x]] + 1) % 11)
        S5 = rng.sample(range(M), 4); S7 = rng.sample(range(M), 6)
        cols = {3: build23.by_classes(rng, 3, [[t for t in els if t not in S3]] + [[t] for t in S3]), 5: build23.by_classes(rng, 5, [[t for t in els if t not in S5]] + [[t] for t in S5]), 7: build23.by_classes(rng, 7, [[t for t in els if t not in S7]] + [[t] for t in S7]), 121: r121}
        B, n = desc23.crt_build(cols); A = lib23.signs(M); ix = lib23.bad_at(B, 363, A)
        want = np.zeros(A.shape[0], bool)
        if right and not split:
            want[:] = True
            for t in tri[1:]: want &= A[:, t] == A[:, tri[0]]
            for pc in pairs: want &= A[:, pc[0]] != A[:, pc[1]]
        got = np.zeros(A.shape[0], bool); got[ix] = True
        assert np.array_equal(got, want), ('S0', B, n, right, split); assert 2 * int(want.sum()) == (2048 if right and not split else 0)
        hi = [d for d in lib23.divisors(n) if d % 121 == 0 and len(lib23.bad_at(B, d, A))]
        assert hi == ([363] if right and not split else []), ('S0 divisors', B, n, hi)
        bump('right, no class split at level 2' if right and not split else ('right, one class split' if right else 'S_3 not in the class of three'))
    elif kind == 'pi':
        els = list(range(M)); rng.shuffle(els); S3, S5, S7, y, S11 = els[0:2], els[2:6], els[6:12], els[12], els[13:]
        T13 = S3 + S5 + rng.sample(S7 + [y] + S11, 5) if rng.random() < 0.5 else S3 + S5 + rng.sample(S7 + [y], 2) + rng.sample(S11, 3)
        T17 = S3 + S5 + [rng.choice(S7 + [y] + S11)]; T19 = rng.sample(els, 5) if rng.random() < 0.5 else S3 + rng.sample(S7 + [y], 3)
        Pi = [q for q in (11, 13, 17, 19) if rng.random() < 0.6]; t = rng.random() < 0.4
        cols = {3: build23.by_classes(rng, 3, [[x for x in els if x not in S3]] + [[x] for x in S3]), 5: build23.by_classes(rng, 5, [[x for x in els if x not in S5]] + [[x] for x in S5]), 7: build23.by_classes(rng, 7, [[x for x in els if x not in S7]] + [[x] for x in S7])}
        for q, T in ((11, S3 + S5 + S7 + [y]), (13, T13), (17, T17), (19, T19)):
            if q in Pi: cols[q] = build23.by_classes(rng, q, [T] + [[x] for x in els if x not in T])
        if t: cols[23] = build23.by_classes(rng, 23, [[x] for x in els])
        B, n = desc23.crt_build(cols); cnt = lib23.count(B, n)
        a = len(set(T13) & set(S7)); b = int(y in T13); h = len(set(T19) & (set(S7) | {y})); s3 = int(set(S3) <= set(T19))
        f = 942240 + 3774 * (11 in Pi) + 994 * (13 in Pi) + 76 * (17 in Pi) + 20 * (19 in Pi) - (11 in Pi and 13 in Pi) * (4 + 4 * b + 2 * comb(a + b, 3) + 2 * comb(a + b, 2)) - (11 in Pi and 19 in Pi) * 2 * comb(h, 2) - (17 in Pi and 19 in Pi) * 2 * s3 + 2 * (t and 11 not in Pi)
        assert cnt == f, ('PI', B, n, Pi, t, cnt, f); bump('sets of primes met', 0); stat.setdefault('the sets', set()).add((tuple(Pi), t))
    elif kind == 'e3':
        # (second version) sub-case (3): 11 at its largest structure with S_3, S_5, S_7 in T_11; 13 not at 994; pairwise disjoint
        els = list(range(M)); rng.shuffle(els); S3, S5, S7, y, S11 = els[0:2], els[2:6], els[6:12], els[12], els[13:]
        r = rng.random()
        if r < 0.5: T13 = S3 + S7 + rng.sample(S5 + [y] + S11, 3)            # the pair (3,7) at 13: 944
        elif r < 0.75: T13 = S5 + S7 + rng.sample(S3 + [y] + S11, 1)         # the pair (5,7): 930
        else: T13 = rng.sample(els, 11)
        if set(S3) <= set(T13) and set(S5) <= set(T13): continue
        T17 = S3 + S5 + [rng.choice(S7 + [y] + S11)]; T19 = rng.sample(S11, 4) + [rng.choice(S3)] if rng.random() < 0.6 else rng.sample(els, 5)
        cols = {3: build23.by_classes(rng, 3, [[x for x in els if x not in S3]] + [[x] for x in S3]), 5: build23.by_classes(rng, 5, [[x for x in els if x not in S5]] + [[x] for x in S5]), 7: build23.by_classes(rng, 7, [[x for x in els if x not in S7]] + [[x] for x in S7])}
        for q, T in ((11, S3 + S5 + S7 + [y]), (13, T13), (17, T17), (19, T19)): cols[q] = build23.by_classes(rng, q, [T] + [[x] for x in els if x not in T])
        B, n = desc23.crt_build(cols); cnt = lib23.count(B, n); assert cnt <= 947054, ('E3', B, n, cnt); top('count', cnt)
    elif kind == 'd':
        els = list(range(M)); rng.shuffle(els); S3 = els[0:2]; S5 = els[2:6]; S7 = els[5:11]      # els[5] is in S_5 and in S_7
        rest = els[11:]; T11 = S3 + S5 + S7[1:] + rest[:2]; T13 = (S3 + S5 + S7[1:]) if rng.random() < 0.7 else S3 + S5 + rng.sample(rest, 5)
        T17 = S3 + S5 + [rng.choice(rest)]; T19 = rng.sample(els, 5)
        cols = {3: build23.by_classes(rng, 3, [[x for x in els if x not in S3]] + [[x] for x in S3]), 5: build23.by_classes(rng, 5, [[x for x in els if x not in S5]] + [[x] for x in S5]), 7: build23.by_classes(rng, 7, [[x for x in els if x not in S7]] + [[x] for x in S7])}
        for q, T in ((11, T11), (13, T13), (17, T17), (19, T19)): cols[q] = build23.by_classes(rng, q, [T] + [[x] for x in els if x not in T])
        if rng.random() < 0.3: cols[23] = build23.by_classes(rng, 23, [[x] for x in els])
        B, n = desc23.crt_build(cols); cnt = lib23.count(B, n); assert desc23.predict(B, n)['disjoint'] is False
        assert cnt <= 943676, ('D', B, n, cnt); top('count', cnt)
    done += 1
if 'the sets' in stat: stat['sets of primes met'] = len(stat.pop('the sets'))
print('DONE %s: %d multisets, no failure; %s; the largest: %s; seconds %.0f' % (kind, done, sorted(stat.items()), sorted(mx.items()), time.time() - t0))
