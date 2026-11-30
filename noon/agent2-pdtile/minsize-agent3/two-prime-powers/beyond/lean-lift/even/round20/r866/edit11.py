s = open('prof2.py').read()
old = "st = Counter(); t0 = time.time(); n_items = 0; mx = Counter()\n"
new = '''def special2(r, n, a, m):
    """classes whose bad signings outside F_0 need a full group of 5 or 7: six of 3-split (4,1,1); eight of 3-splits (6,1,1), (4,3,1)"""
    opts = []
    if r == 6 and m % 5 == 0: opts.append(([0, 0, 0, 0, 1, 2], 5, [1, 2, 3, 4, 0, 0]))
    if r == 8 and m % 7 == 0: opts.append(([0] * 6 + [1, 2], 7, [1, 2, 3, 4, 5, 6, 0, 0]))
    if r == 8 and m % 5 == 0: opts += [([0] * 6 + [1, 2], 5, [0, 0, 0, 1, 2, 3, 4, 4]), ([0, 0, 0, 0, 1, 1, 1, 2], 5, [1, 2, 3, 4, 0, 0, 0, 0])]
    if not opts: return None
    t3, q, tq = rng.choice(opts); k = rng.randrange(0, a); c = rng.randrange(3 ** a); f = rng.randrange(1, q); rest = m // q
    out = []
    for x, y in zip(t3, tq):
        res = [((x * 3 ** k + c) % 3 ** a, 3 ** a), (y * f % q, q)] + ([(0, rest)] if rest > 1 else []); b = 0
        for ai, mi in res: M = n // mi; b += ai * M * pow(M, -1, mi)
        out.append(b % n)
    return out
st = Counter(); t0 = time.time(); n_items = 0; mx = Counter()
'''
assert s.count(old) == 1; s = s.replace(old, new)
old = "        n, a, m = rng.choice(MODS); r = rng.choice([6, 8, 8]); K = gen(r, n, a, m)\n        if rng.random() < 0.4: K = [K[i // 2 * 2] for i in range(len(K))]\n"
new = "        n, a, m = rng.choice(MODS); r = rng.choice([6, 8, 8]); K = gen(r, n, a, m)\n        if rng.random() < 0.4: K = [K[i // 2 * 2] for i in range(len(K))]\n        if rng.random() < 0.2: K = special2(r, n, a, m) or K\n"
assert s.count(old) == 1; s = s.replace(old, new)
open('prof2.py', 'w').write(s)
