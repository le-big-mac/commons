"""after the referees' reports: tab24.body.py and built24b.py.
(1) the refereed numbers: R14a's Fact E16 (8 for sixteen elements) and T18's Lemma N18 (a) (32 for eighteen) in t'' and in Lemma O24;
(2) referee n24b's change 4 (Proposition T24): T+ with k a live level: 32 and 128 patterns on a class of fourteen and of sixteen;
(3) referee n24b's change 2, Steps 1 and 2 (Proposition P24): for a class of twelve t'' does not add to 2056: the number is p + t + 2056."""
def rep(name, pairs):
    s = open(name).read()
    for old, new in pairs:
        assert s.count(old) == 1, (name, old[:70], s.count(old)); s = s.replace(old, new)
    open(name, 'w').write(s)
rep('tab24.body.py', [
 ("AMAX = 2056\n", "AMAX = 2056\nG16 = 8; G18 = 32                       # given: R14a's Fact E16, T18's Lemma N18 (a) (my Remarks R16, R18 have 10 and 40: A16, A18)\nNPL = {2: 0, 4: 0, 6: 0, 8: 0, 10: 2, 12: 8, 14: 32, 16: 128}   # Proposition T24: patterns outside sum 0 on a class, bad at 5^k m with k a LIVE level\n"),
 ("    Tb = (prod(ANYB[c] for c in s) - prod(Z(c) for c in s)) * Z(R)", "    Tb = (prod(Z(c) + NPL[c] for c in s) - prod(Z(c) for c in s)) * Z(R)"),
 ("    else: T2 = {16: A16, 18: A18}[D + q] * prod(Z(c) for c in rest) * Z(R)", "    else: T2 = {16: G16, 18: G18}[D + q] * prod(Z(c) for c in rest) * Z(R)"),
 ("HEAVYNUM = {k[0][0]: ruleE(k[0][0], 0) for k in HEAVY}\n", "HEAVYNUM = {k[0][0]: ruleE(k[0][0], 0) for k in HEAVY}\ndef heavy_number(s):\n    \"\"\"Lemma N24 (b): p + t + t'' + 2056; for a class of twelve p + t + 2056 (Proposition P24: t'' adds only where |A(B)| <= 2016)\"\"\"\n    p, t, t2 = HEAVYNUM[s]\n    if max(s) == 12: assert t2 <= 40; return p + t + AMAX\n    return p + t + t2 + AMAX\n"),
 ("OKEY = (((1, 1, 1, 1, 1), (15, 1, 1, 1, 1)), 0); RULEO = T5[OKEY] + 2 * A16 + AMAX          # Lemma O24", "OKEY = (((1, 1, 1, 1, 1), (15, 1, 1, 1, 1)), 0); RULEO = T5[OKEY] + 2 * G16 + AMAX          # Lemma O24, with Fact E16's 8"),
 ("    hv = sorted(HEAVYNUM.items(), key=lambda kv: -sum(kv[1]))", "    hv = sorted(HEAVYNUM.items(), key=lambda kv: -heavy_number(kv[0]))"),
 ("    for s, (a, b, c) in hv: print('   %s: %d + %d + %d + %d = %d' % (short(s), a, b, c, AMAX, a + b + c + AMAX))", "    for s, (a, b, c) in hv: print('   %s: %d + %d + %d + %d = %d' % (short(s), a, b, c, AMAX, a + b + c + AMAX) if max(s) != 12 else '   %s: %d + %d + %d = %d   (t″ = %d does not add: Proposition P24)' % (short(s), a, b, AMAX, heavy_number(s), c))"),
 ("print('not heavy: rule E at most', NHE, '; ((1^5) and (15,1^4); 0): at most', T5[OKEY], '+', 2 * A16, '+', AMAX, '=', RULEO,", "print('not heavy: rule E at most', NHE, '; ((1^5) and (15,1^4); 0): at most', T5[OKEY], '+', 2 * G16, '+', AMAX, '=', RULEO,"),
 ("                        (12, 4, 4, 2, 2): (25344, 1152, 32), (10, 6, 4, 2, 2): (25200, 960, 0), (14, 4, 2, 2, 2): (24024, 1632, 240), (16, 2, 2, 2, 2): (22880, 2176, 320),", "                        (12, 4, 4, 2, 2): (25344, 1152, 32), (10, 6, 4, 2, 2): (25200, 960, 0), (14, 4, 2, 2, 2): (24024, 1536, 192), (16, 2, 2, 2, 2): (22880, 2048, 256),"),
 ("    assert sorted(sum(v) + AMAX for v in HEAVYNUM.values()) == sorted([30928, 30784, 29800, 29056, 28936, 28584, 28216, 27952, 27432, 27256, 27144, 27126, 26696])", "    assert sorted(heavy_number(s) for s in HEAVYNUM) == sorted([30928, 30784, 29800, 29056, 28936, 28552, 28216, 27808, 27240, 27256, 27144, 27096, 26696])\n    assert sorted(sum(v) + AMAX for v in HEAVYNUM.values()) == sorted([30928, 30784, 29800, 29056, 28936, 28584, 28216, 27808, 27240, 27256, 27144, 27126, 26696])     # without Proposition P24\n    assert RULEE[(((14, 2, 2, 2, 2),), 2)] == (12012, 1024, 128) and RULEE[(((12, 4, 2, 2, 2),), 2)] == (12672, 768, 16)"),
 ("and NHE == 17440 and RULEO == 14946", "and NHE == 17440 and RULEO == 14942"),
])
rep('built24b.py', [
 ("        assert r['a'] == 2056 and p <= r['pure5'] <= p + t and r['Nprime'] <= p + t + t2 + 2056\n        if s in ATT: assert r['Nprime'] == p + t + t2 + 2056 and t2 == 0, (s, r)",
  "        assert r['a'] == 2056 and p <= r['pure5'] <= p + t and r['Nprime'] <= tab24.heavy_number(s)\n        if s in ATT: assert r['Nprime'] == tab24.heavy_number(s), (s, r)\n        else: assert r['pure5'] == p + t and r['Nprime'] == p + t + 2056, (s, r)        # t is met; the count is p + t + 2056"),
 ("ATT = [(6, 6, 4, 4, 4), (8, 4, 4, 4, 4), (10, 4, 4, 4, 2), (6, 6, 6, 4, 2), (8, 6, 4, 4, 2), (10, 6, 4, 2, 2), (8, 6, 6, 2, 2), (8, 8, 4, 2, 2), (10, 8, 2, 2, 2)]",
  "ATT = [(6, 6, 4, 4, 4), (8, 4, 4, 4, 4), (10, 4, 4, 4, 2), (6, 6, 6, 4, 2), (8, 6, 4, 4, 2), (10, 6, 4, 2, 2), (8, 6, 6, 2, 2), (8, 8, 4, 2, 2), (10, 8, 2, 2, 2),\n       (12, 4, 4, 2, 2), (12, 6, 2, 2, 2)]            # the last two since the reports (Proposition P24)"),
 ("r['pure5'], p, r['pure5'] - p, r['a'], p + t + t2 + 2056,", "r['pure5'], p, r['pure5'] - p, r['a'], tab24.heavy_number(s),"),
])
print('ok')
