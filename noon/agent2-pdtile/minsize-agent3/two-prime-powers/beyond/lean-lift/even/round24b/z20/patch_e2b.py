"""one-off edit of test_e2.py: the kind 'deep' is laid so that two levels of 7 are live (seven elements in one class modulo 7
on its seven classes modulo 49, the thirteen others over the six other classes modulo 7)."""
p = 'test_e2.py'; s = open(p).read()
old = "        r7 = [rng.randrange(7) + 7 * rng.choice((0, 0, 1, 2, 3, 4, 5, 6)) * (q > 7) + 49 * rng.randrange(7) * (q > 49) for _ in range(20)]\n"
new = ("        r7 = [7 * j * (q > 7) + 49 * rng.randrange(7) * (q > 49) for j in range(7)] + [1 + (t % 6) + 7 * rng.randrange(7) * (q > 7) + 49 * rng.randrange(7) * (q > 49) for t in range(13)]\n"
       "        rng.shuffle(r7)\n")
assert s.count(old) == 1; open(p, 'w').write(s.replace(old, new)); print('patched')
