"""Role R888, revision: the last assertions of the statements added after the reports, in pieces888.py; a kind 'fives' in the battery.
(Run through the wrapper, with no job running.)"""
D = '/home/agent3/lean/lift-check/even/round24e/r888/'
s = open(D + 'pieces888.py').read()
def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:70]); s = s.replace(old, new)
rep("    assert res['S'] <= 13824 and (not anylarge or res['S'] <= 11712)\n", '''    assert res['S'] <= 13824 and (not anylarge or res['S'] <= 11712)
    # ---- added after the reports: Lemma S888 (g) (Statement U (v)); Statement O1 (O1c), (O1d): two and three fives
    fv = [q for q in pairs if info[q].get('fives')]; res['fives'] = len(fv)
    if not anylarge: assert res['S'] <= (9600, 10880, 12288, 13824)[len(fv)], ('Lemma S888 (g)', res['S'], len(fv))
    if len(fv) >= 2:
        lv = {group_at(X[q[0]] + X[q[1]], 5, n)[0] for q in fv}; assert len(lv) == 1, 'two fives at two levels'
        gF = group_at(B, 5, n); assert gF is not None and gF[0] in lv, 'two fives: B is not one full group at their level'
        sz = sorted(gF[1].values(), reverse=True)
        if len(fv) == 3: assert sz == [6, 6, 6, 3, 3], sz
        if all(x % 2 == 0 for x in sz):
            assert sum(1 for x in sz if x >= 6) >= 2 and sz not in ([8, 4, 4, 4, 4], [10, 4, 4, 4, 2]), sz
            if sz == [6, 6, 4, 4, 4]: assert anylarge
''')
rep("        assert s5 == Qform(k[0], k[1], k[2]) + Qform(k[1], k[0], k[2]) + Qform(k[2], k[0], k[1]), 'S5 = Q_1 + Q_2 + Q_3'\n", '''        assert s5 == Qform(k[0], k[1], k[2]) + Qform(k[1], k[0], k[2]) + Qform(k[2], k[0], k[1]), 'S5 = Q_1 + Q_2 + Q_3'
        for t, (o1, o2) in enumerate(((1, 2), (0, 2), (0, 1))): assert res['T'][t] >= Qform(k[t], k[o1], k[o2]), 'Lemma S888 (i)'
''')
rep("            for t in range(3): assert P[t] <= bd[t][0], ('pairs above the table', t, P[t], bd[t])\n", '''            for t in range(3): assert P[t] <= bd[t][0], ('pairs above the table', t, P[t], bd[t])
            if nL >= 2:
                Wk = sum(x[0] for x in bd); assert res['S'] <= Wk and (Wk in (11712, 9680) or Wk <= 7572), ('Lemma S888 (h)', Wk)
''')
s = s.replace("  |S'| <= 13824, and <= 11712 if a union is large;\n", "  |S'| <= 13824, and <= 11712 if a union is large; without a large union <= 9600, 10880, 12288, 13824 with no, one, two, three fives (g);\n  with two unions large at one level: W is 11712, 9680 or at most 7572 (h); |T_j| >= Q_j when B is one full group at a level of 5 (i);\n  two unions that are fives are fives at one level, B is one full group there, with the restrictions of Statement O1 on its sizes;\n")
open(D + 'pieces888.py', 'w').write(s)
b = open(D + 'battery.py').read()
old = "    elif kind == 'twoclass':"
new = '''    elif kind == 'fives':               # a way with two unions that are one full group (5,5,2,2,2) (Statement O1), drawn; second digits from a small pool
        P5 = sorted(set(itertools.permutations((5, 5, 2, 2, 2))))
        while True:
            k1 = rng.choice(ALL); part = [tuple(a - b for a, b in zip(s, k1)) for s in P5 if all(a >= b for a, b in zip(s, k1))]
            if part: k = [k1, rng.choice(part), rng.choice(part)]; break
        pool2 = [rng.randrange(p5 // 5) for i in range(rng.choice((1, 2, 3, 5)))] if p5 > 5 else [0]; fives = []
        for j in range(3):
            row = []
            for c in range(5): row += [c + 5 * rng.choice(pool2) for i in range(k[j][c])]
            rng.shuffle(row); fives.append(row)
        rng.shuffle(fives)
'''
assert b.count(old) == 1; b = b.replace(old, new + old)
old = "('twoclass', 1, 25, 7), ('twoclass', 1, 25, 1), ('twoclass', 2, 25, 7), ('twoclass', 1, 25, 7)]"
assert b.count(old) == 1; b = b.replace(old, "('twoclass', 1, 25, 7), ('twoclass', 1, 25, 1), ('twoclass', 2, 25, 7), ('twoclass', 1, 25, 7), ('fives', 1, 5, 7), ('fives', 1, 25, 7), ('fives', 2, 5, 1), ('fives', 1, 5, 49)]")
b = b.replace("  twoclass  (added after the reports)", "  fives   (added after the reports) a way with two unions that are one full group (5,5,2,2,2) at one level (Statement O1)\n  twoclass  (added after the reports)")
old = "        if r['heavy']: nheavy += 1\n"
assert b.count(old) == 1; b = b.replace(old, old + "        nfv[r['fives']] = nfv.get(r['fives'], 0) + 1\n")
old = "    q = 0\n    while time.time() - t0 < secs:"
assert b.count(old) == 1; b = b.replace(old, "    q = 0; nfv = {}\n    while time.time() - t0 < secs:")
old = "    print('   largest |S\\'| of a multiset without a large union:', mx.get('S_nolarge', 0))\n"
assert b.count(old) == 1; b = b.replace(old, old + "    print('   multisets by the number of unions that are fives (number, multisets):', sorted(nfv.items()))\n")
open(D + 'battery.py', 'w').write(b)
print('rev_patch3: done')
