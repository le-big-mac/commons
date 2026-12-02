s = open('exc22.py').read()
def rep(old, new, cnt=1):
    global s
    assert s.count(old) == cnt, (old[:70], s.count(old)); s = s.replace(old, new)
rep("EXCB = {(10, 4, 4, 2, 2): 2, (10, 6, 2, 2, 2): 2, (12, 4, 2, 2, 2): 4, (14, 2, 2, 2, 2): 560}",
    "EXCB = {(10, 4, 4, 2, 2): 2, (10, 6, 2, 2, 2): 2, (12, 4, 2, 2, 2): 2, (14, 2, 2, 2, 2): 8}")
rep("SUMB = {(10, 4, 4, 2, 2): 7522, (10, 6, 2, 2, 2): 7134, (12, 4, 2, 2, 2): 7242, (14, 2, 2, 2, 2): 7688}",
    "SUMB = {(10, 4, 4, 2, 2): 7522, (10, 6, 2, 2, 2): 7134, (12, 4, 2, 2, 2): 7242, (14, 2, 2, 2, 2): 7128}\nSUMB17 = {(10, 4, 4, 2, 2): 7102, (10, 6, 2, 2, 2): 6714, (12, 4, 2, 2, 2): 6822}")
# every multiset: (e) of referee u22a (a signing of kind 17 leaves none at a power of 7 and |A(A)| <= 94); the like of B24
rep("    assert a15 <= 514, ('Lemma A22', A, n, a15)\n",
    "    assert a15 <= 514, ('Lemma A22', A, n, a15)\n"
    "    # fifth version: Statement 6 (b) (a signing bad at a divisor prime to 3 5 7 11 has sum 0) and (d) (a signing of kind 17: none at a power of 7, |A(A)| <= 94)\n"
    "    cb = [j for j in range(k) if dl[j] % 5 and dl[j] % 7 and dl[j] % 11]\n"
    "    if cb: assert not (Xs[:, cb] == 1).any(), ('Statement 6 (b)', A, n)\n"
    "    if len(d15) and n17: assert pure7 == 0 and a15 <= 94, ('Statement 6 (d)', A, n, a15, pure7)\n")
# pure7 must be known before: move its computation up
rep("    pure7 = 2 * int(Xs[:, [i for i in range(k) if pr[i] == (7,)]].any(axis=1).sum()) if 7 in live else 0\n", "")
rep("    a15 = 2 * int(has15.sum()); res['a'] = a15\n",
    "    a15 = 2 * int(has15.sum()); res['a'] = a15\n    pure7 = 2 * int(Xs[:, [i for i in range(k) if pr[i] == (7,)]].any(axis=1).sum()) if 7 in live else 0\n    n17 = 0\n")
# six lists: Statement 6 (c), (e), (f)
rep("        if nexc:\n            assert a15 <= 350, ('Exc not empty: |A(A)| <= 350', A, n, a15)\n",
    "        if a15 == 514: assert nexc == 0 and npr == PURE[s5] + 514, ('Statement 6 (e)', A, n)\n"
    "        if nexc:   # Statement 6 (c): equal signs on every class of two modulo 5^i; (f): at most 6 signings of Exc with opposite signs on a pair of elements\n"
    "            SE = S[two]\n"
    "            cl2 = [[e for e in range(M) if A[e] % q5 == c] for c in set(b % q5 for b in A)]\n"
    "            for c in cl2:\n"
    "                if len(c) == 2: assert (SE[:, c[0]] == SE[:, c[1]]).all(), ('Statement 6 (c)', A, n)\n"
    "            mxp = max(2 * int((SE[:, a_] != SE[:, b_]).sum()) for a_ in range(M) for b_ in range(a_ + 1, M))\n"
    "            assert mxp <= (6 if s5 == (6, 4, 4, 4, 4) else 2), ('Statement 6 (f)', A, n, mxp)\n"
    "            st['Statement 6 (f): largest number of signings of Exc with opposite signs on one pair of elements, under %s' % (s5,)] = max(st['Statement 6 (f): largest number of signings of Exc with opposite signs on one pair of elements, under %s' % (s5,)], mxp)\n"
    "            assert a15 <= 350, ('Exc not empty: |A(A)| <= 350', A, n, a15)\n")
