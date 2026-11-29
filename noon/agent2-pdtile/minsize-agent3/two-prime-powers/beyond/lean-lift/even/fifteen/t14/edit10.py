p = '/home/agent3/lean/lift-check/even/fifteen/t14/srchE.py'; s = open(p).read()
old = "        for _ in range(rng.randint(1, 4)): B[rng.randrange(m)] = rng.randrange(n)\n"
new = "        for _ in range(rng.randint(0, 2)): B[rng.randrange(m)] = rng.randrange(n)\n"
assert s.count(old) == 1; s = s.replace(old, new)
old = "        T = 2.0 * (0.3 / 2.0) ** (step / STEPS)\n"; new = "        T = 0.7 * (0.15 / 0.7) ** (step / STEPS)\n"
assert s.count(old) == 1; s = s.replace(old, new)
open(p, 'w').write(s); print('edited')
