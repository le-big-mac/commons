"""Role O23, after the referee's report.  One-off edit of test_o23.py (the program as returned is kept as
test_o23.as-returned.py): the assertions of the statements added after the report (R2: |N_7(B)| <= 49132 and
|N(B)| <= 199482 if not heavy at 5; R3: the part of N_7(D) that is not pure <= 3432 and |N'(D)| <= 5400 if B is heavy
at 5, (O3) with 934398; R4: the shape (4,3^6) <= 1458, each level of 7 of D <= 3466, the classes modulo 5^i of even
size and the higher levels of 5 <= 544, |N_5(D) outside sum 0| <= 8236, |N'(D)| <= 19066; R5; R6: the row (15,5,3))
and four families: h7n5 (the referee's multiset on Z_35, heavy at 7 and not at 5, with at most two residues modulo 5
changed), ref43 (the referee's twenty-two elements with the classes (4,3^6) modulo 7 as D, on Z_105), r1553 (3-split
(15,5,3), the class of fifteen with the class of three in T18's heavy classes modulo 5), p3r (the referee's multiset
on a modulus prime to 3, reduced, with at most one residue changed)."""
s = open('test_o23.py').read()
def rep(old, new, cnt=1):
    global s
    assert s.count(old) == cnt, (old, s.count(old)); s = s.replace(old, new)
rep("import lib19, ref17, setm19, tab23\n", "import lib19, ref17, setm19, tab23, tab23r\n")
rep("'d22', 'd22b', 'r1733', 'picred', 'd22c']", "'d22', 'd22b', 'r1733', 'picred', 'd22c', 'h7n5', 'ref43', 'r1553', 'p3r']")
rep("GEN = {'d22c': gen_d22c,", '''REF_H7N5 = [4, 4, 4, 9, 11, 11, 11, 11, 14, 18, 18, 19, 24, 25, 25, 25, 25, 29, 32, 32, 32, 32, 34]
REF_D43 = [28, 14, 0, 21, 22, 22, 22, 2, 2, 2, 17, 17, 17, 32, 32, 32, 12, 12, 12, 27, 27, 27]
REF_P3 = [5717712, 6770764, 7599865, 8530555, 11623325, 11783835, 11809270, 12422060, 12713750, 14254075, 17272255, 17287725, 23098075, 23874851, 24863223, 26151125, 26780705, 27064290, 30719360, 33067125, 34744255, 35429680, 35540780]
def gen_h7n5():
    n = 35; B = REF_H7N5[:]
    for _ in range(rng.choice([0, 0, 1, 1, 2])):
        t = rng.randrange(m); setres(B, n, t, 5, B[rng.randrange(m)] % 5 if rng.random() < 0.7 else rng.randrange(5))
    return B, n
def gen_ref43():
    n = 105; D = REF_D43[:]
    if rng.random() < 0.3:
        t = rng.randrange(22); D[t] = lib19.crt([rng.randrange(5), D[t] % 7], [5, 7])
    u1 = rng.randrange(22); x2 = D[rng.randrange(22)] if rng.random() < 0.6 else rng.randrange(35)
    B = [lib19.crt([1 if t == u1 else 0, D[t]], [3, 35]) for t in range(22)] + [lib19.crt([2, x2], [3, 35])]
    return B, n
def gen_r1553():
    order = rng.sample(range(m), m); r3 = {t: (0 if k < 15 else 1 if k < 20 else 2) for k, t in enumerate(order)}
    ps = [3, 5] + rng.choice([[], [], [7]]); n = prod(ps)
    e18 = order[:15] + order[20:]; rng.shuffle(e18); sizes = rng.choice([[4, 4, 4, 4, 2], [4, 4, 4, 4, 2], [6, 4, 4, 2, 2], [8, 4, 2, 2, 2], [6, 6, 2, 2, 2], [10, 2, 2, 2, 2]]); cls = rng.sample(range(5), 5); r5 = {}; pos = 0
    for c, sz in zip(cls, sizes):
        for t in e18[pos:pos + sz]: r5[t] = c
        pos += sz
    c5 = rng.randrange(5)
    for t in order[15:20]: r5[t] = c5 if rng.random() < 0.9 else rng.randrange(5)
    if rng.random() < 0.25: r5 = {t: rng.randrange(5) for t in range(m)}
    cols = [r3, r5]
    for p in ps[2:]: cols.append({t: (0 if rng.random() < 0.8 else rng.randrange(p)) for t in range(m)})
    return [lib19.crt([c[t] for c in cols], ps) for t in range(m)], n
def gen_p3r():
    ps = [5, 7, 11] + rng.choice([[], [13], [13], [17], [13, 19], [23]]); n = prod(ps); B = [b % n for b in REF_P3]
    if rng.random() < 0.5:
        q = rng.choice(ps); t = rng.randrange(m); setres(B, n, t, q, B[rng.randrange(m)] % q if rng.random() < 0.8 else rng.randrange(q))
    return B, n
GEN = {'h7n5': gen_h7n5, 'ref43': gen_ref43, 'r1553': gen_r1553, 'p3r': gen_p3r, 'd22c': gen_d22c,''')
rep("stat = {k: 0 for k in ('all',", "stat = {k: 0 for k in ('r1553', 'h7not5', 'D43', 'r5', 'r5_above', 'all',")
rep("mx = {k: 0 for k in ('N',", "mx = {k: 0 for k in ('II_1553', 'N7_h7not5', 'D43_level', 'K_rest', 'N',")
rep("    assert nN <= (tab23.N23_H5H7 if h5 and h7 else tab23.N23_H5 if h5 else tab23.N23_NOT5), ('Lemma B23, the sum', B, n, nN)\n",
    "    assert nN <= (tab23.N23_H5H7 if h5 and h7 else tab23.N23_H5 if h5 else tab23.N23_NOT5), ('Lemma B23, the sum', B, n, nN)\n    if not h5: assert nN <= tab23r.N23_NOT5_R, ('R2: |N(B)|, not heavy at 5', B, n, nN)\n")
