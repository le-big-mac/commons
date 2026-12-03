p = 'assemble26.py'
s = open(p, encoding='utf-8').read()
a = s.index("    assert one(r'from (%d) to %d in the row")
b = s.index("    for fn in (lambda o: B.sprime(env, x, y, z, o)[0]")
s = s[:a] + s[b:]
old = "env.size = None\nfor (x, y, z), wd, wo in"
new = ("env.size = None\nassert R.count('falls from 41251562 to 28179404 in the row (11,11,11), from 155267816 to 105792272 in (13,11,11) "
       "and from 535425536 to 212413504 in (12,12,12)') == 1\nfor (x, y, z), wd, wo in")
assert s.count(old) == 1
s = s.replace(old, new)
open(p, 'w', encoding='utf-8').write(s)
