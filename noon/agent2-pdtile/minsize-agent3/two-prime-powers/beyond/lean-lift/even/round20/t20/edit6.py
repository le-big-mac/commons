p = 'test_n20.py'; s = open(p).read()
old = "        n, B = gen('seven') if rng.random() < 0.5 else gen('near')\n"
new = "        n, B = gen(rng.choice(['seven', 'near', 'mid5', 'mid5']))      # the starts from 'mid5' added for the fourth run\n"
assert old in s; s = s.replace(old, new)
old = "        for _ in range(25):\n            C = list(B); i = rng.randrange(20); x = rng.choice([rng.randrange(n), B[rng.randrange(20)], (B[i] + (n // rng.choice([5, 7])) * rng.randrange(1, 5)) % n])\n"
new = "        for _ in range(25):\n            C = list(B); i = rng.randrange(20); x = rng.choice([rng.randrange(n), B[rng.randrange(20)], (B[i] + (n // rng.choice([p for p in (5, 7) if n % p == 0])) * rng.randrange(1, 5)) % n])\n"
assert old in s; s = s.replace(old, new); open(p, 'w').write(s); print('climb starts widened')
