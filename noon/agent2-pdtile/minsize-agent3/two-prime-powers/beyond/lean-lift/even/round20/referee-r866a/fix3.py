p = 'built.py'
s = open(p).read()
reps = [
("def built(rng):\n", "def built(rng, k=None, q=None, shape=None):\n"),
("    k = int(rng.integers(2, 6))\n    P = 3 ** k\n    shape = int(rng.integers(7))\n",
 "    if k is None:\n        k = int(rng.integers(2, 6))\n    P = 3 ** k\n    if shape is None:\n        shape = int(rng.integers(7))\n    qfix = q\n"),
("        q = 7 if rng.random() < 0.6 else 35\n", "        q = (7 if rng.random() < 0.6 else 35) if qfix is None else qfix\n        assert q % 7 == 0\n"),
("        q = 5 if rng.random() < 0.6 else 35\n", "        q = (5 if rng.random() < 0.6 else 35) if qfix is None else qfix\n        assert q % 5 == 0\n"),
]
for old, new in reps:
    assert s.count(old) == 1, old
    s = s.replace(old, new)
open(p, 'w').write(s)
print("replaced", len(reps))
