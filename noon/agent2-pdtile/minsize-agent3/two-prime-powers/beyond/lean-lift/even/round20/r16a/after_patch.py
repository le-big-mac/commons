"""edits of the test programs after the three referees' reports (each Old must stand exactly once)"""
def rep(fn, pairs):
    s = open(fn).read()
    for old, new in pairs:
        assert s.count(old) == 1, (fn, old[:60], s.count(old))
        s = s.replace(old, new)
    open(fn, 'w').write(s)
rep('rows1622.py', [
 ("    an = anal(B, n, keep=True); j0 = an['j0']; assert j0 == j\n",
  "    an = anal(B, n, keep=True); j0 = an['j0']; assert j0 == j\n"
  "    # after the second referee's report (its change 1): anal leaves out the divisors 3^j e with 0 < j < j0; here they are counted\n"
  "    # too, and it is asserted that a signing bad at one of them is bad at a divisor prime to 3 (1 included): Lemma T, first case.\n"
  "    # So BAD below is the count over ALL divisors.\n"
  "    nskip = 0\n"
  "    for d_ in lib18.divisors(n):\n"
  "        if 0 < v3(d_) < j0:\n"
  "            nskip += 1; b_ = lib18.bad_at(B, d_, an['S']); assert not (b_ & ~an['N']).any(), ('Lemma T, first case', B, n, d_)\n"),
 ("    ac = anal(C, n); o['splitC'] = split_of(ac); o['sC'] = 0\n", "    ac = anal(C, n); o['splitC'] = split_of(ac); o['sC'] = 0; o['sCfull'] = 0; o['skipped divisors counted'] = nskip\n"),
 ("                o['sC'] = 2 * int((ac['II'][ix] & ~eqc[ix] & ~ac['III'][ix]).sum())\n",
  "                o['sC'] = 2 * int((ac['II'][ix] & ~eqc[ix] & ~ac['III'][ix]).sum())\n"
  "                o['sCfull'] = 2 * int((ac['II'][ix] & ~eqc[ix]).sum())      # the text's s_C: all signings of S'(C) counted in X_W\n"),
 ("    if o['splitC'] != (6, 6, 4): o['sC_other'] = o['sC']; o['sC'] = 0      # s_C is defined for the 3-split (6,6,4) of C only\n",
  "    if o['splitC'] != (6, 6, 4): o['sC_other'] = o['sC']; o['sC'] = 0; o['sCfull'] = 0      # s_C is defined for the 3-split (6,6,4) of C only\n"
  "    o['ZC'] = zc(C, n); o['live5C'] = live5(C, n)\n"),
 ("        assert o['BAD'] <= 34434, ('(6)', B, n, o)\n",
  "        assert o['BAD'] <= 34434, ('(6)', B, n, o)\n"
  "        # after the reports: Remark W20' (the second referee's E2): X_W <= |Z(C)| <= the number of the 3-split of C\n"
  "        assert o['XW'] <= o['ZC'] <= ROWB.get(o['splitC'], 2028) + (18 if o['splitC'] == (6, 6, 4) else 0), ('Remark W20\\'', B, n, o)\n"
  "        assert o['sC'] <= o['sCfull'] <= 18 and o['XW'] <= 2208 + o['sCfull'], ('s_C as the text has it', B, n, o)\n"
  "        # Remark W20'' (the third referee's E3): C of 3-split (10,4,2) without a live level of 5: at most 2160\n"
  "        if o['splitC'] == (10, 4, 2) and not o['live5C']: assert o['ZC'] <= 2160, ('Remark W20\\'\\'', B, n, o)\n"
  "        # Remark W20''' (the second referee's E5): (6,6,4), X_W = 2208, s_C = 0: the two classes of six split at different levels\n"
  "        if o['splitC'] == (6, 6, 4) and o['XW'] == 2208 and o['sCfull'] == 0:\n"
  "            j1 = ac['j0']; six = [[b for b in C if b % 3 ** j1 == c] for c in ac['cl'] if ac['cl'][c] == 6]\n"
  "            lv = [split_level(K, n) for K in six]; o['levels of the sixes'] = tuple(lv)\n"
  "            assert None not in lv and lv[0] != lv[1], ('Remark W20\\'\\'\\'', B, n, o)\n"),
 ("def pieces(B, n, check=True, full=True):\n",
  "ROWB = {(10, 4, 2): 2208, (6, 6, 4): 2208, (12, 2, 2): 2202, (8, 6, 2): 2168, (8, 4, 4): 2168, (11, 5): 2092, None: 0, (16,): 0, (15, 1): 0}\n"
  "def zc(C, n):\n"
  "    \"\"\"|Z(C)|: the signings of C bad at some 3^j e (j >= 1, 3 not dividing e) and at no divisor of this e (1 included); every divisor counted\"\"\"\n"
  "    S = sg(len(C)); divs = lib18.divisors(n); bad = {d: lib18.bad_at(C, d, S) for d in divs}; Z = np.zeros(len(S), dtype=bool)\n"
  "    for d in divs:\n"
  "        if d % 3: continue\n"
  "        e = d\n"
  "        while e % 3 == 0: e //= 3\n"
  "        low = np.zeros(len(S), dtype=bool)\n"
  "        for g in divs:\n"
  "            if e % g == 0: low |= bad[g]\n"
  "        Z |= bad[d] & ~low\n"
  "    return 2 * int(Z.sum())\n"
  "def live5(A, n):\n"
  "    i = 1\n"
  "    while n % 5 ** i == 0:\n"
  "        g = {}\n"
  "        for b in A: g.setdefault(b % 5 ** (i - 1), set()).add(b % 5 ** i)\n"
  "        if any(len(x) == 5 for x in g.values()): return True\n"
  "        i += 1\n"
  "    return False\n"
  "def split_level(K, n):\n"
  "    j = 1\n"
  "    while n % 3 ** j == 0:\n"
  "        if len(set(b % 3 ** j for b in K)) > 1: return j\n"
  "        j += 1\n"
  "    return None\n"
  "def pieces(B, n, check=True, full=True):\n"),
])
rep('rowtest.py', [
 ("    k3 = rng.choice([2, 3, 3, 4, 4]); j0 = 1 if rng.random() < 0.85 or k3 < 4 else 2\n",
  "    k3 = rng.choice([2, 3, 3, 4, 4]); j0 = 1 if rng.random() < 0.85 or k3 < 4 else 2\n    if MODE == 'lev2': k3 = 4; j0 = 2          # after the reports: every multiset with split level 2\n"),
 ("    nA, exA = exc_of(C + P, n); nA2, exA2 = exc_of(C + Q, n)\n",
  "    nA, exA = exc_of(C + P, n); nA2, exA2 = exc_of(C + Q, n)\n"
  "    NV['divisors 3^j e with 0 < j < j0 counted (Lemma T, first case, asserted)'] += o['skipped divisors counted']\n"
  "    NV['largest |Z(C)| met'] = max(NV['largest |Z(C)| met'], o['ZC'])\n"
  "    if o['splitC'] == (10, 4, 2) and not o['live5C']: NV[\"Remark W20'': C of 3-split (10,4,2) without a live level of 5: multisets\"] += 1; NV[\"Remark W20'': largest |Z(C)| met (at most 2160)\"] = max(NV[\"Remark W20'': largest |Z(C)| met (at most 2160)\"], o['ZC'])\n"
  "    if 'levels of the sixes' in o: NV[\"Remark W20''': (6,6,4) with X_W = 2208 and s_C = 0: multisets\"] += 1\n"
  "    # Remark I20' (the second referee's E4): |S| > 518 only if A and A' are both one full group (4,4,4,4,2) at a level of 5\n"
  "    if o['S'] > 518:\n"
  "        sa, sb = rows1622.struct5(C + P, n), rows1622.struct5(C + Q, n); NV[\"Remark I20': multisets with S > 518\"] += 1\n"
  "        assert sa is not None and sb is not None and sa[1] == (4, 4, 4, 4, 2) and sb[1] == (4, 4, 4, 4, 2) and sa[0] == sb[0], (\"Remark I20'\", B, n, o)\n"
  "        s5b = rows1622.struct5(B, n); assert s5b is not None and s5b[1] in ((4, 4, 4, 4, 4), (6, 4, 4, 4, 2), (5, 5, 4, 4, 2), (5, 4, 4, 4, 3)), (\"Remark I20', the sizes of B\", B, n, o)\n"),
 ("        if len(set(b % q5 for b in Q)) == 2: assert nA <= 34,", "        if len(set(b % q5 for b in Q)) == 2: assert nA <= 32,"),
 ("        if len(set(b % q5 for b in P)) == 2: assert nA2 <= 34,", "        if len(set(b % q5 for b in P)) == 2: assert nA2 <= 32,"),
 ("            assert o['S'] <= 68, ('(9) Lemma H20 (b)', B, n, o)\n", "            assert o['S'] <= 64, ('(9) Lemma H20 (b), after the reports: 64', B, n, o)\n"),
 ("            if len(set(b % q5 for b in P)) == 1 and len(set(b % q5 for b in Q)) == 1: assert o['S'] <= 64, ('(9) Lemma H20 (b), 64', B, n, o)\n",
  "            if len(set(b % q5 for b in P)) == 1 and len(set(b % q5 for b in Q)) == 1:\n"
  "                assert o['S'] <= 32, ('(9) Lemma H20 (b), after the reports: 32', B, n, o); NV['(9) each pair inside a class, C meets all five: multisets'] += 1\n"
  "                NV['(9) largest S met there (at most 32)'] = max(NV['(9) largest S met there (at most 32)'], o['S'])\n"),
])
rep('fam20.py', [
 ("    if o['BAD'] == 34434: assert same5 and o['S'] == 544 and o['XW'] == 2208 and o['NP'] == 2178 and o['sC'] == 0, (\"Remark R20''\", B, o)\n",
  "    same7 = p7[pairsP[0]] == p7[pairsP[1]]\n"
  "    if o['BAD'] == 34434: assert same5 and same7 and o['S'] == 544 and o['XW'] == 2208 and o['NP'] == 2178 and o['sCfull'] == 0, (\"Remark R20'', with the class modulo 7 (after the reports)\", B, o)\n"
  "    if not same5: assert o['S'] <= 32, ('Lemma H20 (b), 32', B, o)\n"),
 ("'each pair in a class of four mod 7' if in4 else 'not so mod 7'", "'P and P\\' fill a class of four mod 7' if same7 else ('each pair in a class of four mod 7, not the same' if in4 else 'not so mod 7')"),
])
rep('u18.py', [
 ("assert 2 * ko <= 28, ('Fact E20: kinds 11, 13', A, n, 2 * ko)\n",
  "assert 2 * ko <= 26, ('Fact E20: kinds 11, 13', A, n, 2 * ko)\n"
  "            # after the first referee's report: the kinds one by one (at most 20 of kind 11, at most 6 of kind 13) and the sums by kind\n"
  "            k11 = k13 = 0\n"
  "            for s in idx:\n"
  "                D_ = [d for d in divs if bad[d][s]]; mn = [d for d in D_ if not any(d % x == 0 for x in D_ if x != d)]\n"
  "                big = set(max(p for p, q in lib18.ppfac(d)) for d in mn); sm_ = abs(int(SUM[s]))\n"
  "                assert len(big) == 1 and big <= {7, 11, 13}, ('Fact E20: one kind', A, n, int(s), D_)\n"
  "                kd = big.pop(); assert sm_ in {7: (14,), 11: (4, 18), 13: (6, 20)}[kd], ('Fact E20 (iii): the sums', A, n, int(s), D_, sm_)\n"
  "                k11 += (kd == 11); k13 += (kd == 13)\n"
  "            assert 2 * k11 <= 20 and 2 * k13 <= 6, ('Fact E20: kinds 11 and 13 one by one', A, n, 2 * k11, 2 * k13)\n"
  "            exk['largest number of kind 11 (at most 20)'] = max(exk['largest number of kind 11 (at most 20)'], 2 * k11); exk['largest number of kind 13 (at most 6)'] = max(exk['largest number of kind 13 (at most 6)'], 2 * k13)\n"
  "            if k11 and k13: exk['multisets with both kinds 11 and 13'] += 1\n"),
 ("asserted: never both in one multiset; at most 28 of kind 11 or 13", "asserted: the kind 7 never with the kinds 11, 13 in one multiset; at most 20 of kind 11, 6 of kind 13; the sums 14 / 4, 18 / 6, 20 by kind"),
])
rep('v18.py', [("    assert npr <= 34, ('Lemma V18', A, n, npr)", "    assert npr <= 32, ('Lemma V18, after the reports: 32', A, n, npr)"),
               ("asserted |N\\'| <= 34 for each", "asserted |N\\'| <= 32 for each")])
rep('tables20.py', [("9: 126, 10: 11}", "9: 126, 10: 10}"), ("assert max(v[0] for v in k11.values()) == 22 and", "assert max(v[0] for v in k11.values()) == 20 and"),
                    ("assert max(128, 22 + 6) == 128", "assert max(128, 20 + 6) == 128 and 4 * 18 + 64 + 2178 <= 2722 and 1680 + 480 == 2160 and 22880 + 8832 + 72 + 518 + 2132 == 34434")])
print('edits made')
