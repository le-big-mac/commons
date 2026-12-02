# Referee n24b, second look, point 4 (cross-reading of referee n24a's items as they stand in the revised text).
# Counts from the definition by my cntb.py.  usage: x4_all.py MODE SEED   (MODE: forms, s24, a24p, b24, m24)
import random, sys, time
import numpy as np
import cntb, buildb

mode = sys.argv[1]
rng = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 1)

def comp(total, m, lo, rng):
    # random composition of total into m parts, each >= lo
    assert total >= m * lo
    extra = total - m * lo
    cuts = sorted(rng.randrange(extra + 1) for _ in range(m - 1))
    parts = [b - a for a, b in zip([0] + cuts, cuts + [extra])]
    return [p + lo for p in parts]

def two_level(first_sizes, splits, p, rng, shuffle=True):
    first = []
    rs = rng.sample(range(p), len(first_sizes))
    for r, s in zip(rs, first_sizes):
        first += [r] * s
    out = list(first)
    for k, r in enumerate(rs):
        idx = [j for j in range(len(first)) if first[j] == r]
        sp = splits[k]
        if sp is None:
            c = rng.randrange(p)
            for j in idx:
                out[j] = r + p * c
        else:
            assert sum(sp) == len(idx)
            digs = rng.sample(range(p), len(sp))
            q = 0
            for dg, s in zip(digs, sp):
                for j in idx[q:q + s]:
                    out[j] = r + p * dg
                q += s
    if shuffle:
        rng.shuffle(out)
    return out

L7 = {(4,4,4,4,4,2,2): 2048, (6,4,4,4,2,2,2): 1920, (6,6,4,2,2,2,2): 1800, (8,4,4,2,2,2,2): 1792,
      (8,6,2,2,2,2,2): 1680, (10,4,2,2,2,2,2): 1680, (12,2,2,2,2,2,2): 1584}

if mode == 'forms':
    # every structure of a level of 11 with at least one full group, twenty-four elements: full groups are lists of
    # eleven sizes >= 1; R elements outside them.  Sorted into the text's (E0), (E2), (E5) as Lemma S24 (iii) words them.
    def parts11(n):
        out = []
        def rec(n, k, hi, cur):
            if k == 0:
                if n == 0:
                    out.append(tuple(cur))
                return
            for a in range(min(hi, n - (k - 1)), 0, -1):
                if a * k < n:
                    break
                rec(n - a, k - 1, a, cur + [a])
        rec(n, 11, n, [])
        return out
    groups = []
    for tot in range(11, 25):
        groups += parts11(tot)
    structs = []
    for i, g in enumerate(groups):
        structs.append(((g,), 24 - sum(g)))
        for h in groups[i:]:
            if sum(g) + sum(h) <= 24:
                structs.append(((g, h), 24 - sum(g) - sum(h)))
                for k in groups:
                    assert sum(g) + sum(h) + sum(k) > 24      # three full groups need 33
    E0 = {(((4,) + (2,) * 10,), 0), (((3, 3) + (2,) * 9,), 0), (((3,) + (2,) * 10,), 1), (((2,) * 11,), 2)}
    one = (1,) * 11
    E2 = {((one, one), 2), (((2,) + (1,) * 10, one), 1), (((3,) + (1,) * 10, one), 0), (((2, 2) + (1,) * 9, one), 0),
          (((2,) + (1,) * 10, (2,) + (1,) * 10), 0)}
    def norm(gs, R):
        return (tuple(sorted(gs, reverse=True)), R)
    E0n = {norm(*s) for s in E0}; E2n = {norm(*s) for s in E2}
    n0 = n2 = n5 = 0; found0 = set(); found2 = set()
    for gs, R in structs:
        s = norm(gs, R)
        if len(gs) == 1 and min(gs[0]) >= 2:
            assert s in E0n, s; n0 += 1; found0.add(s)
        elif len(gs) == 2:
            assert s in E2n, s; n2 += 1; found2.add(s)
        else:
            assert len(gs) == 1 and min(gs[0]) == 1; n5 += 1
    assert found0 == E0n and found2 == E2n
    print('forms of a level of 11 with a full group, twenty-four elements:', len(structs), 'structures (lists of sizes with the number outside):',
          n0, 'with one full group without a single element,', n2, 'with two full groups,', n5, 'with exactly one full group that has a single element;',
          'the first are exactly the four of (E0) as revised, the second exactly the five of (E2): asserted; no structure with three full groups')
    # the list as returned (without (3,2^10) and one outside) misses exactly one
    old = E0n - {norm(((3,) + (2,) * 10,), 1)}
    print('   missing from (E0) as returned:', sorted(found0 - old))

