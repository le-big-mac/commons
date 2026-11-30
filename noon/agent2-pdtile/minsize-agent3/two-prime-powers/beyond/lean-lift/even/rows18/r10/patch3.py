s = open('t_row3.py').read()
def rep(a, b, cnt=1):
    global s
    assert s.count(a) >= 1, a
    s = s.replace(a, b, cnt)
rep('r"""R10: the statements of my text against exact counts', 'r"""R10, AFTER THE REFEREES\' REPORTS (t_row3.py = t_row2.py with the sharper numbers; see the lines (T8) below).\nR10: the statements of my text against exact counts')
rep(" (T7) |S'| + |N'(B)| <= 634 and Bad outside F_0 <= 8962.            [Theorem R]",
    " (T7) |S'| + |N'(B)| <= 634 and Bad outside F_0 <= 8962.            [Theorem R]\n (T8) added after the reports: |S'| <= 34, 66, 74, 130, 140 [Lemma S+]; |S' u N'(B)| <= 578, 578, 556, 610, 552 under the five heavy\n      structures [Remark U]; if B is not heavy: |N'(B)| <= 428 [T18's Remark N18' (ii)] and |S'| + |N'| <= 596; W(A) <= 140 for\n      every A [T14's Remark N14']; |S' u N'(B)| <= 610 and Bad outside F_0 <= 8938 for every multiset [Theorems R+ and R++];\n      |III outside F_0 and N'| <= 36 * (the number of the 3-split of C) [Remark III'].  Also recorded: the split level of C minus\n      that of B, and at which differences 1368 was met.\n kinds added: deep (the class of ten splits one or two levels below the first level under B's split), named4 (the first referee's four).")
rep("SB = {(4, 4, 4, 4, 2): 82, (6, 4, 4, 2, 2): 122, (6, 6, 2, 2, 2): 140, (8, 4, 2, 2, 2): 130, (10, 2, 2, 2, 2): 140}",
    "SB = {(4, 4, 4, 4, 2): 34, (6, 4, 4, 2, 2): 66, (6, 6, 2, 2, 2): 74, (8, 4, 2, 2, 2): 130, (10, 2, 2, 2, 2): 140}\nUB = {(4, 4, 4, 4, 2): 578, (6, 4, 4, 2, 2): 578, (6, 6, 2, 2, 2): 556, (8, 4, 2, 2, 2): 610, (10, 2, 2, 2, 2): 552}\nDIFF = defaultdict(int); DIFF1368 = defaultdict(int)")
rep("    assert r['S'] + r['N'] <= 634 and r['out'] <= 8962, ('T7', B, n, r)",
    "    assert r['S'] + r['N'] <= 634 and r['out'] <= 8962, ('T7', B, n, r)\n    union = r['S'] + r['N'] - r['S&N']\n    assert union <= 610 and r['out'] <= 8938 and W1 <= 140 and W2 <= 140, ('T8', B, n, r, W1, W2)\n    if s in UB: assert union <= UB[s], ('T8 union', B, n, s, r)\n    else: assert r['N'] <= 428 and r['S'] + r['N'] <= 596, ('T8 not heavy', B, n, r)\n    assert r['III-N'] <= 36 * OROW[sp], ('T8 III by the 3-split of C', B, n, r, sp)\n    jc = an.split3(Cl, n)[0]; dj = 'none' if jc is None else jc - j0; DIFF[dj] += 1\n    if r['III-N'] == 1368: DIFF1368[dj] += 1\n    MAXS[(s if s in HV else 'other', 'union')] = max(MAXS[(s if s in HV else 'other', 'union')], union)")
rep("S\\' %d, W %d, N\\' %d, S\\'+N\\' %d, III outside N\\' %d, O*(C) %d, Bad outside F_0 %d' % (str(key), MET[('kind', key)], MAXS[(key, 'S')], MAXS[(key, 'W')], MAXS[(key, 'N')], MAXS[(key, 'S+N')],",
    "S\\' %d, W %d, N\\' %d, S\\'+N\\' %d, S\\' u N\\' %d, III outside N\\' %d, O*(C) %d, Bad outside F_0 %d' % (str(key), MET[('kind', key)], MAXS[(key, 'S')], MAXS[(key, 'W')], MAXS[(key, 'N')], MAXS[(key, 'S+N')], MAXS[(key, 'union')],")
rep("    print('  largest Bad outside F_0 met:', BEST.get('out'))",
    "    print('  split level of C minus split level of B (multisets):', dict(sorted(DIFF.items(), key=str)), ' with 1368 signings of III outside N\\':', dict(sorted(DIFF1368.items(), key=str)))\n    print('  largest Bad outside F_0 met:', BEST.get('out'))")
