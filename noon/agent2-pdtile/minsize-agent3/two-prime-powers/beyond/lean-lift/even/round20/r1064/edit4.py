# one-off edit of t_pairs.py: a third argument 'target': X is built with a prescribed 3-split at level 1 (every 3-split of ten
# elements with a split in turn), Y as three pairs, or (4,1,1), or (3,3), splitting at a deeper level (so that v_Y > j_X: case
# (C2b)) or at level 1; the climb keeps a move only if the 3-split of X at level 1 is unchanged.
t = open('t_pairs.py').read()
old = "    MODS = [(4, 1), (5, 1), (4, 5), (3, 35), (4, 7), (5, 5), (3, 5), (3, 7)]\n"
new = old + """    TARGET = len(sys.argv) > 3 and sys.argv[3] == 'target'
    SPLITS = [(8, 2), (7, 3), (6, 4), (5, 5), (8, 1, 1), (6, 3, 1), (5, 4, 1), (6, 2, 2), (5, 3, 2), (4, 4, 2), (4, 3, 3), (7, 2, 1), (9, 1)]
    def sub(sz, K, l0):
        return [3 ** (l0 - 1) * 0 + 3 * t for t in digits(rng, sz, K - 1, rng.random() < 0.6)]      # residues that are 0 modulo 3
    def target_pair(K, m):
        sp = rng.choice(SPLITS); dg = rng.sample(range(3), len(sp)); res = []
        for part, g in zip(sp, dg): res += [g + x for x in sub(part, K, 2)]
        ykind = rng.choice(['222', '222', '222', '411', '33']); lv = rng.randint(1, K - 1)       # the level at which Y splits
        base = 3 ** (lv - 1)
        if ykind == '222': yres = [g * base + 3 * base * h for g, h0 in zip(rng.sample(range(3), 3), (0, 0, 0)) for h in (0, 0)]
        elif ykind == '411': yres = [0] * 4 + [base, 2 * base]
        else:
            lv2 = rng.randint(lv + 1, K); b2 = 3 ** (lv2 - 1); yres = [0, b2, 2 * b2, base, base + b2, base + 2 * b2]
        return lift(rng, res, K, m), lift(rng, yres, K, m), sp
"""
assert t.count(old) == 1; t = t.replace(old, new)
old = "        X = lift(rng, digits(rng, 10, K, rng.random() < 0.6), K, m); Y = lift(rng, digits(rng, 6, K, rng.random() < 0.6), K, m)\n"
new = "        if TARGET:\n            X, Y, sp0 = target_pair(K, m)\n        else:\n            X = lift(rng, digits(rng, 10, K, rng.random() < 0.6), K, m); Y = lift(rng, digits(rng, 6, K, rng.random() < 0.6), K, m)\n"
assert t.count(old) == 1; t = t.replace(old, new)
old = "            c2, case2 = check(X2, Y2, n, stats)\n"
new = "            if TARGET and (T is X2) and lib20.classes(X2, 3) != lib20.classes(X, 3): continue\n" + old
assert t.count(old) == 1; t = t.replace(old, new)
open('t_pairs.py', 'w').write(t); print('edit made')