# four lists: one minimal divisor divisible by 5 for a signing bad at no power of 5, its form; the list (14,2,2,2,2)
rep("        assert nexc <= EXCB[s5], ('four lists: |Exc|', A, n, nexc)\n",
    "        # fifth version: a signing bad at no power of 5 has at most one minimal divisor divisible by 5, of the form of the text\n"
    "        c5d = np.array([d % 5 == 0 for d in dl]); m5 = mins & c5d[None, :]\n"
    "        assert (m5.sum(axis=1)[~has5] <= 1).all(), ('four lists: one minimal divisor divisible by 5', A, n)\n"
    "        for r in np.nonzero(~has5 & (m5.sum(axis=1) == 1))[0]:\n"
    "            j_ = int(np.nonzero(m5[r])[0][0]); f_ = pr[j_]; k5 = expo(dl[j_], 5); a_ = int(sm[r])\n"
    "            if s5[0] == 10: assert f_ == (5, 7) and k5 > i5 and a_ == 2, ('(IV) (b): the form', A, n, dl[j_], a_)\n"
    "            elif s5[0] == 12: assert f_ == (5, 7) and ((k5 == i5 and a_ == 4 and nmins[r] == 1) or (k5 > i5 and a_ in (2, 12))), ('(V) (b): the form', A, n, dl[j_], a_)\n"
    "            else:\n"
    "                ok_ = (f_ == (5, 7) and ((k5 == i5 and a_ in (14, 4) and nmins[r] == 1) or (k5 > i5 and a_ in (2, 12)))) or (f_ == (5, 7, 11) and k5 == i5 and a_ in (4, 14, 6) and nmins[r] == 1) or (f_ == (5, 11) and k5 > i5 and a_ == 6)\n"
    "                assert ok_, ('Statement 7 (b): the form', A, n, dl[j_], a_, int(nmins[r]))\n"
    "                st['(14,2,2,2,2): signings bad at no power of 5 with a minimal divisor of primes %s' % (f_,)] += 2\n"
    "        if s5[0] == 14:   # Statement 7 (referee u22b's): the three kinds, their numbers, the exclusions\n"
    "            assert (nmins <= 2).all(), ('Statement 7: at most two minimal divisors', A, n)\n"
    "            K17, K1311, KX = (((5,), (7, 17)), 10), (((5, 7), (11, 13)), 2), (((5, 11), (7, 13)), 6)\n"
    "            cnt = Counter()\n"
    "            for r in np.nonzero(two)[0]:\n"
    "                kind = (tuple(sorted(pr[i] for i in np.nonzero(mins[r])[0])), int(sm[r]))\n"
    "                assert kind in (K17, K1311, KX), ('Statement 7: the kinds', A, n, kind)\n"
    "                cnt[kind] += 2\n"
    "            assert cnt[K17] <= 2 and cnt[K1311] <= 2 and cnt[KX] <= 8, ('Statement 7: the numbers', A, n, dict(cnt))\n"
    "            if cnt[KX]: assert cnt[K17] == 0 and cnt[K1311] == 0, ('Statement 7: the exclusions', A, n, dict(cnt))\n"
    "            assert (has15[two]).all(), ('Statement 7: Exc inside A(A)', A, n)\n"
    "            for kk in (K17, K1311, KX):\n"
    "                if cnt[kk]: st['(14,2,2,2,2): multisets with the kind %s' % (kk,)] += 1\n"
    "            if cnt[K17] and cnt[K1311]: st['(14,2,2,2,2): multisets with the kinds 17 and 13 11 together'] += 1\n"
    "            assert np.isin(sm[hi], (2, 6, 12)).all(), ('class of fourteen: |sum| above level i', A, n)\n"
    "        if s5 in SUMB17 and (two & has5).any(): assert a15 <= 94 and npr + nexc <= SUMB17[s5], ('the first kind: the sums', A, n, npr, nexc, a15)\n"
    "        assert nexc <= EXCB[s5], ('four lists: |Exc|', A, n, nexc)\n")
