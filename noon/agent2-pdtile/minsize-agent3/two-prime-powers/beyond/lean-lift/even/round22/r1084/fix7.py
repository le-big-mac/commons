"""R1084: one-off edit of assemble.py: an assertion on the rows of case (C3) with N'(X) not empty."""
s = open('assemble.py').read()
old = "    tot = sum(r[3] for r in runs); totN = sum(r[4] for r in runs)\n"
assert s.count(old) == 1
new = old + "    for (c, st), v in stat.items():\n        if c.startswith('C3 ') and st == \"N'(X) not empty\": assert v[1] <= v[2] - 48, (c, v[:3])     # N'(X) not empty has two signings, so the bound is the number of the case plus 48: no pair of (C3) above the number of its case\n"
open('assemble.py', 'w').write(s.replace(old, new))
print('assemble.py edited (assertion on case (C3))')
