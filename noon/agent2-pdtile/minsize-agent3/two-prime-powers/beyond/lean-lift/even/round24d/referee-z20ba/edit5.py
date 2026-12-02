p = 'rb7.py'; s = open(p).read()
def rep(old, new):
    global s
    assert s.count(old) == 1, old; s = s.replace(old, new)
rep("        for f in (1, 2, 3):\n            s = sizes5[f]\n            pats =", "        for f in sorted((1, 2, 3), key=lambda f: (sizes5[f] != 3, f)):       # the classes of three first\n            s = sizes5[f]\n            pats =")
rep("    row = force_row or rng.choice([(16, 2, 2), (16, 2, 2), (12, 4, 4), (10, 6, 4), (10, 6, 4), (12, 6, 2), (14, 4, 2), (8, 6, 6), (8, 8, 4), (10, 8, 2)])",
    "    row = force_row or rng.choice([(16, 2, 2), (16, 2, 2), (12, 4, 4), (12, 4, 4), (10, 6, 4), (10, 6, 4), (12, 6, 2), (12, 6, 2), (14, 4, 2), (14, 4, 2), (8, 6, 6), (8, 8, 4), (10, 8, 2)])")
open(p, 'w').write(s)
