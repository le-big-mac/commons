"""R866, ADDED AFTER THE REPORTS: tests for the first referee's change 7 and its E1, E2, E3, E5.
The functions of prof.py are taken unchanged (its text up to the line 'MODS = [' is executed here).
usage: prof2.py SEED SECONDS MODE
  classes : Lemma L6 and Lemma L8 clause by clause BY 3-SPLIT: which level (the split level; the common split level of the threes;
            the level of O of the six; the split level of the three), the numbers 2 and 4 of (3,3,2), the union form of the bounds
            for the signings of sum 0 (bad at SOME d with v_3(d) >= the level: 8; 24, 16, 6, 4), and Remark E5 ((6,1,1): none).
  triples : Remark E2 (at most 3200 / 4160 triples if the levels of the three classes are at most one / two exponents) and
            Remark E1 (more than 4464 triples only for the shape named there); the six strict orders built: the count equals G.
  pairs88 : Remark E3: two classes of eight: exact pairs <= F <= 752; at most 560 if at most one exponent carries levels."""
import sys, time, random, itertools
import numpy as np
from collections import Counter
import lib20
exec(open('prof.py').read().split("\nMODS = [")[0])
MODE = sys.argv[3]
MODS = [(81, 4, 1), (243, 5, 1), (405, 4, 5), (135, 3, 5), (189, 3, 7), (567, 4, 7), (729, 6, 1), (945, 3, 35), (27, 3, 1), (45, 2, 5)]
mxz = {}
def by_split(K, n, prof, st):
    j, o, z, bad = prof; r = len(K)
    if j >= 99: return None
    A = full_signs(r); S = A.sum(axis=1); lv = {}
    for d, b in bad.items():
        lv.setdefault(v3(d), np.zeros(len(A), dtype=bool)); lv[v3(d)] |= b
    cl = {}
    for idx, b in enumerate(K): cl.setdefault(b % 3 ** j, []).append(idx)
    sizes = tuple(sorted((len(c) for c in cl.values()), reverse=True))
    lev = sorted(v for v in o if o[v]); O = sum(o.values())
    def zun(a):
        U = np.zeros(len(A), dtype=bool)
        for v, b in lv.items():
            if v >= a: U |= b
        return int((U & (S == 0)).sum())
    def sub(size): return [[K[i] for i in c] for c in cl.values() if len(c) == size]
    if r == 6:
        if O:
            assert O <= 2 and zun(j) <= 8, (K, n)
            if sizes in ((2, 2, 2), (4, 1, 1)): assert lev == [j], (K, n)
            else:
                assert sizes == (3, 3), (K, n); T1, T2 = sub(3); jt = split_level(T1, n)
                assert jt == split_level(T2, n) and jt > j and lev == [jt], (K, n)
            st['six with O, 3-split %s' % (sizes,)] += 1; mxz[sizes] = max(mxz.get(sizes, 0), zun(j))
    else:
        if sizes == (6, 1, 1): assert zun(j) == 0, ('Remark E5 fails', K, n); st['eight, 3-split (6,1,1), with or without O (E5 asserted)'] += 1
        if O:
            m = lev[0]; assert zun(m) <= 24, (K, n)
            if sizes == (4, 2, 2): assert lev == [j], (K, n)
            elif sizes == (6, 1, 1): assert lev == [j], (K, n)
            elif sizes == (4, 3, 1): assert lev == [j] and zun(j) == 0, (K, n)
            elif sizes == (6, 2):
                p6 = profile(sub(6)[0], n); l6 = sorted(v for v in p6[1] if p6[1][v])
                assert O <= 4 and len(l6) == 1 and lev == l6 and lev[0] > j and zun(lev[0]) <= 16, (K, n)
            elif sizes == (5, 3):
                assert lev == [split_level(sub(3)[0], n)] and lev[0] > j and zun(j) <= 6, (K, n)
            elif sizes == (3, 3, 2):
                T1, T2 = sub(3); assert o.get(j, 0) <= 2 and zun(j) <= 4, (K, n)
                hi = [v for v in lev if v != j]
                if hi:
                    jt = split_level(T1, n); assert hi == [jt] and jt == split_level(T2, n) and jt > j and o[jt] <= 4, (K, n)
            else: assert False, ('O not empty for the 3-split', sizes, K, n)
            st['eight with O, 3-split %s' % (sizes,)] += 1; mxz[sizes] = max(mxz.get(sizes, 0), zun(m))
            if len(lev) == 2: st['eight with two levels'] += 1; assert sizes == (3, 3, 2), (K, n)
    return sizes
