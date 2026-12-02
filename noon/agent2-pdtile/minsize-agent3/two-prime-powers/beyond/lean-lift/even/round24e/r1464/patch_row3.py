"""R1464, after the referees' reports: makes the third form of test_row24.py from the second (kept as test_row24.second-form.py).
Every replacement must find its old words exactly once; nothing is written unless all do."""
p = 'test_row24.py'; s = open(p).read()
R = [
 ("usage: test_row24.py named",
  "THIRD FORM (after the two referees' reports; the second form is test_row24.second-form.py): (1) the clause on the levels\n"
  "below j_0 is asserted as the text states it: a signing bad at d with 0 < v_3(d) < j_0 is bad at the part of d prime to 3\n"
  "(referee r1464b's change 1; the mode 'after' has two multisets of split level 2, the first two forms met no case);\n"
  "(2) |N'(Y u Z)| <= 2, and if N'(Y u Z) is empty: no signing of kind (b1) or (b2), |S'| <= W+(A) - |N'(A)| <= 9120\n"
  "(r1464b's change 7 (ii)); W+(A) <= 9024 (its change 7 (i), given T18's Remark N18'); (3) the mode 'after': the multisets\n"
  "of r1464b's change 6 and the two of split level 2.\n"
  "usage: test_row24.py after | named"),
 ("    F0 = np.zeros(N24, dtype=bool); N = F0.copy(); II = F0.copy(); III = F0.copy(); LOW = F0.copy(); bad = F0.copy(); byd = {}\n",
  "    F0 = np.zeros(N24, dtype=bool); N = F0.copy(); II = F0.copy(); III = F0.copy(); LOW = F0.copy(); bad = F0.copy(); byd = {}; EB = {}; nlow = 0\n"),
 ("        if d % 3: N[idx] = True\n",
  "        if d % 3:\n            N[idx] = True\n            if j0 > 1: EB[d] = idx\n"),
 ("        else: LOW[idx] = True\n",
  "        else:\n            LOW[idx] = True; nlow += 1\n"
  "            assert np.isin(idx, EB[part3(d)], assume_unique=True).all(), ('a signing bad at d below the split level and not at the part of d prime to 3', d)      # third form\n"),
 ("    assert res['Sp'] <= wp + res['NA2']\n",
  "    assert res['Sp'] <= wp + res['NA2']\n"
  "    nyz = int(nprime(Y + Z, n).sum())                    # third form: referee r1464b's change 7\n"
  "    assert nyz <= 2 and wp <= 9024, (nyz, wp)\n"
  "    if nyz == 0: assert res['kb1'] == 0 and res['kb2'] == 0 and res['Sp'] <= wp - res['NA'] <= 9120, (res['Sp'], wp, res['NA'])\n"
  "    res.update(NYZ=nyz, low=int(LOW.sum()), nlow=nlow)\n"),
 ("        print('   |PP| = %d, pairs that occur in III°: %d (6 * %d = %d); W+(A) = %d, |N\\'(A)| = %d, |N\\'(A\\')| = %d, W+(A) + |N\\'(A\\')| = %d; below 3206110: %d; %.0f s'\n"
  "              % (cP, used, used, 6 * used, wp, res['NA'], res['NA2'], wp + res['NA2'], 3206110 - res['total'], time.time() - t0), flush=True)\n",
  "        print('   |PP| = %d, pairs that occur in III°: %d (6 * %d = %d); W+(A) = %d, |N\\'(A)| = %d, |N\\'(A\\')| = %d, W+(A) + |N\\'(A\\')| = %d; |N\\'(Y u Z)| = %d; divisors of a level below j_0: %d, signings bad at one of them: %d; below 3206110: %d; %.0f s'\n"
  "              % (cP, used, used, 6 * used, wp, res['NA'], res['NA2'], wp + res['NA2'], res['NYZ'], res['nlow'], res['low'], 3206110 - res['total'], time.time() - t0), flush=True)\n"),
 ("    if mode == 'named': named()\n",
  "    if mode == 'named': named()\n    elif mode == 'after': after()\n"),
 ("def random_row(rng):\n",
  "def after():\n"
  "    # referee r1464b's change 6: N'(B) = 30928 inside the row; larger S' and W+(A) than the text as returned met\n"
  "    P = [0, 18, 155, 191, 192, 228, 385, 402, 751, 769, 981, 999]\n"
  "    analyse([x for x in P for _ in (0, 1)], 1155, 'referee r1464b\\'s multiset on Z_1155 (twelve pairs):')\n"
  "    B = [x for x in [15, 33, 36, 51, 69, 87, 102] for _ in (0, 1)] + [70] * 6 + [35] * 4\n"
  "    analyse(B, 105, 'referee r1464b\\'s multiset on Z_105:')\n"
  "    # split level 2: every element b of a multiset of the row replaced by 3b + 1 on the modulus times 3\n"
  "    analyse([3 * x + 1 for x in BEST for _ in (0, 1)], 3 * 8505, 'the best multiset known with 3b + 1 for b, on Z_25515 (split level 2):')\n"
  "    B = [0, 0, 1, 1, 84, 84, 87, 87, 136, 136, 249, 249, 261, 261, 271, 271, 326, 326, 326, 326, 327, 327, 333, 333]\n"
  "    analyse([3 * x + 1 for x in B], 3 * 405, 'the multiset of Remark L (4) with 3b + 1 for b, on Z_1215 (split level 2):')\n"
  "def random_row(rng):\n"),
 ("            for key in ('out', 'Sp', 'S', 'IIIo', 'Np', 'pairs', 'Wp', 'NA', 'NA2', 'kb1', 'kb2'):\n",
  "            nyz0 += int(r['NYZ'] == 0)\n"
  "            for key in ('out', 'Sp', 'S', 'IIIo', 'Np', 'pairs', 'Wp', 'NA', 'NA2', 'kb1', 'kb2'):\n"),
 ("        print('multisets of the row checked (all assertions held): %d in %.0f s' % (cnt, time.time() - t0))\n",
  "        print('multisets of the row checked (all assertions held): %d in %.0f s (third form); of them with N\\'(Y u Z) empty: %d' % (cnt, time.time() - t0, nyz0))\n"),
]
R.append(("cnt = 0; best = {}; skipped = 0", "cnt = 0; best = {}; skipped = 0; nyz0 = 0"))
bad = [(s.count(a), a[:70]) for a, b in R if s.count(a) != 1]
assert not bad, bad
for a, b in R: s = s.replace(a, b)
open(p, 'w').write(s); print('third form of test_row24.py written:', len(R), 'replacements')
