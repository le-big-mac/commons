p = 'hand864.py'; t = open(p).read()
old = "        if len(g2) == 5: second += [0, 1, 2, 3, 4]\n"
new = "        if len(g2) == 5: second += [t for t in range(5) for _ in range(g2[t])]\n"
assert t.count(old) == 1; open(p, 'w').write(t.replace(old, new))