if mode == 's24':
    # ((3,2^10); 1) at the second level of 11 (it cannot be the first level: there all of B is one group)
    n1 = n2 = 0
    for trial in range(400):
        r121 = two_level((23, 1), [(3,) + (2,) * 10, None], 11, rng)
        l7 = rng.choice(list(L7))
        r7 = buildb.classes(l7, 7, rng)
        if trial % 2 == 0:
            B, n = buildb.combine([r7, r121], [7, 121]); n1 += 1
        else:
            lst = rng.choice(buildb.HEAVY)
            B, n = buildb.combine([buildb.classes(lst, 5, rng), r7, r121], [5, 7, 121]); n2 += 1
        divs = [d for d in cntb.divisors_prime_to_3(n) if d % 121 == 0]
        sets, h = cntb.bad_sets(B, n, divs=divs, nonzero_only=False)
        assert all(len(c) == 0 for d, (c, s) in sets.items()), (B, n)
        r = cntb.analyse(B, n)
        assert r['a'] == L7[l7], (B, n, r['a'], l7)
    print('((3,2^10); 1) at the second level of 11:', n1, 'multisets on Z_847 and', n2, 'on Z_4235 (a heavy list at 5), each with one of the seven lists of 7 from the top;',
          'asserted: no signing at all, sum 0 included, is bad at a divisor with 121; the signings outside sum 0 bad at a divisor prime to 5 number exactly the number of the list at 7: no assertion failed')

