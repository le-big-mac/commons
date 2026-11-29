"""adds to gen_fam of t12test.py the kind 'z' (never drawn by the family itself; t12y.py asks for it): split (8,2,2) where both
ten-element multisets C_8 u P, C_8 u P' carry the signing of N' of the second kind of N1's Lemma N (two full groups (1,1,1,1,1) of 5);
and lets t12y.py take the kind as its third argument"""
p = open('t12test.py').read()
old = "    for p, a in f.items():\n        r = None\n        if p == 5 and g5: r = place(5, a, g5, m, rng)\n"
new = ("    if kind == 'z':                                 # C_8 = four and four single elements of two full groups of 5; P = (p1, p2), P' = (q1, q2) fill the fifth subclasses\n"
       "        idx = list(range(m)); rng.shuffle(idx); c = idx[:8]; p1, p2, q1, q2 = idx[8:]\n"
       "        g5 = [[[x] for x in c[:4]] + [[p1, q1]], [[x] for x in c[4:]] + [[p2, q2]]]; g3 = ([c, [p1, p2], [q1, q2]], None)\n") + old
assert old in p and "kind == 'z'" not in p; open('t12test.py', 'w').write(p.replace(old, new))
y = open('t12y.py').read()
old = "        return 'y' if ('y' in seq and 'e1' in seq) else super().choice(seq)"
assert old in y
y = y.replace(old, "        return KIND if ('y' in seq and 'e1' in seq) else super().choice(seq)")
y = y.replace("rng = R(int(sys.argv[1])); t0 = time.time(); k = 0", "KIND = sys.argv[3] if len(sys.argv) > 3 else 'y'; MODS = (105, 315, 525, 735) if KIND == 'y' else (75, 225, 525, 675)\nrng = R(int(sys.argv[1])); t0 = time.time(); k = 0")
y = y.replace("    for n in (105, 315, 525, 735):", "    for n in MODS:")
old = "T.report(\"the kind 'y' alone (split (8,2,2); both ten-element multisets with the third kind of N'), about 3 in 10 with one residue redrawn; moduli 105, 315, 525, 735\")"
assert old in y
y = y.replace(old, "T.report(\"the kind '%s' alone (split (8,2,2); both ten-element multisets with the %s kind of N'), about 3 in 10 with one residue redrawn; moduli %s\" % (KIND, 'third' if KIND == 'y' else 'second', ', '.join(str(n) for n in MODS)))")
y = y.replace("usage: t12y.py SEED SECONDS", "usage: t12y.py SEED SECONDS [y|z]   (z: see addz.py)")
open('t12y.py', 'w').write(y); print('ok')
