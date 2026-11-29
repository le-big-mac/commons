s = open('test15.py').read()
a = "def key5(fulls, m):\n    gs = tuple(sorted(s for s, R, _ in fulls)); return (gs, m - sum(sum(g) for g in gs))\n"
b = "def b5(T, fulls, m):\n    \"\"\"the table's number for one level of 5 (0 if a full group has sizes of both parities)\"\"\"\n    gs = tuple(sorted(s for s, R, _ in fulls))\n    if any(len({r % 2 for r in g}) > 1 for g in gs): return 0\n    return T[(gs, m - sum(sum(g) for g in gs))]\n"
assert s.count(a) == 1; s = s.replace(a, b)
for T in ('T5_15', 'T5_14', 'T5_9'):
    for lvn in ('lv[5][i]', 'lv[i]'):
        old = "%s[key5(%s, m)]" % (T, lvn)
        s = s.replace(old, "b5(%s, %s, m)" % (T, lvn))
assert 'key5' not in s
a = "if apart and eq and rng.random() < 0.15:"; assert s.count(a) == 1
s = s.replace(a, "if apart and eq and len(tail) > 0 and rng.random() < 0.15:")
a = "    elif mode == 'c14': analyse14(gen14(n))if False else analyse14(gen14(n), n)\n"; assert s.count(a) == 1
s = s.replace(a, "    elif mode == 'c14': analyse14(gen14(n), n)\n")
open('test15.py', 'w').write(s)