if mode == 'a24p':
    t0 = time.time()
    hist = {}; ntot = 0; byfam = {}
    def r7_fixed():
        r = []
        for c, s in enumerate((8, 6, 2, 2, 2, 2, 2)):
            r += [c] * s
        return r
    def e5_aligned(K, k, rng):
        # 11: one full group with k single elements laid into the class K of 7 (list of indices), the others in 11 - k classes of at least two
        sing = rng.sample(K, k)
        others = [j for j in range(24) if j not in sing]
        mode2 = rng.random()
        if mode2 < 0.5:
            rng.shuffle(others)
        else:
            # the classes of 7 kept together where possible: order by class of 7, then cut
            others.sort(key=lambda j: (r7[j], rng.random()))
            if rng.random() < 0.5:
                others = others[::2] + others[1::2]
        sizes = comp(24 - k, 11 - k, 2, rng)
        res = rng.sample(range(11), 11)
        r11 = [None] * 24
        for a, j in enumerate(sing):
            r11[j] = res[a]
        q = 0
        for a, s in enumerate(sizes):
            for j in others[q:q + s]:
                r11[j] = res[k + a]
            q += s
        return r11
    while time.time() - t0 < float(sys.argv[3]) if len(sys.argv) > 3 else ntot < 2000:
        r7 = r7_fixed()
        K8 = list(range(8)); K6 = list(range(8, 14))
        fam = rng.choice(['e5-K8', 'e5-K8', 'e5-K6', '4,2^10', '3,3,2^9', 'few', 'lvl2', '1001-e5', '1001-13b0', '1001-13K'])
        if fam == 'e5-K8':
            k = rng.choice([6, 7, 8]); r11 = e5_aligned(K8, k, rng); res, mods = [r7, r11], [7, 11]
        elif fam == 'e5-K6':
            r11 = e5_aligned(K6, 6, rng); res, mods = [r7, r11], [7, 11]
        elif fam == '4,2^10':
            res, mods = [r7, buildb.classes((4,) + (2,) * 10, 11, rng)], [7, 11]
        elif fam == '3,3,2^9':
            res, mods = [r7, buildb.classes((3, 3) + (2,) * 9, 11, rng)], [7, 11]
        elif fam == 'few':
            res, mods = [r7, [rng.randrange(rng.choice([1, 2, 3])) for _ in range(24)]], [7, 11]
        elif fam == 'lvl2':
            f = rng.choice([((13, 11), [(3,) + (1,) * 10, (1,) * 11]), ((22, 2), [(2,) * 11, None]), ((11, 11, 2), [(1,) * 11, (1,) * 11, None]),
                            ((24,), [(4,) + (2,) * 10]), ((23, 1), [(3,) + (2,) * 10, None]), ((12, 11, 1), [(2,) + (1,) * 10, (1,) * 11, None])])
            res, mods = [r7, two_level(f[0], f[1], 11, rng)], [7, 121]
        elif fam == '1001-e5':
            k = rng.choice([6, 7, 8]); r11 = e5_aligned(K8, k, rng)
            r13 = [rng.randrange(rng.choice([1, 2])) for _ in range(24)]
            res, mods = [r7, r11, r13], [7, 11, 13]
        elif fam == '1001-13b0':
            # ((12,1^12); 0) at 13, the twelve single elements in one class modulo 11; random against the classes of 7
            perm = list(range(24)); rng.shuffle(perm)
            a13 = [0] * 12 + list(range(1, 13))
            a11 = ([0, 0] + list(range(1, 11)) if rng.random() < 0.5 else [1, 1, 1] + list(range(2, 11))) + [0] * 12
            r13 = [None] * 24; r11 = [None] * 24
            for pos, j in enumerate(perm):
                r13[j] = a13[pos]; r11[j] = a11[pos]
            res, mods = [r7, r11, r13], [7, 11, 13]
        else:
            # 13: one full group with single elements, eight of them the class of eight of 7; 11 at random among forms
            k = rng.choice([9, 10, 11, 12])
            sing = K8 + rng.sample(list(range(8, 24)), k - 8)
            others = [j for j in range(24) if j not in sing]; rng.shuffle(others)
            sizes = comp(24 - k, 13 - k, 2, rng) if 24 - k >= 2 * (13 - k) else None
            if sizes is None:
                continue
            rs = rng.sample(range(13), 13); r13 = [None] * 24
            for a, j in enumerate(sing):
                r13[j] = rs[a]
            q = 0
            for a, s in enumerate(sizes):
                for j in others[q:q + s]:
                    r13[j] = rs[k + a]
                q += s
            r11 = buildb.classes((4,) + (2,) * 10, 11, rng) if rng.random() < 0.5 else [rng.randrange(rng.choice([1, 2, 11])) for _ in range(24)]
            res, mods = [r7, r11, r13], [7, 11, 13]
        B, n = buildb.combine(res, mods)
        r = cntb.analyse(B, n)
        assert r['Nprime'] == r['a']
        assert r['a'] <= 1688, (fam, B, n, r['a'])
        assert r['a'] >= 1680, (fam, B, n, r['a'])
        ntot += 1
        ex = r['a'] - 1680
        hist[ex] = hist.get(ex, 0) + 1
        byfam.setdefault(fam, {}); byfam[fam][ex] = byfam[fam].get(ex, 0) + 1
    print('Proposition A24′: (8,6,2^5) at 7:', ntot, 'multisets on Z_77, Z_847, Z_1001; asserted 1680 <= |A| <= 1688; the excess over 1680 met (value: multisets):', dict(sorted(hist.items())), ': no assertion failed')
    for fam in sorted(byfam):
        print('   family', fam, ':', dict(sorted(byfam[fam].items())))

