s = open('testh24.py').read()
a = "            elif k == 3: l = [r0] + [rng.choice(few)] * 2\n"
b = "            elif k == 3: l = [r0] * 3 if rng.random() < 0.5 else [r0] + [rng.choice(few)] * 2\n"
assert s.count(a) == 1; s = s.replace(a, b)
a = "            r7 = [rng.choice(rng.sample(range(7), 3)) for _ in range(24)]\n            r7 = by_sizes("
b = "            r7 = [rng.choice(rng.sample(range(7), 3)) for _ in range(24)] if rng.random() < 0.3 else by_sizes("
assert s.count(a) == 1; s = s.replace(a, b)
a = "        for t in range(n):\n            pass\n"
assert s.count(a) == 1; s = s.replace(a, "")
open('testh24.py', 'w').write(s)
s = open('h24lib.py').read()
a = "        npure = 2 * int(U(lambda d: d % 5 == 0 and all(d % q for q in (7, 11, 13, 17, 19, 23))).sum() if False else 0)\n"
assert s.count(a) == 1; s = s.replace(a, "")
open('h24lib.py', 'w').write(s)
