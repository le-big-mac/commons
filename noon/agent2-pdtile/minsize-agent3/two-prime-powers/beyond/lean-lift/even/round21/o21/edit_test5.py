"""one-off, after the referee's report: test_o21d.py = test_o21c.py with the assertions of the statements added after
the report (the referee's E1, E2, E3, E4, E6) and three families: h5s7, r1533, ref5"""
s = open('test_o21c.py').read()
def rep(a, b):
    global s
    assert s.count(a) == 1, a
    s = s.replace(a, b)
rep("import lib19, ref17, setm19, tab21\n", "import lib19, ref17, setm19, tab21, tab21d\n")
rep("""reduced to a modulus without 3, without 5 or without 7, with at most two residues changed).\"\"\"""", """reduced to a modulus without 3, without 5 or without 7, with at most two residues changed).
After the referee's report (test_o21d.py): the assertions of E1, E2, E3, E4, E6 (the last print lines name them) and
the families h5s7 (3-split (19,1,1), heavy at 5, at 7 one full group with single elements that holds all of B, mostly
(11,5,1^5)), r1533 (3-split (15,3,3); modulo 5 the class of fifteen with one class of three in classes of even size),
ref5 (the referee's multiset on Z_969969, or reduced, with at most two residues changed).\"\"\"""")
rep("""['tree', 'pic', 'kind', 'lev7', 'ns7', 'd20', 'c133', 'lev11', 'd20b', 'picred']""", """['tree', 'pic', 'kind', 'lev7', 'ns7', 'd20', 'c133', 'lev11', 'd20b', 'picred', 'h5s7', 'r1533', 'ref5']""")
rep("""EXTRA = {'c133': gen_c133, 'lev11': gen_lev11, 'd20b': gen_d20b, 'picred': gen_picred}""", """REF5 = [36008, 42679, 64351, 68845, 159901, 254050, 260001, 408163, 479407, 508060, 561478, 612535, 734839, 750127, 756079, 757792, 769510, 833266, 836878, 878476, 879763]
def gen_ref5():
    n = 969969 // rng.choice([1, 1, 19, 17, 17 * 19]); B = [b % n for b in REF5]
    for _ in range(rng.choice([0, 1, 1, 2])):
        q = rng.choice([p for p in (3, 7, 11, 13, 17, 19) if n % p == 0]); t = rng.randrange(m)
        setres(B, n, t, q, B[rng.randrange(m)] % q if rng.random() < 0.8 else rng.randrange(q))
    return B, n
def gen_h5s7():
    ps = [3, 5, 7] + rng.choice([[], [11], [11, 13], [13], [11, 13, 17]]); n = 1
    for p in ps: n *= p
    sizes = rng.choice([[11, 5, 1, 1, 1, 1, 1]] * 4 + [[9, 7, 1, 1, 1, 1, 1], [11, 3, 3, 1, 1, 1, 1], [9, 5, 3, 1, 1, 1, 1], [7, 7, 3, 1, 1, 1, 1], [12, 4, 1, 1, 1, 1, 1], [10, 6, 1, 1, 1, 1, 1], [9, 3, 3, 3, 1, 1, 1]])
    order = rng.sample(range(m), m); r7, blocks = by_sizes(7, sizes, order)
    pool = blocks[0] if rng.random() < 0.7 else list(range(m)); six = rng.sample(pool, 6); S3, S5 = six[:2], six[2:]
    r3 = {t: 0 for t in range(m)}; r3[S3[0]] = 1; r3[S3[1]] = 2
    cols = [r3, single_digits(5, S5), r7]
    for q in ps[3:]:
        avoid = set(S3) | set(S5) if rng.random() < 0.7 else set(); cand = [t for t in range(m) if t not in avoid]
        cols.append(single_digits(q, rng.sample(cand, q - 1)) if rng.random() < 0.8 and len(cand) >= q - 1 else {t: rng.randrange(q) for t in range(m)})
    return [lib19.crt([c[t] for c in cols], ps) for t in range(m)], n
def gen_r1533():
    ps = [3, 5] + rng.choice([[], [7], [7], [7, 11]]); n = 1
    for p in ps: n *= p
    order = rng.sample(range(m), m); r3 = {t: (0 if k < 15 else 1 if k < 18 else 2) for k, t in enumerate(order)}
    e18 = order[:18]; rng.shuffle(e18); sizes = rng.choice([[4, 4, 4, 4, 2], [4, 4, 4, 4, 2], [6, 4, 4, 2, 2], [8, 4, 2, 2, 2], [6, 6, 2, 2, 2]]); cls = rng.sample(range(5), 5); r5 = {}; pos = 0
    for c, sz in zip(cls, sizes):
        for t in e18[pos:pos + sz]: r5[t] = c
        pos += sz
    c5 = rng.randrange(5)
    for t in order[18:]: r5[t] = c5 if rng.random() < 0.9 else rng.randrange(5)
    if rng.random() < 0.3: r5 = {t: rng.randrange(5) for t in range(m)}
    cols = [r3, r5]
    for p in ps[2:]: cols.append({t: (0 if rng.random() < 0.8 else rng.randrange(p)) for t in range(m)} if rng.random() < 0.6 else {t: rng.randrange(p) for t in range(m)})
    return [lib19.crt([c[t] for c in cols], ps) for t in range(m)], n
EXTRA = {'c133': gen_c133, 'lev11': gen_lev11, 'd20b': gen_d20b, 'picred': gen_picred, 'h5s7': gen_h5s7, 'r1533': gen_r1533, 'ref5': gen_ref5}""")
rep("""stat = {'c21a_any': 0,""", """stat = {'e1_heavy': 0, 'e2': 0, 'e2_1151': 0, 'r1533': 0, 'e3_h7': 0, 'e3_not7': 0, 'e6': 0, 'o3_other': 0, 'c21a_any': 0,""")
rep("""mx = {'cnt_no3': 0,""", """mx = {'II_1533': 0, 'cnt_1533': 0, 'ND_no5_h7': 0, 'cnt_no5_not7': 0, 'N7_o3_other': 0, 'cnt_o3_other': 0, 'cnt_no3': 0,""")
rep("""    nN = 2 * int(pc['N'].sum()); assert nN <= tab21.N21, (B, n); mx['N'] = max(mx['N'], nN)
""", """    nN = 2 * int(pc['N'].sum()); assert nN <= tab21.N21, (B, n); mx['N'] = max(mx['N'], nN)
    assert nN <= 62702, ('E1', B, n, nN)
""")
rep("""        if not h7: assert n7 <= 10398, (B, n); mx['not7_N7'] = max(mx['not7_N7'], n7)
""", """        if not h7: assert n7 <= 10398, (B, n); mx['not7_N7'] = max(mx['not7_N7'], n7)
        if h7 and (h5 or n % 5):          # E1: N_7(B) = E_7(B)
            assert n7 == 12870, ('E1: N_7 = E_7', B, n, n7); stat['e1_heavy'] += 1
        if h5 and len(fulls) == 1 and fulls[0][1] == 0 and 1 in fulls[0][0]:          # E2: N_7(B) = {bad at 7^l}
            assert n7 == tab21d.pure7(fulls[0][0]) == first7, ('E2', B, n, n7, fulls); stat['e2'] += 1
            stat['e2_1151'] += fulls[0][0] == (11, 5, 1, 1, 1, 1, 1)
""")
rep("""    for p, bd in ((3, 62838), (5, 199102), (7, 234708)):          # Corollary P""", """    for p, bd in ((3, 62702), (5, 198864), (7, 234708)):          # Corollary P with E1 and E3""")
rep("""        N, II, III = tab21.row(split)
""", """        N, II, III = tab21d.row_d(split)          # E1 and E4
        if split == (15, 3, 3): stat['r1533'] += 1; mx['II_1533'] = max(mx['II_1533'], 2 * int(pc['II'].sum())); mx['cnt_1533'] = max(mx['cnt_1533'], cnt)
""")
rep("""    if n % 5: assert nprime <= 128, ('Lemma N20 (a)', B, n, nprime)
""", """    if n % 5: assert nprime <= 128, ('Lemma N20 (a)', B, n, nprime)
    if n % 5 and h7:          # E3
        stat['e3_h7'] += 1; mx['ND_no5_h7'] = max(mx['ND_no5_h7'], nprime)
        assert nprime <= 26 and not (pd['live'].get(7) and pd[7].any()), ('E3, heavy at 7', B, n, nprime)
    if n % 5 and not h7:
        stat['e3_not7'] += 1; mx['cnt_no5_not7'] = max(mx['cnt_no5_not7'], cnt); assert cnt <= 196494, ('E3, not heavy at 7', B, n, cnt)
""")
rep("""                    assert not a5 and a7 <= 756 and (a7 == 0 or t in cl13) and npt <= 876, ('Lemma C21 (b), every b', B, n, t, a5, a7, npt)
""", """                    assert not a5 and a7 <= 756 and (a7 == 0 or t in cl13) and npt <= 876, ('Lemma C21 (b), every b', B, n, t, a5, a7, npt)
                    assert a7 == 0 or (t in cl13 and t not in S5 and S5 <= set(cl13)), ('E6', B, n, t, a7); stat['e6'] += a7 > 0
""")
rep("""            assert (l7 is None or 2 * int(pc[7].sum()) <= 9320) and cnt <= 244960, ('Lemma C21 (a)', B, n, cnt)
""", """            assert (l7 is None or 2 * int(pc[7].sum()) <= 9320) and cnt <= 244960, ('Lemma C21 (a)', B, n, cnt)
            stat['o3_other'] += 1; mx['cnt_o3_other'] = max(mx['cnt_o3_other'], cnt); mx['N7_o3_other'] = max(mx['N7_o3_other'], 2 * int(pc[7].sum()) if l7 is not None else 0)
            assert (l7 is None or 2 * int(pc[7].sum()) <= 9240) and cnt <= 244880, ('E2', B, n, cnt)
""")
rep("""print('  the largest met:',""", """print('  ADDED AFTER THE REPORT, asserted: E1: |N(B)| <= 62702 in every multiset, and |N_7(B)| = 12870 if heavy at 7 and (heavy at 5 or the modulus prime to 5): %d multisets; E2: heavy at 5 and the first live level of 7 one full group with a single element that holds all of B: |N_7(B)| = the number of signings with seven equal sums: %d multisets (%d of them with (11,5,1^5), where it is 9240); (O3) with another structure of 7: |N_7(B)| <= 9240 and count <= 244880: %d multisets, the largest met: |N_7(B)| %d, count %d' % (stat['e1_heavy'], stat['e2'], stat['e2_1151'], stat['o3_other'], mx['N7_o3_other'], mx['cnt_o3_other']))
print('  ADDED AFTER THE REPORT, asserted: E3: moduli prime to 5: count <= 198864; under (19,1,1), heavy at 7: N_7(D) empty and |N\\'(D)| <= 26: %d multisets, the largest |N\\'(D)| met %d; not heavy at 7: count <= 196494: %d multisets, the largest count met %d; E4 with E1: every row with 62702 for 62838, the row (15,3,3) with II <= 127472 and count <= 208790: %d multisets of that split, the largest met: II %d, count %d; E6: under Lemma C21\\'s structure N_7(D) empty unless b lies in the class of thirteen and in T_5 and S_5 lies in the class of thirteen: sets D with N_7(D) not empty met: %d' % (stat['e3_h7'], mx['ND_no5_h7'], stat['e3_not7'], mx['cnt_no5_not7'], stat['r1533'], mx['II_1533'], mx['cnt_1533'], stat['e6']))
print('  the largest met:',""")
open('test_o21d.py', 'w').write(s)
