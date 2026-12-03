# fix3.py -- adds to core200.recursion an optional dict `override` {('NP', r): value, ('NU', r): value} applied to the
# numbers at divisors prime to 3 BELOW 26 (for remarks only; the theorem's runs do not use it).
p = 'core200.py'
s = open(p).read()
old = "              form='I', b24=None):\n"
new = "              form='I', b24=None, override=None):\n"
assert s.count(old) == 1
s = s.replace(old, new)
old = "    res = {}\n    took_given = set()\n"
new = "    if override:\n        for (kind, r), v in override.items():\n            assert r <= 25\n            (H.npv if kind == 'NP' else H.nuv)[r] = v\n    res = {}\n    took_given = set()\n"
assert s.count(old) == 1
s = s.replace(old, new)
open(p, 'w').write(s)
print('done')
