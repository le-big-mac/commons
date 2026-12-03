# fix6.py -- core200.recursion: optional `osrule` (default (15, 17), the theorem's): the odd sizes below 18 whose os is
# formed by (O6) with Remark O7 instead of being taken from T24's "Given".  For a remark only.
p = 'core200.py'
s = open(p).read()
old = "              form='I', b24=None, override=None):\n"
new = "              form='I', b24=None, override=None, osrule=(15, 17)):\n"
assert s.count(old) == 1
s = s.replace(old, new)
old = "    for r in range(3, 14, 2):\n        H.osv[r] = gOS[r]\n"
new = "    for r in range(3, 14, 2):\n        if r not in osrule:\n            H.osv[r] = gOS[r]\n"
assert s.count(old) == 1
s = s.replace(old, new)
old = "    if form == 'I':\n        for r in (15, 17):\n"
new = "    if form == 'I':\n        for r in osrule:\n"
assert s.count(old) == 1
s = s.replace(old, new)
open(p, 'w').write(s)
print('done')