rep("        n7 = twice(pc[7]); mx[7] = max(mx[7], n7); lv7 = sorted(pc['live'][7]); l = lv7[0]; fulls = pc['live'][7][l]\n",
    "        n7 = twice(pc[7]); mx[7] = max(mx[7], n7); lv7 = sorted(pc['live'][7]); l = lv7[0]; fulls = pc['live'][7][l]\n        assert n7 <= tab23r.MAX7R, ('R2: |N_7(B)|', B, n, n7)\n        if h7 and not h5 and n % 5 == 0: stat['h7not5'] += 1; mx['N7_h7not5'] = max(mx['N7_h7not5'], n7)\n")
rep("        N, II, III = tab23.row(split)\n", "        N, II, III = tab23r.row_r(split)\n")
rep("        if split == (17, 3, 3): stat['r1733'] += 1; mx['II_1733'] = max(mx['II_1733'], nII)\n",
    "        if split == (17, 3, 3): stat['r1733'] += 1; mx['II_1733'] = max(mx['II_1733'], nII)\n        if split == (15, 5, 3): stat['r1553'] += 1; mx['II_1553'] = max(mx['II_1553'], nII); assert nII <= tab23r.II1553, ('R6', B, n, nII)\n")
rep("            assert min(sz5) >= 2 and twice(higher) <= tab23.tb(sz5) <= tab23.TMAX_22, ('Lemma N22c: the higher levels of 5', B, n, sz5, twice(higher))\n",
    "            assert min(sz5) >= 2 and twice(higher) <= tab23.tb(sz5) <= tab23.TMAX_22, ('Lemma N22c: the higher levels of 5', B, n, sz5, twice(higher))\n            assert all(c % 2 == 0 for c in sz5) and twice(higher) <= tab23r.TMAX_22R, ('R4: the classes modulo 5^i of even size', B, n, sz5, twice(higher))\n")
rep("    assert n5out <= tab23.N5_22, ('Lemma N22c: N_5(D)', B, n, n5out)\n", "    assert n5out <= tab23.N5_22, ('Lemma N22c: N_5(D)', B, n, n5out)\n    assert n5out <= tab23r.N5_22R, ('R4: N_5(D)', B, n, n5out)\n")
rep("        assert ca <= (min(tab23.T7_22[f] for f in sing) if sing else tab23.T7_22[fl[0]]) <= tab23.PL7_22, ('Lemma N22c: one level of 7', B, n, a, ca, fl)\n",
    "        assert ca <= (min(tab23.T7_22[f] for f in sing) if sing else tab23.T7_22[fl[0]]) <= tab23.PL7_22, ('Lemma N22c: one level of 7', B, n, a, ca, fl)\n        assert ca <= (min(tab23r.T7_22R[f] for f in sing) if sing else tab23r.T7_22R[fl[0]]) <= tab23r.PL7_22R, ('R4: one level of 7', B, n, a, ca, fl)\n        if not sing and fl[0] == tab23r.S43 and ca: stat['D43'] += 1; mx['D43_level'] = max(mx['D43_level'], ca)\n")
