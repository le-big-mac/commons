p = 'climb15.py'; s = open(p).read()
old = "    A = comps[0][1]; j0 = 1 if (A < 3 or rnd.random() < 0.8) else 2\n"
new = "    A = comps[0][1]; j0 = 1 if (A < 3 or rnd.random() < 0.8) else 2\n    if len(split) == 1: j0 = A                              # (15): never splits, all residues modulo 3^A equal\n"
assert s.count(old) == 1; s = s.replace(old, new); open(p, 'w').write(s)
