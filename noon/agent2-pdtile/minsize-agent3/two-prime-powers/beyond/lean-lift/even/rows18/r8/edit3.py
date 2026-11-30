p = 'hand864.py'; t = open(p).read()
old = "while time.time() - t0 < secs:\n    if kind == 'h1':"
new = "while time.time() - t0 < secs:\n    base = kind if kind != 'h5' else rng.choice(['h1', 'h2', 'h3', 'h4'])\n    if base == 'h1':"
assert t.count(old) == 1; t = t.replace(old, new)
for k in ('h2', 'h3', 'h4'):
    old = "    elif kind == '%s':" % k; assert t.count(old) == 1; t = t.replace(old, "    elif base == '%s':" % k)
old = "    out = T.check18(B, n, 'built by hand864.py, kind %s' % kind)"
new = "    if kind == 'h5': B = [(3 * b + 1) % (3 * n) for b in B]; n = 3 * n      # the same multiset one level of 3 deeper: split level 2\n    out = T.check18(B, n, 'built by hand864.py, kind %s' % kind, do14=(kind != 'h5'))\n    if kind == 'h5': assert out['j0'] == 2; T.stat['eighteen with split level 2'] += 1"
assert t.count(old) == 1; t = t.replace(old, new)
old = " h4  the middle case:"
new = " h5  one of h1 to h4 at random, then every element b replaced by 3b + 1 on the modulus 3n: the same multiset with\n     split level 2 (the classes X, Y, Z are then classes modulo 9)\n h4  the middle case:"
assert t.count(old) == 1; t = t.replace(old, new)
open(p, 'w').write(t)
