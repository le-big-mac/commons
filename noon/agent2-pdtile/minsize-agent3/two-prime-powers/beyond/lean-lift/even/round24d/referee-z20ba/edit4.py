p = 'rb7.py'; s = open(p).read()
def rep(old, new):
    global s
    assert s.count(old) == 1, old; s = s.replace(old, new)
rep("    sizes5 = list(rng.choice([(10, 4, 3, 3), (10, 4, 3, 3), (10, 4, 4, 2), (8, 4, 4, 4), (9, 4, 4, 3)]))",
    "    sizes5 = list(rng.choice([(10, 4, 3, 3), (10, 4, 3, 3), (10, 4, 3, 3), (10, 4, 3, 3), (10, 4, 4, 2), (8, 4, 4, 4), (9, 4, 4, 3)]))")
rep("    mode = rng.choice(['one', 'one', 'one', 'split', 'rand'])", "    mode = rng.choice(['one', 'one', 'one', 'one', 'one', 'split', 'rand'])")
rep("            if pats and rng.random() < 0.85:", "            if pats and rng.random() < 0.95:")
rep("    st = rng.choice(['b', 'b', 'c', 'a', 'near', 'rand'])", "    st = rng.choice(['b', 'b', 'b', 'c', 'a', 'a', 'near', 'rand'])")
rep("                d2[x] = h if rng.random() < 0.9 else rng.randrange(5); d3[x] = h3 if rng.random() < 0.9 else rng.randrange(5)",
    "                d2[x] = h if rng.random() < 0.97 else rng.randrange(5); d3[x] = h3 if rng.random() < 0.97 else rng.randrange(5)")
rep("    m7 = rng.choice(['copy', 'copy', 'copy', 'flat', 'c7'])", "    m7 = rng.choice(['copy', 'copy', 'copy', 'copy', 'flat', 'c7'])")
rep("        perm = rng.choice([(0, 1, 2), (0, 2, 1), (1, 2, 0), (1, 0, 2), (2, 0, 1), (2, 1, 0)])",
    "        perm = rng.choice([q for q in [(0, 1, 2), (0, 2, 1), (1, 2, 0), (1, 0, 2), (2, 0, 1), (2, 1, 0)] if ks[q[0]] + ks[q[1]] in EVEN7])")
i = s.index('         ("Z20\'s Fact 8 (c)"'); j = s.index('\n', i)
s = s[:i].rstrip().rstrip(',') + ']' + s[j:]
open(p, 'w').write(s)