deep = r'''
def build_deep(rng):
    """the 3-tree of the best multiset known, pushed down: B splits at level 1, the class of ten at level 2, 3 or 4 into (6,2,2),
    its six one level deeper into (2,2,2); the classes of four constant or pairs; residues modulo 5 and 7 by structures"""
    p3 = int(rng.choice([81, 243])); shift = int(rng.integers(0, 3 if p3 == 243 else 2))   # the class of ten is constant for shift further levels
    mods = [p3] + list(rng.choice(np.array([[5], [5, 7], [5]], dtype=object), 1)[0])
    d1 = [0] * 6 + [1] * 2 + [2] * 2; d2 = [0, 0, 1, 1, 2, 2] + [0] * 4
    tc = [(3 ** (1 + shift)) * a + (3 ** (2 + shift)) * b for a, b in zip(d1, d2)]
    if rng.random() < 0.3: tc = [x + (3 ** (1 + shift)) * int(rng.integers(3)) * (i >= 6) for i, x in enumerate(tc)]
    def four():
        u = rng.random()
        if u < 0.6: return [0] * 4
        h = [3 * int(rng.integers(p3 // 3)) for _ in range(2)]; return [h[0], h[0], h[1], h[1]]
    r3 = [x % p3 for x in tc] + [(1 + x) % p3 for x in four()] + [(2 + x) % p3 for x in four()]
    res = [r3]
    for q in mods[1:]:
        if q == 5:
            s = struct5(rng)
            if all(x % 2 == 0 for x in s) and rng.random() < 0.8:
                half = deal(rng, [x // 2 for x in s], 9); r5 = [half[i // 2] for i in range(18)]
            else: r5 = deal(rng, s, 18)
            if rng.random() < 0.5:
                c = int(rng.integers(5)); r5[10:14] = [c] * 4
                if rng.random() < 0.7: r5[14:18] = [c] * 4
            res.append(r5)
        else:
            s = struct7(rng)
            if all(x % 2 == 0 for x in s) and rng.random() < 0.8:
                half = deal(rng, [x // 2 for x in s], 9); r7 = [half[i // 2] for i in range(18)]
            else: r7 = deal(rng, s, 18)
            res.append(r7)
    n = 1
    for m in mods: n *= m
    return [crt([r[i] for r in res], mods) for i in range(18)], n
NAMED4 = [(105, [12, 13, 20, 20, 24, 24, 33, 42, 42, 55, 57, 58, 78, 81, 81, 86, 86, 100], (4, 4, 4, 4, 2), 34, 544),
          (735, [6, 100, 100, 101, 102, 147, 153, 246, 249, 294, 296, 393, 395, 590, 640, 640, 642, 642], (6, 4, 4, 2, 2), 66, 512),
          (315, [9, 15, 15, 21, 21, 45, 81, 105, 105, 108, 117, 153, 180, 207, 246, 246, 261, 279], (6, 6, 2, 2, 2), 74, 482),
          (1365, [50, 50, 85, 85, 213, 396, 520, 520, 549, 795, 810, 987, 1083, 1176, 1182, 1220, 1220, 1329], (10, 2, 2, 2, 2), 140, None)]
'''
rep("NAMED = [(2835,", deep + "NAMED = [(2835,")
rep("    if kind == 'named':\n        for n, B in NAMED: print(n, B, check(B, n))",
    "    if kind == 'named':\n        for n, B in NAMED: print(n, B, {k: v for k, v in check(B, n).items() if k in ('bad', 'out', 'E', 'S', 'III', 'N', 'S&N')})\n    elif kind == 'named4':\n        for n, B, s4, S4, N4 in NAMED4:\n            r = check(B, n); h = heavy(B, n)\n            assert r is not None and h is not None and h[1] == s4 and r['S'] == S4 and (N4 is None or r['N'] == N4), (n, B, r, h)\n            print('the first referee\\'s multiset on Z_%d %s: split %s at level %d, heavy %s at level %d of 5: bad %d, |S\\'| %d, |N\\'| %d, |S\\' u N\\'| %d, Bad outside F_0 %d' % (n, B, r['split'], r['j0'], h[1], h[0], r['bad'], r['S'], r['N'], r['S'] + r['N'] - r['S&N'], r['out']))")
rep("B, n = build_m3(rng) if kind == 'm3' else build_n14(rng) if kind == 'n14' else build_exc(rng) if kind == 'exc' else build_tree(rng)",
    "B, n = build_m3(rng) if kind == 'm3' else build_n14(rng) if kind == 'n14' else build_exc(rng) if kind == 'exc' else build_deep(rng) if kind == 'deep' else build_tree(rng)")
open('t_row3.py', 'w').write(s)
