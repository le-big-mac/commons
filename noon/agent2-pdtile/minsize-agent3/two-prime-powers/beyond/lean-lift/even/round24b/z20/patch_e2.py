"""one-off edit (last replacements): test_e2.py = test_e.py with the modulus Z_5145 = Z_(3*5*343) added (three levels of 7,
shapes (A) and (B) also at level 3) and one more assertion: when FORM(l) holds, l is the ONLY live level of 7 of C.
It also counts the multisets WITHOUT FORM that have two or more live levels of 7 (so that the assertion can bite)."""
p = 'test_e2.py'; s = open(p).read()
def sub(old, new):
    global s
    assert s.count(old) == 1, old[:60]; s = s.replace(old, new)
sub("    mods = rng.choice(([5, 7], [25, 7], [5, 49], [5, 49], [5, 49]))", "    mods = rng.choice(([5, 7], [5, 49], [5, 49], [5, 343], [5, 343], [5, 343]))")
sub("    q = mods[1]; kind = rng.choice(('A1', 'A1', 'A2', 'B2', 'B2', 'random', 'pairs'))\n    if q == 7 and kind in ('A2', 'B2'): kind = 'A1'",
    "    q = mods[1]; kind = rng.choice(('A1', 'A1', 'A2', 'B2', 'B2', 'random', 'pairs', 'deep'))\n    if q == 7 and kind in ('A2', 'B2'): kind = 'A1'\n    top = q // 7                 # the level below the top one: shapes (A2), (B2) are laid at the TOP level of 7 of the modulus")
sub("lift = (lambda c: c) if kind == 'A1' and q == 7 else (lambda c: c + 7 * rng.randrange(7)) if kind == 'A1' else (lambda c: base + 7 * c)",
    "base = rng.randrange(top) if top > 1 else 0\n        lift = (lambda c: c) if kind == 'A1' and q == 7 else (lambda c: c + 7 * rng.randrange(q // 7)) if kind == 'A1' else (lambda c: base + top * c)")
sub("        g1, g2 = rng.sample(range(7), 2); a1 = rng.randrange(1, 8)\n        cl14 = [g1 + 7 * c for c in range(7)] + [g2 + 7 * c for c in range(7)]",
    "        g1, g2 = rng.sample(range(top), 2); a1 = rng.randrange(1, 8)\n        cl14 = [g1 + top * c for c in range(7)] + [g2 + top * c for c in range(7)]")
sub("    elif kind == 'pairs':", "    elif kind == 'deep':          # many elements together at the lower levels: several live levels of 7 are possible\n        r7 = [rng.randrange(7) + 7 * rng.choice((0, 0, 1, 2, 3, 4, 5, 6)) * (q > 7) + 49 * rng.randrange(7) * (q > 49) for _ in range(20)]\n    elif kind == 'pairs':")
sub("    ls = form(C, n)\n", "    ls = form(C, n)\n    live = []; lv = 1\n    while n % 7 ** lv == 0:\n        groups = {}\n        for x in C: groups.setdefault(x % 7 ** (lv - 1), set()).add(x % 7 ** lv)\n        if any(len(g) == 7 for g in groups.values()): live.append(lv)\n        lv += 1\n    if ls: assert live == ls, (C, n, ls, live)            # FORM(l): l is the only live level of 7 of C\n    else: MULTI[0] += len(live) >= 2\n")
sub("t0 = time.time(); num = 0;", "MULTI = [0]\nt0 = time.time(); num = 0;")
sub("print('   by the kind of multiset", "print('   added assertion held: whenever FORM(l) holds, l is the only live level of 7 of C; multisets WITHOUT FORM that have two or more live levels of 7: %d' % MULTI[0])\nprint('   by the kind of multiset")
s = s.replace("usage: test_e.py SEED SECONDS", "test_e2.py: with Z_5145 and the assertion on the one live level (see patch_e2.py).   usage: test_e2.py SEED SECONDS")
open(p, 'w').write(s); print('patched')
