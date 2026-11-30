# one-off edits of the test programs after the referees' reports (run through the cap script); no counting
s = open('tables18.py').read()
old = "assert ROW[(6, 6, 6)] == 8984"
new = old + "; ROWOLD[(6, 6, 6)] = 8984"
assert old in s; open('tables18.py', 'w').write(s.replace(old, new))
# ---- test_rows.py
t = open('test_rows.py').read()
old = "    assert out['N'] <= tables18.NSTAR and out['III'] <= iii and out['BAD'] <= row, (B, n, s, out)\n"
new = old + "    if s == (15, 3): assert out['III'] <= tables18.L153B, (B, n, out)        # Lemma L153 (b): 5592 by the level\n"
assert old in t; t = t.replace(old, new)
old = "n666 = 0; s666 = Counter(); c666 = Counter()\n"
new = """for s in ((15, 3), (10, 6, 2), (8, 8, 2)):      # added after the reports: more multisets for the three rows of the third referee's lemmas
    for it in range(8 * PER):
        n = rng.choice(MODS + [1215, 2835]); B = build(s + (0,) * (3 - len(s)), n)
        j0, cl = split_level(B, n)
        if j0 != 1 or tuple(sorted(cl.values(), reverse=True)) != s: continue
        got, out = check(B, n, s); cnt[s] += 1; more[s] = max(more[s], out['III'])
        if out['BAD'] > best.get(s, (-1,))[0]: best[s] = (out['BAD'], out, n, B)
""" + old
assert old in t; t = t.replace(old, new)
old = "best = {}; cnt = Counter()\n"
new = "best = {}; cnt = Counter(); more = Counter()\n"
assert old in t; t = t.replace(old, new)
old = "for s in ((6, 6, 6), (14, 2, 2), (10, 4, 4), (8, 6, 4)):"
new = "print('the rows (15,3), (10,6,2), (8,8,2): largest III outside F_0 met in the added loop: %s (asserted bounds: %d and, by the level, %d; %d; %d)' % (', '.join('%s: %d' % (str(k).replace(' ', ''), v) for k, v in more.items()), tables18.L153, tables18.L153B, 2 * tables18.P106, 2 * tables18.P88))\n" + old
assert old in t; t = t.replace(old, new)
open('test_rows.py', 'w').write(t)
open('extra_rows.txt', 'a').write('''# added after the referees' reports: multisets that the reports name
2835:558,558,646,646,1032,1355,1355,1463,1463,1555,1555,1599,1924,1924,2037,2381,2381,2604
105:7,14,15,28,30,35,35,45,49,56,60,70,70,75,77,90,91,98
8505:7,7,77,77,171,171,3285,3285,3546,3546,4185,4185,5922,5922,6273,6273,7299,7299
2835:66,66,443,443,928,928,1170,1170,1272,1272,1560,1560,1738,1738,2184,2184,2468,2468
2835:453,453,672,672,961,961,1350,1350,1509,1509,1951,1951,2171,2171,2306,2306,2401,2401
2835:191,191,408,408,574,574,614,614,1411,1411,1438,1438,2022,2022,2115,2115,2252,2252
''')
# ---- test_c18.py: 252 at 7 (Remark C18'), (d) down to 140, four more structures for the builder
c = open('test_c18.py').read()
old = "    assert v['P5'] <= 512 and v['X7'] <= 254 and v['X11'] <= 26 and v['X13'] <= 8 and v['NP'] <= 544, (B, n, v)"
new = "    assert v['P5'] <= 512 and v['X7'] <= 252 and v['X11'] <= 26 and v['X13'] <= 8 and v['NP'] <= 544, (B, n, v)     # 252: Remark C18' (254 as returned)\n    assert not (163 <= v['P5'] <= 168) and not (141 <= v['P5'] <= 159), (B, n, v)                                          # Remark N18' (i)"
assert old in c; c = c.replace(old, new)
old = "    if 168 < v['P5'] <= 256: assert v['NP'] <= v['P5'] + 32, (B, n, v); midc[0] += 1; midc[1] = max(midc[1], v['NP'])   # Lemma N18 (d)"
new = "    if 140 < v['P5'] <= 256: assert v['NP'] <= v['P5'] + 32, (B, n, v); midc[0] += 1; midc[1] = max(midc[1], v['NP']); low[0] += v['P5'] <= 168   # Lemma N18 (d) and Remark N18' (ii)\n    if v['P5'] <= 140: assert v['NP'] <= 428, (B, n, v)\n    if v['NP'] > 512: assert structure5(B, min(counting)) == (((4, 4, 4, 4, 2),), 0), (B, n, v)                          # Remark N18' (iii)"
assert old in c; c = c.replace(old, new)
old = "midc = [0, 0]\n"
new = "midc = [0, 0]; low = [0]\n"
assert old in c; c = c.replace(old, new)
old = "print('Lemma N18 (c), (d): asserted NP <= P5 + 288 for every multiset, and NP <= P5 + 32 for the %d multisets with 168 < P5 <= 256 (largest NP met among them: %d)' % tuple(midc))"
new = "print('Lemma N18 (c), (d) and Remark N18\\': asserted NP <= P5 + 288 for every multiset, P5 never in 141..159 or 163..168, and NP <= P5 + 32 for the %d multisets with 140 < P5 <= 256 (largest NP met among them: %d; %d of them with P5 <= 168)' % (midc[0], midc[1], low[0]))"
assert old in c; c = c.replace(old, new)
old = "           ((6, 2, 2, 2, 2), (4,)), ((5, 3, 3, 1, 1), (1, 1, 1, 1, 1)), ((5, 3, 1, 1, 1), (3, 1, 1, 1, 1)), ((5, 1, 1, 1, 1), (3, 3, 1, 1, 1))]"
new = "           ((6, 2, 2, 2, 2), (4,)), ((5, 3, 3, 1, 1), (1, 1, 1, 1, 1)), ((5, 3, 1, 1, 1), (3, 1, 1, 1, 1)), ((5, 1, 1, 1, 1), (3, 3, 1, 1, 1)),\n           ((3, 3, 3, 3, 1), (1, 1, 1, 1, 1)), ((3, 3, 3, 1, 1), (3, 1, 1, 1, 1)), ((3, 3, 1, 1, 1), (3, 3, 1, 1, 1)), ((4, 2, 2, 2, 2), (6,)), ((4, 2, 2, 2, 2), (4, 2)), ((4, 2, 2, 2, 2), (2, 2, 2))]"
assert old in c; c = c.replace(old, new)
c = c.replace("print('largest values met: ' + ', '.join('%s %d' % (k, mx[k]) for k in ('NP', 'P5', 'X7', 'X11', 'X13', 'A', 'A7', 'A11', 'A13')) + '  (asserted bounds: 544, 512, 254, 26, 8, 32, 32, 6, 2)')", "print('largest values met: ' + ', '.join('%s %d' % (k, mx[k]) for k in ('NP', 'P5', 'X7', 'X11', 'X13', 'A', 'A7', 'A11', 'A13')) + '  (asserted bounds: 544, 512, 252, 26, 8, 32, 32, 6, 2)')")
assert "asserted bounds: 544, 512, 252" in c
open('test_c18.py', 'w').write(c)
# ---- test_e666.py: the last case by the second report's change 4, (d) down to 140
e = open('test_e666.py').read()
old = "    if 168 < P5 <= 256: assert N <= P5 + 32, (B, n, N, P5); mid[0] += 1; mid[1] = max(mid[1], S + N)   # Lemma N18 (d)\n"
new = "    if 140 < P5 <= 256: assert N <= P5 + 32, (B, n, N, P5); mid[0] += 1; mid[1] = max(mid[1], S + N)   # Lemma N18 (d), Remark N18' (ii)\n    if P5 <= 168: assert S + N <= 536, (B, n, S, N, P5); last[0] += 1; last[1] = max(last[1], S + N); last[2] = max(last[2], S)   # Remark E666'\n    if P5 <= 140: assert S + N <= 524 and N <= 428, (B, n, S, N, P5)\n"
assert old in e; e = e.replace(old, new)
old = "mid = [0, 0]\n"
new = "mid = [0, 0]; last = [0, 0, 0]\n"
assert old in e; e = e.replace(old, new)
old = "print('values of |S′| other than 0"
new = "print('added after the reports: asserted |S′| + |N′| <= 536 for the %d multisets with at most 168 such signings (largest sum met %d, largest |S′| met %d), <= 524 and |N′| <= 428 with at most 140; |N′| at most that number + 32 between 141 and 256' % tuple(last))\nprint('values of |S′| other than 0"
assert old in e; e = e.replace(old, new)
old = "OTHER = ["
new = "OTHER = [(6, 3, 3, 3, 3), (5, 4, 3, 3, 3), (4, 4, 4, 3, 3), "
assert old in e; e = e.replace(old, new, 1)
open('test_e666.py', 'w').write(e)
# ---- test_c18b.py: the first report's multisets
b = open('test_c18b.py').read()
old = "for name, n, res in NAMED:"
new = """for name, n, B in (("the first report's multiset on Z_77 (no live level of 11)", 77, [0, 0, 0, 0, 11, 11, 11, 11, 22, 22, 33, 33, 44, 44, 55, 55, 66, 66]),
                   ("the first report's multiset on Z_91 (no live level of 13)", 91, [0, 0, 0, 0, 13, 13, 13, 13, 26, 26, 39, 39, 52, 52, 65, 65, 78, 78]),
                   ("the first report's ((9,4,1^5);0) at 7 on Z_35", 35, [0, 2, 5, 9, 10, 15, 15, 15, 15, 15, 15, 15, 15, 15, 16, 20, 23, 25]),
                   ("the first report's ((12,1^6);0) at 7 on Z_35", 35, [0, 1, 5, 8, 10, 15, 15, 15, 15, 15, 15, 15, 15, 20, 22, 25, 29, 30]),
                   ("the first report's (4,4,4,4,2) at 5 with (4,4,2^5) at 7 on Z_35", 35, [0, 0, 0, 0, 1, 1, 1, 1, 2, 2, 17, 17, 18, 18, 33, 33, 34, 34])):
    v = analyse(B, n); assert v['X7'] <= 252
    print('%s: %s' % (name, ', '.join('%s %d' % kv for kv in v.items())), flush=True)
""" + old
assert old in b; b = b.replace(old, new)
open('test_c18b.py', 'w').write(b)
print('patched')
