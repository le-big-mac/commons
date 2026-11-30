import re
def sub(s, old, new, count=1):
    assert s.count(old) >= 1, old[:60]
    return s.replace(old, new, count)
p = 'test_n20.py'; s = open(p).read()
s = sub(s, "from tables20 import T7_20, T11_20, T13_20, T5_20, T7PURE, top", "from tables20 import T7_20, T11_20, T13_20, T5_20, T7PURE, top, NS20")
s = sub(s, "(12, 2, 2, 2, 2): (130, 1842)}", "(12, 2, 2, 2, 2): (130, 1840)}      # 1840: the first referee's R2 (as returned: 1842)")
s = sub(s, "        assert c5 <= 1024 and cN <= 2076, (B, n, c5, cN)\n", "        assert c5 <= 1024 and cN <= 1906, (B, n, c5, cN)      # 1906: the first referee's R1 (as returned: 2076)\n")
s = sub(s, "    if cN == 2178:\n", """    # after the reports (R1's consequences): 2048 is the largest value outside (4,4,4,4,4), with its structures; under (4,4,4,4,4) 2178 or at most 2170
    g7 = one_group(B, 7, n)
    if g and g[1] == (4, 4, 4, 4, 4): assert cN == 2178 or cN <= 2170, (B, n, cN)
    else:
        assert cN <= 2048, (B, n, cN)
        if cN == 2048:
            assert g and g[1] == (6, 4, 4, 4, 2) and g7 and g7[1] == (4, 4, 4, 2, 2, 2, 2), (B, n); ATT['2048'] = ATT.get('2048', 0) + 1
    if g and g[1] == (6, 4, 4, 4, 2) and g7 and g7[1] == (4, 4, 4, 2, 2, 2, 2): assert cN == 2048, (B, n, cN)
    if g and g[1] == (4, 4, 4, 4, 4) and g7 and g7[1] == (4, 4, 4, 2, 2, 2, 2): assert cN == 2178, (B, n, cN)
    if cN == 2178:
""")
s = sub(s, "            x = 2 * int((here & ~lower).sum()); assert x <= cap, (B, n, q, x); note('X_%d' % q, x, B, n)\n", """            x = 2 * int((here & ~lower).sum()); assert x <= cap, (B, n, q, x); note('X_%d' % q, x, B, n)
            if q == 7 and first7_nosingle(B, n):       # after the reports: the 306 of Lemma C20 (7) by itself
                assert x <= 306, (B, n, x); note('X_7 without a single element at the first live level of 7', x, B, n)
            if q == 19 and n % 19 == 0 and len({b % 19 for b in B}) == 19: ATT['a full group at 19'] = ATT.get('a full group at 19', 0) + 1
""")
s = sub(s, "    assert c11 <= 20 and c13 <= 6 and not (c11 and c13) and not ((c11 or c13) and c7), (B, n, c11, c13, c7)\n", """    assert c11 <= 20 and c13 <= 6 and not ((c11 or c13) and c7), (B, n, c11, c13, c7)      # as returned also 'not (c11 and c13)', which is false (the first referee)
    if c11 and c13: ATT['both kinds 11 and 13'] = ATT.get('both kinds 11 and 13', 0) + 1; note('kinds 11 and 13 together', c11 + c13, B, n)
""")
s = sub(s, "def crt(res):", """def first7_nosingle(B, n):
    i = 1
    while n % 7 ** i == 0:
        groups = {}
        for b in B:
            g = groups.setdefault(b % 7 ** (i - 1), {}); g[b % 7 ** i] = g.get(b % 7 ** i, 0) + 1
        full = [g for g in groups.values() if len(g) == 7]
        if full: return all(min(g.values()) >= 2 for g in full)
        i += 1
    return False
def crt(res):""")
s = sub(s, "    if fam == 'pairs':\n        n = rng.choice([35, 175, 245, 385, 455, 595, 55, 77, 85, 1225]); return n, build(n, {})\n", """    if fam == 'pairs':
        n = rng.choice([35, 175, 245, 385, 455, 595, 55, 77, 85, 1225, 143, 1001, 95]); return n, build(n, {})
    if fam == 'both':             # after the reports: the first referee's multiset on Z_1001 with both kinds 11 and 13, and neighbours
        n = 1001; B = [0, 0, 133, 140, 143, 280, 286, 420, 427, 429, 567, 572, 707, 714, 715, 847, 854, 858, 924, 994]
        for _ in range(rng.choice([0, 0, 1, 1, 2])): B[rng.randrange(20)] = rng.choice([rng.randrange(n), B[rng.randrange(20)]])
        return n, B
    if fam == 'nineteen':         # after the reports: a full group at 19 (nineteen classes), the twentieth element in one of them or anywhere
        n = rng.choice([95, 133, 665]); rest = [q for q in pp(n) if q != 19]; cls = list(range(19)); rng.shuffle(cls)
        base = cls + [cls[0] if rng.random() < 0.7 else rng.randrange(19)]; zero = {x: rng.randrange(x) for x in rest}
        return n, [crt([(19, c)] + [(x, zero[x] if rng.random() < 0.85 else rng.randrange(x)) for x in rest]) for c in base]
    if fam == 'nosingle':         # after the reports: one full group of 7 without a single element (the structures of the list with a number), residues of 5 from a palette
        n = rng.choice([35, 35, 175]); q5 = 25 if n == 175 else 5; cand = [k for k, v in NS20.items() if v > 0]; (sz, R) = rng.choice(cand)
        cls = rng.sample(range(7), 7); pal = rng.sample(range(q5), rng.randint(1, min(q5, 4))); B = []
        for c, k in zip(cls, sz):
            left = k
            while left:
                a = rng.choice(pal); t = 2 if left >= 2 and rng.random() < 0.8 else 1; B += [(c, a)] * t; left -= t
        while len(B) < 20: B.append((rng.choice(cls[:2]), rng.choice(pal)))
        return n, [crt([(7, c), (q5, a)]) for c, a in B[:20]]
""")
open(p, 'w').write(s)
p = 'test_pairs20.py'; s = open(p).read()
s = sub(s, "from tables20 import P108, P126, P866, L173, L155", "from tables20 import P108, P126, P866, L173, L155, P88S, P106S")
s = sub(s, "SIZES, CAP, MODS, THIRD = {'p108':", "SIZES, CAP, MODS, THIRD = {'p88': ((8, 8), P88S, [81, 243, 135, 405, 729, 1215], False), 'p106': ((10, 6), P106S, [81, 135, 243, 405, 189], False), 'p108':")
open(p, 'w').write(s)
p = 'test_rows20.py'; s = open(p).read()
s = sub(s, "from tables20 import row, ROW, SPLITS, NSTAR", "from tables20 import row2 as row, ROW2 as ROW, SPLITS, NSTAR, S884H      # after the reports: the columns and rows as they now stand")
s = sub(s, "            other = c(II & ~F0 & ~E)\n", """            other = c(II & ~F0 & ~E)
            if s == (8, 8, 4) and len({b % 5 for b in B}) == 5 and all(sum(1 for b in B if b % 5 == r) == 4 for r in range(5)):   # (4,4,4,4,4) at level 1 of 5
                assert other <= S884H, (B, n, other); H884[0] += 1; H884[1] = max(H884[1], other)
""")
s = sub(s, "MAXP = {}; CNT = {}\n", "MAXP = {}; CNT = {}; H884 = [0, 0]\n")
s = sub(s, "         ('my search A, (13,4,3)'", "         ('the third referee\\'s multiset for III of (16,2,2)', 8505, [1647, 1647, 1656, 1656, 2133, 2133, 2988, 2988, 3654, 3654, 5580, 5580, 6300, 6300, 8172, 8172, 1, 1, 2, 2]),\n         ('my search A, (13,4,3)'")
s = sub(s, "    pool = [s for s in SPLITS if len(s) > 1 and (kind in ('all', 'built') or (kind == 'even') == all(x % 2 == 0 for x in s))]\n", "    pool = [s for s in SPLITS if len(s) > 1 and (kind in ('all', 'built') or (kind == 'even') == all(x % 2 == 0 for x in s))]\n    if kind == 'changed': pool = [(8, 8, 4), (8, 8, 4), (10, 6, 4), (10, 8, 2), (8, 8, 4)]\n")
s = sub(s, "        B = gen(n, s) if kind != 'built' else gen_built(n, s)\n        if kind != 'built' and rng.random() < 0.3:", "        B = gen(n, s) if kind not in ('built', 'changed') else (gen_built(n, s) if kind == 'built' else gen_h(n, s))\n        if kind not in ('built', 'changed') and rng.random() < 0.3:")
s = sub(s, "t0 = time.time()\nif kind == 'named':", '''def gen_h(n, s):
    """after the reports: ten pairs with the classes s modulo 3 and, two times in three, (4,4,4,4,4) modulo 5; (4,4,4,2,2,2,2) modulo 7 half the time"""
    qs = [q for p, q in lib20.ppfac(n)]; q3 = qs[0]; res3 = rng.sample(range(3), 3); lab3 = [res3[t] for t, k in enumerate(s) for _ in range(k // 2)]
    lab5 = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4] if rng.random() < 0.67 else [rng.randrange(5) for _ in range(10)]; rng.shuffle(lab5)
    lab7 = [0, 0, 1, 1, 2, 2, 3, 4, 5, 6] if rng.random() < 0.5 else [rng.randrange(7) for _ in range(10)]; rng.shuffle(lab7)
    pal3 = [3 * x for x in rng.sample(range(q3 // 3), rng.randint(1, min(q3 // 3, 5)))]; B = []
    for u in range(10):
        res = [(q3, (lab3[u] + rng.choice(pal3)) % q3)] + [(q, (lab5[u] if q == 5 else lab7[u] if q == 7 else 0) % q) for q in qs[1:]]
        x = lib_crt(res); B += [x, x]
    return B
t0 = time.time()
if kind == 'named':''')
s = sub(s, "    print('| first split | multisets | II other: met / column", "    if H884[0]: print('(8,8,4) under (4,4,4,4,4) at 5: %d multisets, the largest |S\\'| met %d, asserted at most %d' % (H884[0], H884[1], S884H))\n    print('| first split | multisets | II other: met / column")
open(p, 'w').write(s)
print('three test programs edited')