PAR = [(8, 24, 70), (2, 8, 20), (2, 8, 20)]
def G(a, par=PAR):
    tot = 0
    for v in sorted(set(a)):
        p1 = p2 = 1
        for (o, z, Z), at in zip(par, a):
            zeta = Z if v < at else z; p1 *= (o if v == at else 0) + zeta; p2 *= zeta
        tot += p1 - p2
    return tot
def lift(xs, n, a, m):
    w = pow(m, -1, 3 ** a) if m > 1 else 1; c = rng.randrange(3 ** a); pool = [rng.randrange(m) for _ in range(rng.choice([1, 1, 2]))]
    u = pow(3 ** a, -1, m) if m > 1 else 0
    return [((x + c) % 3 ** a * m * w + rng.choice(pool) * 3 ** a * u) % n for x in xs]
def shape8(L): g = 3 ** (L - 1); return [0, 0, 0, 0, g, g, 2 * g, 2 * g]
def shape6(L, kind=0):
    g = 3 ** (L - 1)
    return [[0, 0, g, g, 2 * g, 2 * g], [0, 0, 0, 0, g, 2 * g], [0, 3 * g, 6 * g, g, 4 * g, 7 * g]][kind]
def special2(r, n, a, m):
    """classes whose bad signings outside F_0 need a full group of 5 or 7: six of 3-split (4,1,1); eight of 3-splits (6,1,1), (4,3,1)"""
    opts = []
    if r == 6 and m % 5 == 0: opts.append(([0, 0, 0, 0, 1, 2], 5, [1, 2, 3, 4, 0, 0]))
    if r == 8 and m % 7 == 0: opts.append(([0] * 6 + [1, 2], 7, [1, 2, 3, 4, 5, 6, 0, 0]))
    if r == 8 and m % 5 == 0: opts += [([0] * 6 + [1, 2], 5, [0, 0, 0, 1, 2, 3, 4, 4]), ([0, 0, 0, 0, 1, 1, 1, 2], 5, [1, 2, 3, 4, 0, 0, 0, 0])]
    if not opts: return None
    t3, q, tq = rng.choice(opts); k = rng.randrange(0, a); c = rng.randrange(3 ** a); f = rng.randrange(1, q); rest = m // q
    out = []
    for x, y in zip(t3, tq):
        res = [((x * 3 ** k + c) % 3 ** a, 3 ** a), (y * f % q, q)] + ([(0, rest)] if rest > 1 else []); b = 0
        for ai, mi in res: M = n // mi; b += ai * M * pow(M, -1, mi)
        out.append(b % n)
    return out