if mode == 'b24':
    def full_single(p, m, rng, kmin):
        # one full group with at least kmin single elements at the first level of p: p sizes summing to m
        k = rng.randrange(kmin, p)
        while m - k < 2 * (p - k) or (p - k == 0 and m != k):
            k += 1
            if k >= p:
                return None
        sizes = [1] * k + comp(m - k, p - k, 2, rng)
        return buildb.classes(sizes, p, rng)
    def lay(p, rng):
        f = rng.random()
        if p == 13:
            if f < 0.6:
                return buildb.classes(rng.choice([(12,) + (1,) * 12, (10, 3) + (1,) * 11, (7, 6) + (1,) * 11, (8, 5) + (1,) * 11, (6, 5, 3) + (1,) * 10, (6, 3, 3, 3) + (1,) * 9, (2,) * 11 + (1, 1)]), 13, rng)
        if p == 17:
            if f < 0.6:
                return buildb.classes(rng.choice([(8,) + (1,) * 16, (6, 3) + (1,) * 15, (5, 4) + (1,) * 15, (4, 3, 3) + (1,) * 14, (2,) * 7 + (1,) * 10]), 17, rng)
        if p == 19:
            if f < 0.6:
                return buildb.classes(rng.choice([(6,) + (1,) * 18, (4, 3) + (1,) * 17, (2,) * 5 + (1,) * 14, (3, 3, 2) + (1,) * 16]), 19, rng)
        if f < 0.8:
            return [rng.randrange(rng.choice([1, 2, 3])) for _ in range(24)]
        return [rng.randrange(p) for _ in range(24)]
    n1 = 0; nbad0 = 0; bymod = {}
    for trial in range(900):
        mods = rng.choice([[13, 17], [13, 19], [13, 17, 19], [169, 17], [17, 19]])
        res = []
        for q in mods:
            if q == 169:
                f = rng.choice([((13, 11), [(1,) * 13, None]), ((24,), [(12,) + (1,) * 12]), ((13, 11), [(1,) * 13, (1,) * 11]), ((20, 4), [(8,) + (1,) * 12, None]), ((24,), [(2,) * 11 + (1, 1)])])
                res.append(two_level(f[0], f[1], 13, rng))
            else:
                res.append(lay(q, rng))
        B, n = buildb.combine(res, mods)
        sets, h = cntb.bad_sets(B, n, nonzero_only=False)
        tot_nz = sum(int((s != 0).sum()) for d, (c, s) in sets.items())
        tot_any = sum(len(c) for d, (c, s) in sets.items())
        assert tot_nz == 0, (B, n)
        n1 += 1; nbad0 += 1 if tot_any else 0
        bymod[n] = bymod.get(n, 0) + 1
    print('Proposition B24, moduli without 7 and 11:', n1, 'multisets by modulus', dict(sorted(bymod.items())), ';', nbad0, 'of them have a signing (of sum 0) bad at some divisor > 1;',
          'asserted: no signing outside sum 0 is bad at any divisor > 1: no assertion failed')
    # 7 and 11 with live levels, divisors prime to 77 only
    n2 = 0; n2a = 0; kinds = {}
    for trial in range(600):
        big = trial % 2 == 0
        r7 = buildb.classes(rng.choice(list(L7) + [(18, 1, 1, 1, 1, 1, 1), (15, 4, 1, 1, 1, 1, 1)]), 7, rng)
        f = rng.random()
        if f < 0.4:
            # the kind 13 with cofactor 11: ((12,1^12); 0) at 13, the single elements in one class modulo 11
            perm = list(range(24)); rng.shuffle(perm)
            a13 = [0] * 12 + list(range(1, 13))
            a11 = ([0, 0] + list(range(1, 11)) if rng.random() < 0.5 else [1, 1, 1] + list(range(2, 11))) + [0] * 12
            r13 = [None] * 24; r11 = [None] * 24
            for pos, j in enumerate(perm):
                r13[j] = a13[pos]; r11[j] = a11[pos]
            kind = '13 with cofactor 11'
        elif f < 0.7:
            r11 = buildb.classes(rng.choice([(4,) + (2,) * 10, (14,) + (1,) * 10, (9, 6) + (1,) * 9]), 11, rng); r13 = lay(13, rng); kind = 'forms of 11, 13 laid'
        else:
            r11 = [rng.randrange(11) for _ in range(24)] if rng.random() < 0.5 else buildb.classes((3, 3) + (2,) * 9, 11, rng); r13 = lay(13, rng); kind = 'other'
        if big:
            res, mods = [r7, r11, r13, lay(17, rng)], [7, 11, 13, 17]; divs = [13, 17, 221]
        else:
            res, mods = [r7, r11, r13], [7, 11, 13]; divs = [13]
        B, n = buildb.combine(res, mods)
        sets, h = cntb.bad_sets(B, n, divs=divs, nonzero_only=True)
        assert all(len(c) == 0 for d, (c, s) in sets.items()), (B, n)
        n2 += 1
        if not big:
            r = cntb.analyse(B, n)
            if r['a'] > 0:
                n2a += 1
            kinds[kind] = max(kinds.get(kind, 0), r['perd'].get(143, 0))
    print('Proposition B24, 7 and 11 with live levels:', n2, 'multisets on Z_1001 (divisor 13) and Z_17017 (divisors 13, 17, 221); asserted: no signing outside sum 0 is bad at a divisor prime to 3·5·7·11: no assertion failed;',
          'of those on Z_1001,', n2a, 'have A(B) not empty; the largest number outside sum 0 bad at 143, by family:', kinds)

