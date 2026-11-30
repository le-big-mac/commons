"""one-off: test_o21b.py = test_o21.py with the family c133 and the assertions of Lemma C21"""
s = open('test_o21.py').read()
def rep(a, b):
    global s
    assert s.count(a) == 1, a
    s = s.replace(a, b)
rep("""Lemma S21, Theorem O) on multisets""", """Lemma S21, Lemma C21, Theorem O; this is test_o21.py with the family c133 and the assertions of Lemma C21 added) on multisets""")
rep("""5, the twenty elements D rich at 7 or at 5).\"\"\"""", """5, the twenty elements D rich at 7 or at 5), c133 (3-split (19,1,1), heavy at 5, the classes (13,3,1^5) modulo 7,
single structures or near ones at 11, 13, 17, 19; S_3 and S_5 mostly inside the class of thirteen).\"\"\"""")
rep("""['tree', 'pic', 'kind', 'lev7', 'ns7', 'd20']""", """['tree', 'pic', 'kind', 'lev7', 'ns7', 'd20', 'c133']""")
rep("""stat = {'all': 0,""", """def gen_c133():
    ps = [3, 5, 7] + rng.choice([[], [11], [11, 13], [13], [11, 13, 17], [11, 13, 17, 19], [17], [11, 17]]); n = 1
    for p in ps: n *= p
    order = rng.sample(range(m), m); r7, blocks = by_sizes(7, [13, 3, 1, 1, 1, 1, 1], order)
    pool = blocks[0] if rng.random() < 0.7 else list(range(m)); six = rng.sample(pool, 6)
    if rng.random() < 0.15: six[0] = rng.choice(blocks[1])
    S3, S5 = six[:2], six[2:]
    r3 = {t: 0 for t in range(m)}; r3[S3[0]] = 1; r3[S3[1]] = 2
    cols = [r3, single_digits(5, S5), r7]
    for q in ps[3:]:
        r = rng.random(); avoid = set(S3) | set(S5) if rng.random() < 0.7 else set()
        cand = [t for t in range(m) if t not in avoid]
        if r < 0.75 and len(cand) >= q - 1: cols.append(single_digits(q, rng.sample(cand, q - 1)))
        elif r < 0.9 and m - q - 1 >= 1: cols.append(by_sizes(q, [m - q - 1, 3] + [1] * (q - 2))[0])
        else: cols.append({t: rng.randrange(q) for t in range(m)})
    return [lib19.crt([c[t] for c in cols], ps) for t in range(m)], n
stat = {'c133': 0, 'h5not7_other': 0, 'all': 0,""")
rep("""mx = {'N': 0,""", """mx = {'cnt_c133': 0, 'cnt_h5not7_other': 0, 'D7_c133': 0, 'ND_c133': 0, 'N': 0,""")
rep("""    fam = rng.choice(FAMS); B, n = gen(fam);""", """    fam = rng.choice(FAMS); B, n = gen_c133() if fam == 'c133' else gen(fam);""")
rep("""        assert cnt <= 246038, ('Theorem O', B, n, cnt)""", """        assert cnt <= 245760, ('Theorem O', B, n, cnt)""")
rep("""    elif not h7: stat['h5not7'] += 1; assert cnt <= 246038, (B, n, cnt); mx['cnt_h5not7'] = max(mx['cnt_h5not7'], cnt)
""", """    elif not h7:
        stat['h5not7'] += 1; assert cnt <= 246038, (B, n, cnt); mx['cnt_h5not7'] = max(mx['cnt_h5not7'], cnt)
        l7 = min(pc['live'][7]) if pc['live'].get(7) else None
        if l7 is not None and pc['live'][7][l7] == [((13, 3, 1, 1, 1, 1, 1), 0)]:          # Lemma C21 (b)
            stat['c133'] += 1; mx['cnt_c133'] = max(mx['cnt_c133'], cnt)
            assert 2 * int(pc[7].sum()) == 10296, ('Lemma C21: N_7(B)', B, n)
            d7 = 2 * int((pd[7] & ~F0).sum()) if pd['live'].get(7) else 0; mx['D7_c133'] = max(mx['D7_c133'], d7); mx['ND_c133'] = max(mx['ND_c133'], nprime)
            assert d7 <= 756 and nprime <= 876 and cnt <= 245760, ('Lemma C21 (b)', B, n, d7, nprime, cnt)
        else:                                                                               # Lemma C21 (a)
            stat['h5not7_other'] += 1; mx['cnt_h5not7_other'] = max(mx['cnt_h5not7_other'], cnt)
            assert (l7 is None or 2 * int(pc[7].sum()) <= 9320) and cnt <= 244960, ('Lemma C21 (a)', B, n, cnt)
""")
rep("""print('  the largest met:',""", """print('  Lemma C21: 3-split (19,1,1), heavy at 5, the first live level of 7 is ((13,3,1^5); 0): %d multisets (asserted in each: |N_7(B)| = 10296, |N_7(D) outside sum 0| <= 756, |N\\'(D)| <= 876, count <= 245760; the largest met: count %d, |N_7(D) outside sum 0| %d, |N\\'(D)| %d); heavy at 5, not at 7, another structure of 7: %d multisets (asserted in each: |N_7(B)| <= 9320, count <= 244960; the largest count met: %d)' % (stat['c133'], mx['cnt_c133'], mx['D7_c133'], mx['ND_c133'], stat['h5not7_other'], mx['cnt_h5not7_other']))
print('  the largest met:',""")
rep("""outside the setting M count <= 246038;""", """outside the setting M count <= 245760;""")
open('test_o21b.py', 'w').write(s)