# named: the referees' multisets, N22's two, the first kind at 25
rep("    A = build([c25, c7c, c13b, c11b], [25, 7, 13, 11]); out.append(('minimal divisors 175 and 143 under (10,4,4,2,2), Z_25025', A, 25025))\n    return out\n",
    "    A = build([c25, c7c, c13b, c11b], [25, 7, 13, 11]); out.append(('minimal divisors 175 and 143 under (10,4,4,2,2), Z_25025', A, 25025))\n"
    "    # ---- ADDED AFTER THE REPORTS (fifth version)\n"
    "    out.append(('referee u22b: (14,2,2,2,2) with |Exc| = 8, Z_25025', [1078, 3500, 4004, 4851, 4851, 5075, 6650, 7777, 7777, 8225, 8360, 8503, 9800, 14795, 15225, 16800, 17655, 18375, 19950, 20229, 21525, 24090], 25025))\n"
    "    out.append(('referee u22b: (14,2,2,2,2) with the kinds 17 and 13 11 together, Z_425425', [5551, 67977, 71435, 95480, 129220, 130403, 168630, 173355, 187005, 192829, 200655, 201025, 238425, 268576, 271502, 274428, 275825, 277354, 313040, 313225, 350625, 388025], 425425))\n"
    "    out.append(('referee u22a: a least divisor of three primes, sum 6, Z_385', [0, 14, 30, 35, 42, 70, 85, 91, 105, 119, 168, 175, 195, 196, 210, 250, 273, 280, 305, 315, 322, 360], 385))\n"
    "    out.append(('referee u22a: a least divisor of three primes, sum 14, Z_385', [0, 1, 12, 35, 45, 70, 78, 89, 100, 105, 140, 166, 175, 232, 243, 245, 265, 280, 309, 315, 350, 375], 385))\n"
    "    out.append(('referee u22a: a least divisor of three primes, sum 4, Z_385', [0, 7, 35, 70, 84, 85, 105, 107, 161, 175, 184, 195, 210, 238, 245, 250, 261, 280, 305, 338, 350, 360], 385))\n"
    "    out.append((\"N22's referee: (10,4,4,2,2) with 7522, Z_1925\", [81, 181, 214, 264, 287, 287, 312, 358, 603, 889, 915, 923, 987, 1063, 1088, 1158, 1240, 1514, 1518, 1828, 1843, 1873], 1925))\n"
    "    out.append((\"N22's referee: (10,6,2,2,2) with 7134, Z_1925\", [21, 92, 124, 207, 299, 390, 507, 590, 702, 917, 946, 990, 1222, 1278, 1290, 1427, 1440, 1490, 1547, 1603, 1612, 1887], 1925))\n"
    "    c25k = [1, 6, 2, 7, 3, 4] + [0, 0, 5, 5, 10, 10, 15, 15, 20, 20] + [1, 6, 2, 7, 3, 4]\n"
    "    A = build([c25k, col7_for17(), col17()], [25, 7, 17]); out.append(('kind 17 at the second level of 5: minimal divisors 25 and 119 under (10,4,4,2,2), Z_2975', A, 2975))\n"
    "    A, n_ = x14(det=True); out.append(('(14,2,2,2,2) with minimal divisors 275 and 91, my own building, Z_25025', A, n_))\n"
    "    return out\n")
