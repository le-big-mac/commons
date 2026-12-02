"""one-off edit of t_s24.py: two built structures for the placement delta2-66 (both pairs over the two classes of six):
'li' (A has signings bad at 35 and not at 5 or 7: the sums (5,5,-2,-2,-2)) and 'host' (modulus with 25: the two classes of
five of A are full groups modulo 25, the classes of four are two pairs modulo 25, and P, P' are congruent modulo 25)"""
s = open('t_s24.py').read()
a = "def build(pl, m7, m25, m3):\n"
assert s.count(a) == 1
s = s.replace(a, "def build(pl, m7, m25, m3, special=''):\n")
a = "    c5 = [v for v in left for _ in range(left[v])]; rng.shuffle(c5); r5 = c5 + cls5       # C first, then p1, p2, q, q'\n"
assert s.count(a) == 1
s = s.replace(a, a + "    base5 = list(r5)\n")
a = "        r5 = [r + 5 * d for r, d in zip(r5, d2)]\n"
assert s.count(a) == 1
s = s.replace(a, """        if special == 'host':
            for v, pi, qi in ((0, 20, 22), (1, 21, 23)):
                idx = [i for i in range(20) if base5[i] == v] + [pi]; perm = [0, 1, 2, 3, 4]; rng.shuffle(perm)
                for i, r in zip(idx, perm): d2[i] = r
                d2[qi] = d2[pi]
            for v in (2, 3, 4):
                idx = [i for i in range(20) if base5[i] == v]; rng.shuffle(idx); x, y = rng.randrange(5), rng.randrange(5)
                for i, r in zip(idx, [x, x, y, y]): d2[i] = r
""" + a)
a = "    else: r7 = [0] * 24\n"
assert s.count(a) == 1
s = s.replace(a, a + """    if special == 'li':
        for v, pi, qi in ((0, 20, 22), (1, 21, 23)):
            idx = [i for i in range(20) if base5[i] == v] + [pi]; perm = [0, 1, 2, 3, 4]; rng.shuffle(perm)
            for i, r in zip(idx, perm): r7[i] = r
            r7[qi] = r7[pi]
        for v in (2, 3, 4):
            idx = [i for i in range(20) if base5[i] == v]; rr = rng.randrange(7); vals = [5, 6, rr, rr]; rng.shuffle(vals)
            for i, r in zip(idx, vals): r7[i] = r
    if special == 'host':
        r7[22] = r7[20]; r7[23] = r7[21]
""")
a = "        B = build(pl, m7, m25, m3)\n"
assert s.count(a) == 1
s = s.replace(a, """        special = ''
        if pl == 'delta2-66': special = rng.choice(['', 'li', 'host'] if q5 > 5 else ['', 'li'])
        B = build(pl, m7, m25, m3, special)
""")
a = "        print('%s/%s/%s/%s %s' % (pl, m7, m25, m3, struct24.line(res, out)), flush=True)\n"
assert s.count(a) == 1
s = s.replace(a, "        print('%s/%s/%s/%s%s %s' % (pl, m7, m25, m3, '/' + special if special else '', struct24.line(res, out)), flush=True)\n")
open('t_s24.py', 'w').write(s)
print('patched')
