import re
s = open('rcount.py').read()
old = "hv = _rng.integers(-(1 << 20), 1 << 20, size=W.shape[1])"
new = "hv = _rng.integers(-(1 << 40), 1 << 40, size=W.shape[1])   # filter only; every signing that passes is verified (verify=True)"
assert s.count(old) == 1
open('rcount.py', 'w').write(s.replace(old, new))
print("hash range widened")
