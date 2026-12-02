"""R1464, after the referees' reports: makes the fifth form of t_pairs24.py from the fourth (kept as t_pairs24.fourth-form.py).
Every replacement must find its old words exactly once; nothing is written unless all do."""
p = 't_pairs24.py'; s = open(p).read()
R = [
 ("usage: t_pairs24.py SEED SECONDS [target|tree|odd|climb|deep|named] [few]\"\"\"",
  "FIFTH FORM (this file, made after the two referees' reports; the fourth form is t_pairs24.fourth-form.py): everything\n"
  "of the fourth form, and what referee r1464a drew (its O1 to O6), each asserted on the pairs themselves: with 'rest' the\n"
  "number of the pairs of PP that have no divisor of the definition at the level j_X (in (C2b)): |PP| - rest <= w |Z_II(X)|,\n"
  "rest <= the part of III of the frame;  O1, X of 3-split (10,2,2): R1064's Lemma A and Lemma A+ for the pair (X_10, Y)\n"
  "(its larger set <= 828; |PP(X_10, Y)| <= 824, and <= 816 if v_Y <= j_10), rest <= 4 |PP(X_10, Y)|, |PP| <= 11856;\n"
  "O2, (6,6,2): rest <= 2 * 1248 (T18's Lemma 666), |PP| <= 11496;  O3, (8,4,2): the pairs of T16's Remark P86' for\n"
  "(X_8, Y) number at most 208, rest <= 12 times them, |PP| <= 11696, and the frame's part of III at most 12 * 204 if\n"
  "v_Y < j_8 and 12 * 160 if v_Y >= j_8 when all levels of O(X_8) are at least j_Y (T16's Lemma S8);  O4, (6,4,4): the\n"
  "pairs of T16's Statement 66+ for (X_6, Y) number at most 56 (40 if O(X_6) is empty), rest <= 36 times them;  O5: |PP| >\n"
  "11856 only if X is (6,4,4), II(X) - F_0 has more than 492 signings and N'(X_6 u D), N'(X_6 u D') are not empty;\n"
  "O6: Fact II14 row by row (|II(X)| <= 2178 for three classes).  Its outputs say 'fifth form' in the line of the count.\n"
  "usage: t_pairs24.py SEED SECONDS [target|tree|odd|climb|deep|named] [few]\"\"\""),
 ("def pairs(bx, by, sx, sy):\n    divs = sorted(bx); z = np.zeros((len(sx), len(sy)), dtype=bool)\n    M = z.copy(); M0 = z.copy(); G = {}\n",
  "def pairs(bx, by, sx, sy, jX=None):\n    divs = sorted(bx); z = np.zeros((len(sx), len(sy)), dtype=bool)\n    M = z.copy(); M0 = z.copy(); G = {}; MII = z.copy()\n"),
 ("            M |= both & ~G[e]                                   # the lemma's set: no divisor of e at which both are bad\n",
  "            M |= both & ~G[e]                                   # the lemma's set: no divisor of e at which both are bad\n"
  "            if jX is not None and v3(d) == jX: MII |= both & ~G[e]   # fifth form: the pairs with a divisor of the definition at the level j_X\n"),
 ("    return int(M.sum()), int(M0.sum())\n",
  "    if jX is not None: return int(M.sum()), int(M0.sum()), int((M & ~MII).sum())\n    return int(M.sum()), int(M0.sum())\n"),
 ("        if mC < jY: return '(8,4,2) some level of O(X_8) below j_Y', 12 * 208\n        return '(8,4,2) levels of O(X_8) >= j_Y', 12 * 220\n",
  "        if mC < jY: return '(8,4,2) some level of O(X_8) below j_Y', 12 * 208\n"
  "        if vY < f8['j']: return '(8,4,2) levels of O(X_8) >= j_Y, v_Y < j_8', 12 * 204          # fifth form: the model's split of this sub-case (r1464a's O3)\n"
  "        Mge = np.zeros(len(o), dtype=bool)\n"
  "        for v, s in f8['lev'].items():\n"
  "            if v >= f8['j']: Mge |= s & f8['F0']\n"
  "        assert int(Mge.sum()) <= 40, ('T16 Lemma S8: more than 40 of sum 0 from j_8 on', X, n)\n"
  "        return '(8,4,2) levels of O(X_8) >= j_Y, v_Y >= j_8', 12 * 160\n"),
 ("    assert len(sp) < 3 or fx['II'] <= 2342, (X, n, fx['II'])\n",
  "    assert len(sp) < 3 or fx['II'] <= 2342, (X, n, fx['II'])\n"
  "    assert len(sp) < 3 or fx['II'] <= SUM0[sp[0]] + T14[sp][0] <= 2178, (X, n, fx['II'])      # fifth form: Fact II14 row by row (r1464a's O6)\n"),
 ("    c, c0 = pairs(bx, by, SG(14).sum(axis=1), SG(6).sum(axis=1))\n",
  "    c, c0, rest = pairs(bx, by, SG(14).sum(axis=1), SG(6).sum(axis=1), jX)\n    numO = TOP\n"),
 ("            case = 'C2b ' + name; num = 20 * zii_col(sp) + b3\n            assert num <= CASE2B[sp]\n",
  "            case = 'C2b ' + name; num = 20 * zii_col(sp) + b3\n            assert num <= CASE2B[sp]\n"
  "            # ---- fifth form: what referee r1464a drew, on the pairs themselves ----\n"
  "            assert c - rest <= w * fx['ZII'] and rest <= p3, (X, Y, n, c, rest, p3)\n"
  "            big = [X[i] for i in fx['cls'][0]]\n"
  "            if sp == (10, 2, 2):\n"
  "                bb = bad_all(big, n); f10 = facts(big, n, bb)\n"
  "                c10, c10m = pairs(bb, by, SG(10).sum(axis=1), SG(6).sum(axis=1))\n"
  "                assert c10m <= 828 and c10 <= 824 and (vY > f10['j'] or c10 <= 816) and rest <= 4 * c10, (X, Y, n, c10m, c10, rest)\n"
  "                numO = 20 * 428 + 4 * 824\n"
  "                if c10 > stats.get('PP(X_10, Y)', (-1,))[0]: stats['PP(X_10, Y)'] = (c10, 0, 824, n, sorted(big), sorted(Y), c10m)\n"
  "            elif sp == (6, 6, 2):\n"
  "                assert rest <= 2 * 1248, (X, Y, n, rest)\n"
  "                numO = 20 * 450 + 2 * 1248\n"
  "            elif sp in ((8, 4, 2), (6, 4, 4)):\n"
  "                bb = bad_all(big, n); PPm = np.zeros((1 << len(big), 64), dtype=bool)\n"
  "                for d in bb: PPm |= np.outer(bb[d], by[d])\n"
  "                PPm &= ~np.outer(bb[1], by[1]); pp = int(PPm.sum())      # bad at one common divisor, not both of sum 0\n"
  "                fb = facts(big, n, bb)\n"
  "                cap, mult = (208, 12) if sp == (8, 4, 2) else ((56 if fb['O'] > 0 else 40), 36)\n"
  "                assert pp <= cap and rest <= mult * pp, (X, Y, n, sp, pp, rest)\n"
  "                if sp == (8, 4, 2): numO = 20 * 460 + 12 * 208\n"
  "                key = 'pairs of (X_%d, Y) bad at one common divisor, not both of sum 0' % len(big)\n"
  "                if pp > stats.get(key, (-1,))[0]: stats[key] = (pp, 0, cap, n, sorted(big), sorted(Y), 0)\n"
  "            assert c <= numO <= TOP, (X, Y, n, sp, c, numO)\n"
  "            if c > 11856:\n"
  "                assert sp == (6, 4, 4) and fx['IIout'] > 492, (X, Y, n, c)\n"
  "                for t in (1, 2):\n"
  "                    U = big + [X[i] for i in fx['cls'][t]]\n"
  "                    assert facts(U, n)['Np'] > 0, ('more than 11856 pairs with N\\'(X_6 u D) empty', X, n)\n"),
 ("    print('pairs (X, Y) checked (all assertions held): %d in %.0f s (fourth form)' % (stats.get('n', 0), secs))",
  "    print('pairs (X, Y) checked (all assertions held): %d in %.0f s (fifth form)' % (stats.get('n', 0), secs))"),
 ("TOP = 11896\n", "TOP = 11896\nSUM0 = {12: 1848, 11: 0, 10: 1512, 9: 252, 8: 1400, 7: 280, 6: 1400, 5: 260}      # Fact II14: the signings of II(X) of sum 0, by the largest class\n"),
]
bad = [(s.count(a), a[:70]) for a, b in R if s.count(a) != 1]
assert not bad, bad
for a, b in R: s = s.replace(a, b)
open(p, 'w').write(s); print('fifth form written:', len(R), 'replacements')