rep("    assert nprime <= tab23.N22C, ('Lemma N22c', B, n, nprime)\n", "    assert nprime <= tab23.N22C, ('Lemma N22c', B, n, nprime)\n    assert nprime <= tab23r.N22CR, ('R4', B, n, nprime)\n")
rep("        if pd['live'].get(7): assert twice(pd[7] & ~F0 & ~pure) <= (tab23.N7_19 if u2 not in S5 else 0), ('Lemma E23: the part of N_7(D) that is not pure', B, n)\n",
    "        if pd['live'].get(7): assert twice(pd[7] & ~F0 & ~pure) <= (tab23.N7_19 if u2 not in S5 else 0), ('Lemma E23: the part of N_7(D) that is not pure', B, n)\n        if pd['live'].get(7): krest = twice(pd[7] & ~F0 & ~pure); mx['K_rest'] = max(mx['K_rest'], krest); assert krest <= tab23r.PURE7_19, ('R3: the part of N_7(D) that is not pure', B, n, krest)\n")
rep("        assert nprime <= tab23.D22_E5, ('Lemma E23: N\\'(D)', B, n, nprime)\n", "        assert nprime <= tab23.D22_E5, ('Lemma E23: N\\'(D)', B, n, nprime)\n        assert nprime <= tab23r.D22_E5_R, ('R3: N\\'(D)', B, n, nprime)\n")
rep("        assert nN <= tab23.N23_NOT5 and cnt <= tab23.CASE_NOT5_0 + nprime <= tab23.CASE_NOT5_0 + tab23.N22C == 928450, ('(O2)', B, n, cnt)\n",
    "        assert nN <= tab23.N23_NOT5 and cnt <= tab23.CASE_NOT5_0 + nprime <= tab23.CASE_NOT5_0 + tab23.N22C == 928450, ('(O2)', B, n, cnt)\n        assert cnt <= tab23r.CASE_NOT5_0_R + nprime <= tab23r.CASE_NOT5_0_R + tab23r.N22CR == 923980, ('R2, R4: (O2)', B, n, cnt)\n")
rep("            assert d7 <= 2772 and nprime <= tab23.D22_153 and cnt <= tab23.CASE_O3_153, ('Lemma C23 (b), (O3)', B, n, d7, nprime, cnt)\n",
    "            assert d7 <= 2772 and nprime <= tab23.D22_153 and cnt <= tab23.CASE_O3_153, ('Lemma C23 (b), (O3)', B, n, d7, nprime, cnt)\n            T7r = set([c for c in lib19.classes(B, 7 ** l7).values() if len(c) == 15][0]); stat['r5'] += 1\n            if cnt > tab23r.CASE_153_EMPTY: stat['r5_above'] += 1; assert S3 <= T7r and not (S3 & S5) and S5 <= T7r, ('R5', B, n, cnt)\n            else: pass\n")
rep("            assert n7 <= tab23.THIRD7H and cnt <= tab23.CASE_O3_OTHER, ('(O3), another structure of 7', B, n, n7, cnt)\n",
    "            assert n7 <= tab23.THIRD7H and cnt <= tab23.CASE_O3_OTHER, ('(O3), another structure of 7', B, n, n7, cnt)\n            assert cnt <= tab23r.CASE_O3_OTHER_R, ('R3: (O3), another structure of 7', B, n, cnt)\n")
rep("print('  the largest met:', mx)", '''print('  ADDED AFTER THE REPORT, asserted in every multiset: R2: |N_7(B)| <= 49132, and |N(B)| <= 199482 if not heavy at 5 (heavy at 7, not heavy at 5, 5 in the modulus: %d multisets, the largest |N_7(B)| met %d); R3: B heavy at 5: the part of N_7(D) that is not pure <= 3432 (the largest met %d) and |N\\'(D)| <= 5400; (O3) with another structure of 7: count <= 934398; R4 (every D counted): each level of 7 outside sum 0 <= the number of its structure with 1458 at (4,3^6) (<= 3466; D with signings at (4,3^6): %d, the largest number met %d); the higher levels of 5: all classes modulo 5^i of even size and at most 544; |N_5(D) outside sum 0| <= 8236; |N\\'(D)| <= 19066; (O2): count <= 904914 + |N\\'(D)| and <= 923980; R5: ((15,3,1^5); 0) with a count above 933720 (%d of %d multisets of that structure): S_3 in T_7 and in T_5, S_5 in T_7; R6: the row (15,5,3) (%d multisets): |II| <= 441590 (the largest met %d), the count <= 753920' % (stat['h7not5'], mx['N7_h7not5'], mx['K_rest'], stat['D43'], mx['D43_level'], stat['r5_above'], stat['r5'], stat['r1553'], mx['II_1553']))
print('  the largest met:', mx)''')
open('test_o23.py', 'w').write(s)