rep("def show(tag, A, n, r):", '''def x14(det=False):
    """fifth version: (14,2,2,2,2) with the kind {5^k 11^a, 13^c 7^l} of referee u22b: the class of fourteen is (10,1^4) at level 2 of 5
    (elements 0..3 single, 4..13 the ten), the ten with one single element are (1^11) at 11; at 13 one subclass of six (the four single
    elements and two halves of pairs), two subclasses of three and ten single elements (the ten), with 7 placed for it; the pairs
    are (14,15), (16,17), (18,19), (20,21), congruent modulo 25 11."""
    pp = [0, 1, 2, 3] if det else [int(x) for x in rng.permutation(4)]
    pa, pb, pc, pd = [(14 + 2 * x, 15 + 2 * x) for x in pp]          # the + half first
    if not det and rng.random() < 0.5: pc = pc[::-1]
    c25 = [5, 10, 15, 20] + [0] * 10; c11 = [0] * 4 + list(range(1, 11))
    for j in range(4):
        r25 = (j + 1) + 5 * (0 if det else int(rng.integers(0, 5))); r11 = j if det else int(rng.integers(0, 11))
        c25 += [r25, r25]; c11 += [r11, r11]
    c13 = [0] * 4 + list(range(3, 13)) + [None] * 8; c7 = [1, 2, 3, 4] + [0] * 10 + [None] * 8
    rho1, rho2 = (1, 2) if det else (int(rng.integers(0, 7)), int(rng.integers(0, 7)))
    c13[pa[0]] = 0; c7[pa[0]] = 5; c13[pb[0]] = 0; c7[pb[0]] = 6
    c13[pa[1]] = 1; c7[pa[1]] = 0; c13[pb[1]] = 1; c7[pb[1]] = rho1; c13[pc[0]] = 1; c7[pc[0]] = rho1
    c13[pc[1]] = 2; c7[pc[1]] = 0; c13[pd[1]] = 2; c7[pd[1]] = rho2; c13[pd[0]] = 2; c7[pd[0]] = rho2
    A = build([c25, c7, c11, c13], [25, 7, 11, 13])
    if not det and rng.random() < 0.35: A = perturb(A, 25025, 1)
    return A, 25025
def show(tag, A, n, r):''')
rep("'two5': two5, 'twelve': twelve}[MODE]", "'two5': two5, 'twelve': twelve, 'x14': x14}[MODE]")
rep("elif MODE in ('p17', 'p13', 'plan', 'ten', 'lp', 'tpp', 'nm', 'p19', 'p1117', 'two5', 'twelve'):", "elif MODE in ('p17', 'p13', 'plan', 'ten', 'lp', 'tpp', 'nm', 'p19', 'p1117', 'two5', 'twelve', 'x14'):")
rep("    gens = [p17, p13, plan, ten, lp, tpp, nm, nm, p19, p1117, two5, twelve]\n", "    gens = [p17, p13, plan, ten, lp, tpp, nm, nm, nm, p19, p1117, two5, twelve, x14, x14]\n")
rep("| twelve | climb", "| twelve | x14 | climb")
rep("(fourth version: as the third, and:",
    "(fifth version, AFTER THE REPORTS: |Exc| <= 2 under (12,4,2,2,2); under (14,2,2,2,2) |Exc| <= 8, |N'| + |Exc| <= 7128, the three kinds of pairs,\ntheir numbers 2, 2, 8 and the exclusions, at most two minimal divisors; under the four lists a signing bad at no power of 5 has at most one\nminimal divisor divisible by 5, of the form of the text; a signing of kind 17 leaves none at a power of 7 and |A(A)| <= 94 in EVERY multiset;\nno signing outside sum 0 is bad at a divisor prime to 5 7 11; under the six lists equal signs of Exc on every class of two, at most 6 (2)\nsignings of Exc with opposite signs on a pair of elements, |N'| = p + 514 when |A(A)| = 514; with the first kind the sums 7102, 6714, 6822;\nthe referees' multisets among the named ones; the family x14; the fourth version is exc22.v4.py)\n(fourth version: as the third, and:")
open('exc22.py', 'w').write(s); print('patched 20')
