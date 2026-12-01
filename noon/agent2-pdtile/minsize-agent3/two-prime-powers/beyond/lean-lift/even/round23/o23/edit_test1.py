"""Role O23.  One-off edit of test_o23.py: the family d22c and the assertions of Lemma N22c (every multiset D of
twenty-two elements that is counted).  The first version is kept as test_o23.first-version.py."""
s = open('test_o23.py').read()
def rep(old, new, cnt=1):
    global s
    assert s.count(old) == cnt, (old, s.count(old)); s = s.replace(old, new)
rep('''multiset reduced to a modulus without 3, without 5 or without 7, at most two residues changed)."""''',
    '''multiset reduced to a modulus without 3, without 5 or without 7, at most two residues changed), d22c (3-split
(21,1,1), not heavy at 5 as a rule: D with two levels of 5 on a modulus with 25, classes modulo 5 among those with
the largest bound of tb, the classes of at least five elements split modulo 25; or D with a full group of 7 without
a single element, (4,3^6) and others, the residues modulo 5 constant on the classes modulo 7 as a rule).
Added with the family d22c: the assertions of Lemma N22c for every D counted (the last print line names them)."""''')
rep("'d22', 'd22b', 'r1733', 'picred']", "'d22', 'd22b', 'r1733', 'picred', 'd22c']")
rep('''GEN = {'tree': gen_tree,''', '''def gen_d22c():
    order = rng.sample(range(m), m); u1, u2 = order[0], order[1]; rest = [t for t in order if t != u2]
    r3 = {t: 0 for t in range(m)}; r3[u1] = 1; r3[u2] = 2
    if rng.random() < 0.5:
        n = 3 * 25 * rng.choice([1, 1, 7]); sizes = rng.choice([[8, 5, 5, 2, 2], [11, 5, 2, 2, 2], [9, 7, 2, 2, 2], [10, 6, 2, 2, 2], [10, 4, 4, 2, 2], [12, 4, 2, 2, 2], [14, 2, 2, 2, 2], [7, 5, 4, 4, 2], [6, 6, 6, 2, 2]])
        rng.shuffle(rest); cls = rng.sample(range(5), 5); r25 = {}; pos = 0
        for cc, sz in zip(cls, sizes):
            bl = rest[pos:pos + sz]; pos += sz; dg = rng.randrange(5)
            if sz >= 5:
                k = rng.random(); sub = comp(sz, 5, 1) if k < 0.4 else [sz - 4, 1, 1, 1, 1] if sz % 2 else [sz - 8, 2, 2, 2, 2] if sz >= 10 else comp(sz, 5, 1)
                digs = rng.sample(range(5), 5); p2 = 0
                for dd, ss in zip(digs, sub):
                    for t in bl[p2:p2 + ss]: r25[t] = cc + 5 * dd
                    p2 += ss
            else:
                for t in bl: r25[t] = cc + 5 * dg
        r25[u2] = r25[u1] if rng.random() < 0.7 else rng.randrange(25)
        cols = [r3, r25]; ms = [3, 25]
        if n % 7 == 0: cols.append({t: (0 if rng.random() < 0.8 else rng.randrange(7)) for t in range(m)}); ms.append(7)
    else:
        n = 105; sizes = rng.choice([[4, 3, 3, 3, 3, 3, 3], [4, 3, 3, 3, 3, 3, 3], [5, 5, 4, 2, 2, 2, 2], [7, 5, 2, 2, 2, 2, 2], [8, 4, 2, 2, 2, 2, 2], [10, 2, 2, 2, 2, 2, 2], [13, 4, 1, 1, 1, 1, 1], [6, 4, 4, 2, 2, 2, 2]])
        r7 = lay(rest, u1, u2, 7, sizes, 0.6); r5 = {}; byc = {}
        for t in rest: byc.setdefault(r7[t], []).append(t)
        allsame = rng.random() < 0.4; c5 = rng.randrange(5)
        for bl in byc.values():
            if not allsame: c5 = rng.randrange(5)
            for t in bl: r5[t] = c5 if rng.random() < 0.95 else rng.randrange(5)
        r5[u2] = rng.randrange(5); cols = [r3, r5, r7]; ms = [3, 5, 7]
    return [lib19.crt([c[t] for c in cols], ms) for t in range(m)], n
GEN = {'d22c': gen_d22c, 'tree': gen_tree,''')
rep("'D', 'D_E5', 'r1733', 'u2_in_S5')}", "'D', 'D_E5', 'r1733', 'u2_in_S5', 'D_two5', 'D_nosingle7', 'D_43')}")
rep("'cnt_no3', 'II_1733', 'N_not5')}", "'cnt_no3', 'II_1733', 'N_not5', 'D5out', 'D5out_higher', 'D7out_level', 'D7out', 'D7out_nosingle')}")
rep('''DTAB = {11: tab23.D11, 13: tab23.D13, 17: tab23.D17, 19: tab23.D19}''', '''DTAB = {11: tab23.D11, 13: tab23.D13, 17: tab23.D17, 19: tab23.D19}
T5D = {(tuple(sorted(groups)), R): v for (groups, R), v in tab23.T5P_22.items()}''')
rep('''    d7 = twice(pd[7] & ~F0) if pd['live'].get(7) else 0
''', '''    d7 = twice(pd[7] & ~F0) if pd['live'].get(7) else 0
    # Lemma N22c, for every D
    lev5out = sorted(i for i, v in pd['pure5'].items() if (v & ~F0).any())
    n5out = twice(pd[5] & ~F0) if pd['live'].get(5) else 0; mx['D5out'] = max(mx['D5out'], n5out)
    if lev5out:
        i0 = lev5out[0]; key = struct5(pd['live'][5][i0], 22)
        assert twice(pd['pure5'][i0] & ~F0) <= (T5D[key] if key is not None else 0) <= tab23.PURE5_22, ('Lemma N22c: the lowest level of 5', B, n)
        if len(lev5out) > 1:
            higher = np.zeros(len(F0), bool)
            for i in lev5out[1:]: higher |= pd['pure5'][i] & ~F0
            sz5 = lib19.sizes(D, 5 ** i0); stat['D_two5'] += 1; mx['D5out_higher'] = max(mx['D5out_higher'], twice(higher))
            assert min(sz5) >= 2 and twice(higher) <= tab23.tb(sz5) <= tab23.TMAX_22, ('Lemma N22c: the higher levels of 5', B, n, sz5, twice(higher))
    assert n5out <= tab23.N5_22, ('Lemma N22c: N_5(D)', B, n, n5out)
    assert len(pd['live'].get(7, {})) <= tab23.LIVE7_22
    for a, v in pd['L7'].items():
        ca = twice(v & ~F0); fl = pd['live'][7][a]; sing = [f for f in fl if 1 in f[0]]; mx['D7out_level'] = max(mx['D7out_level'], ca)
        if not sing:
            assert len(fl) == 1; stat['D_nosingle7'] += 1; stat['D_43'] += fl[0][0] == (4, 3, 3, 3, 3, 3, 3); mx['D7out_nosingle'] = max(mx['D7out_nosingle'], ca)
        assert ca <= (min(tab23.T7_22[f] for f in sing) if sing else tab23.T7_22[fl[0]]) <= tab23.PL7_22, ('Lemma N22c: one level of 7', B, n, a, ca, fl)
    mx['D7out'] = max(mx['D7out'], d7); assert d7 <= tab23.LIVE7_22 * tab23.PL7_22
    for q in (11, 13, 17, 19):
        if pd['live'].get(q):
            dq = twice(pd[q] & ~F0); mx['D%d' % q] = max(mx['D%d' % q], dq); assert dq <= DTAB[q], ('Lemma N22c at', q, B, n, dq)
    assert nprime <= tab23.N22C, ('Lemma N22c', B, n, nprime)
''')
rep('''        assert nN <= tab23.N23_NOT5 and cnt <= tab23.CASE_NOT5_0 + nprime, ('(O2)', B, n, cnt)''',
    '''        assert nN <= tab23.N23_NOT5 and cnt <= tab23.CASE_NOT5_0 + nprime <= tab23.CASE_NOT5_0 + tab23.N22C == 928450, ('(O2)', B, n, cnt)''')
rep('''print('  the largest met:', mx)''', '''print('  Lemma N22c (every D counted): two levels of 5 with signings outside sum 0: %d multisets D; a level of 7 with signings where no full group has a single element: %d (of them (4,3^6): %d)' % (stat['D_two5'], stat['D_nosingle7'], stat['D_43']))
print('  the largest met:', mx)''')
rep('''another structure of 7: |N_7(B)| <= 34320, count <= 934432')''', '''another structure of 7: |N_7(B)| <= 34320, count <= 934432; Lemma N22c for every D counted: the lowest level of 5 with a signing outside sum 0 has at most the number of Tool 1 for its structure (<= 7692), the higher levels together at most tb of the classes modulo 5^i (<= 2240), and then no class has one element; |N_5(D) outside sum 0| <= 9932; each level of 7 outside sum 0 at most the number of its structure (<= 4380), at most three live levels; |N_q(D) outside sum 0| <= 330, 92, 8, 2; |N\\'(D)| <= 23504; (O2): count <= 928450')''')
open('test_o23.py', 'w').write(s)