if mode == 'm24':
    nt = 0; nlive = 0; nnon = 0; best = 0
    for trial in range(300):
        which = rng.choice(['23', '23', '29', '31'])
        if which == '23':
            mods = [5, 7, 11, 23]
            f = rng.random()
            if f < 0.4:
                r23 = buildb.classes((2,) + (1,) * 22, 23, rng)          # a live level of 23
            elif f < 0.6:
                r23 = [rng.randrange(23) for _ in range(24)]
            else:
                r23 = [rng.randrange(rng.choice([1, 2, 3])) for _ in range(24)]
            extra = r23
        else:
            p = int(which)
            mods = [5, 7, 11, p]
            extra = [rng.randrange(rng.choice([1, 2, p])) for _ in range(24)]
        lst = rng.choice(buildb.HEAVY[:5]) if rng.random() < 0.7 else None
        r5 = buildb.classes(lst, 5, rng) if lst else [rng.randrange(rng.choice([1, 2, 5])) for _ in range(24)]
        r7 = buildb.classes(rng.choice(list(L7)), 7, rng) if rng.random() < 0.7 else [rng.randrange(3) for _ in range(24)]
        r11 = buildb.classes((4,) + (2,) * 10, 11, rng) if rng.random() < 0.6 else [rng.randrange(2) for _ in range(24)]
        B, n = buildb.combine([r5, r7, r11, extra], mods)
        n0 = 385
        B0 = [b % n0 for b in B]
        r = cntb.analyse(B, n); r0 = cntb.analyse(B0, n0)
        assert np.array_equal(r['_N'], r0['_N']), (B, n)
        nt += 1; best = max(best, r['Nprime'])
        if which == '23' and len(set(extra)) == 23:
            nlive += 1
        if r['Nprime'] > 0:
            nnon += 1
    print('Remark M24:', nt, 'multisets on Z_8855 = Z_(385·23), Z_11165 = Z_(385·29), Z_11935 = Z_(385·31);', nlive, 'with a live level of 23;', nnon, 'with N′ not empty; largest N′', best,
          '; asserted: N′(B) is the same SET of signings as N′ of B reduced modulo 385: no assertion failed')
