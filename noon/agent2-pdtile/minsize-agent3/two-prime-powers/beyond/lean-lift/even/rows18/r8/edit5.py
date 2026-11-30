def sub(p, old, new, cnt=1):
    t = open(p).read(); assert t.count(old) == cnt, (p, old[:50], t.count(old)); open(p, 'w').write(t.replace(old, new))
sub('hand864.py', "    elif base == 'h2':", """    elif base == 'h6':
        twelve = [(0, r) for r in range(6)] + [(1, 6), (1, 6), (1, 6), (2, 6), (3, 6), (4, 6)]
        if rng.random() < 0.8: rng.shuffle(twelve)
        y5 = [1, 2, 2, 2, 3, 4]; u = rng.random()
        y7 = [rng.randrange(7) for _ in range(6)] if u < 0.5 else ([rng.choice([0, 6]) for _ in range(6)] if u < 0.7 else [r for r in rng.sample(range(7), 3) for _ in range(2)])
        els = twelve[:8] + list(zip(y5, y7)) + twelve[8:]
        B = [r8lib.crt([c, a, b], [3, 5, 7]) for c, (a, b) in zip(CL, els)]; n = 105
    elif base == 'h2':""")
sub('hand864.py', " h4  the middle case:", " h6  (6,4,4,2,2) with k_Y = (0,1,3,1,1): X u Z = the class of six and (3,1,1,1) in the others; modulo 7 the six of c_1\n     in six classes and the six others in the seventh (so that N'(X u Z) has signings with largest prime 7: n_Y = 6);\n     the twelve dealt to X and Z at random; Y at random modulo 7.                                         on Z_105\n h4  the middle case:")
sub('met864.py', "'t-h5-1.out', 't-rand-2.out', 't-tree-2.out']", "'t-h5-1.out', 't-h6-1.out', 't-rand-2.out', 't-tree-2.out']")
sub('part3.tpl', "h5: one of h1 to h4 at random with every element b replaced by 3b + 1 on the modulus 3n (split level 2; on Z_315, Z_225, Z_1575):\n", "h5: one of h1 to h4 at random with every element b replaced by 3b + 1 on the modulus 3n (split level 2; on Z_315, Z_225, Z_1575); h6: (6,4,4,2,2) with k_Y = (0,1,3,1,1) and n_Y = 6 (the twelve elements X ∪ Z have a class of six at 5 and (6,1^6) at 7: the signings of N′(X ∪ Z) with largest prime 7; the other builders never made n_Y = 4 or 6 under (6,4,4,2,2)):\n")
sub('part3.tpl', "@@t-h5-1.out@@^hand|count  \\(|count  eighteen|largest met  (BAD|S|S \\+ N|nX|nY|nZ|tX|tY|tZ): |equality|no assertion|a multiset\n", "@@t-h5-1.out@@^hand|count  \\(|count  eighteen|largest met  (BAD|S|S \\+ N|nX|nY|nZ|tX|tY|tZ): |equality|no assertion|a multiset\n@@t-h6-1.out@@^hand|count  \\(|count  eighteen|largest met  (BAD|S|S \\+ N|nX|nY|nZ|tX|tY|tZ|S under.*): |equality|no assertion|a multiset\n")
print('edits made')