st = Counter(); t0 = time.time(); n_items = 0; mx = Counter()
if MODE == 'classes':
    while time.time() - t0 < secs:
        n, a, m = rng.choice(MODS); r = rng.choice([6, 8, 8]); K = gen(r, n, a, m)
        if rng.random() < 0.4: K = [K[i // 2 * 2] for i in range(len(K))]
        if rng.random() < 0.2: K = special2(r, n, a, m) or K
        prof = check_class(K, n, st); by_split(K, n, prof, st); n_items += 1
    print('mode classes, seed %d, %.0f seconds: classes %d; every assertion held' % (seed, time.time() - t0, n_items))
    print('   largest number of signings of sum 0 bad at some d from the level on, by 3-split:', sorted(mxz.items()))
elif MODE == 'triples':
    for (n, a, m) in [(27, 3, 1), (81, 4, 1), (135, 3, 5), (189, 3, 7), (945, 3, 35), (243, 5, 1)]:
        for order in itertools.permutations((1, 2, 3)):
            for kind in (0, 1):
                Ks = [lift(shape8(order[0]), n, a, m), lift(shape6(order[1]), n, a, m), lift(shape6(order[2], kind if order[2] == 3 else 0), n, a, m)]
                Ks = [[x for x in K] for K in Ks]
                for K in Ks[:1]:   # pairs of equal elements stay equal: the pool is drawn per element, so use one residue for the part prime to 3
                    pass
                profs = [check_class(K, n, st) for K in Ks]
                if not all(sum(p[1].values()) == o for p, o in zip(profs, (8, 2, 2))): continue
                t = triples(Ks, n, profs); g = G(order)
                if kind == 0: assert t == g, ('a strict order does not give G', Ks, n, order, t, g)
                st['built strict orders: count equal to G = %d' % g] += t == g
                if t > 4464: st['more than 4464'] += 1; assert order[0] == 1
    while time.time() - t0 < secs:
        n, a, m = rng.choice(MODS)
        Ks = [gen(8, n, a, m), gen(6, n, a, m), gen(6, n, a, m)]
        if rng.random() < 0.5: Ks = [[K[i // 2 * 2] for i in range(len(K))] for K in Ks]
        profs = [check_class(K, n, st) for K in Ks]
        if all(sum(p[1].values()) == 0 for p in profs): continue
        t = triples(Ks, n, profs); F = formula(profs); n_items += 1; assert t <= F <= 4544
        V = set(v for p in profs for v in p[1] if p[1][v]); k = len(V)
        if k <= 1: assert t <= 3200, ('E2 fails', Ks, n, t)
        if k == 2: assert t <= 4160, ('E2 fails', Ks, n, t)
        mx['levels on %d exponents: largest count' % k] = max(mx['levels on %d exponents: largest count' % k], t); st['levels on %d exponents' % k] += 1
        if t > 4464:
            sp = [by_split(K, n, p, Counter()) for K, p in zip(Ks, profs)]; lv = [sorted(v for v in p[1] if p[1][v]) for p in profs]
            assert sp[0] == (4, 2, 2) and [sum(p[1].values()) for p in profs] == [8, 2, 2] and k == 3 and lv[0][0] == min(V), ('E1 fails', Ks, n, t)
            mid = 1 if lv[1][0] < lv[2][0] else 2; assert sp[mid] == (2, 2, 2), ('E1 fails: the six in the middle', Ks, n, t)
            st['more than 4464 (E1 asserted)'] += 1
    print('mode triples, seed %d, %.0f seconds: random triples %d; every assertion held' % (seed, time.time() - t0, n_items))
elif MODE == 'pairs88':
    P2 = [(8, 24, 70), (8, 24, 70)]
    for (n, a, m) in [(9, 2, 1), (27, 3, 1), (81, 4, 1), (45, 2, 5), (63, 2, 7), (135, 3, 5)]:
        Ks = [lift(shape8(1), n, a, m), lift(shape8(2), n, a, m)]; profs = [check_class(K, n, st) for K in Ks]
        if not all(sum(p[1].values()) == 8 for p in profs): continue
        A2 = [full_signs(8), full_signs(8)]; U = np.zeros((256, 256), dtype=bool)
        for d in lib20.divisors(n): U |= profs[0][3][d][:, None] & profs[1][3][d][None, :]
        U &= ~((A2[0].sum(axis=1) == 0)[:, None] & (A2[1].sum(axis=1) == 0)[None, :]); t = int(U.sum())
        assert t == 752, (Ks, n, t); st['built (4,2,2) at two levels: 752 pairs'] += 1
    S0 = full_signs(8).sum(axis=1) == 0
    while time.time() - t0 < secs:
        n, a, m = rng.choice(MODS)
        Ks = [gen(8, n, a, m), gen(8, n, a, m)]
        if rng.random() < 0.5: Ks = [[K[i // 2 * 2] for i in range(len(K))] for K in Ks]
        profs = [check_class(K, n, st) for K in Ks]
        if all(sum(p[1].values()) == 0 for p in profs): continue
        U = np.zeros((256, 256), dtype=bool)
        for d in lib20.divisors(n): U |= profs[0][3][d][:, None] & profs[1][3][d][None, :]
        U &= ~(S0[:, None] & S0[None, :]); t = int(U.sum()); F = formula(profs); n_items += 1
        assert t <= F <= 752, ('E3 fails', Ks, n, t, F)
        V = set(v for p in profs for v in p[1] if p[1][v])
        if len(V) <= 1: assert t <= 560, ('E3 fails: one exponent', Ks, n, t)
        mx['largest count of pairs'] = max(mx['largest count of pairs'], t); mx['largest F'] = max(mx['largest F'], F); st['pairs with 752'] += t == 752
        if len(V) <= 1: mx['one exponent: largest count'] = max(mx['one exponent: largest count'], t)
    print('mode pairs88, seed %d, %.0f seconds: random pairs of classes of eight %d; every assertion held' % (seed, time.time() - t0, n_items))
for k, v in sorted(st.items()): print('   count  %s: %d' % (k, v))
for k, v in sorted(mx.items()): print('   %s: %d' % (k, v))
