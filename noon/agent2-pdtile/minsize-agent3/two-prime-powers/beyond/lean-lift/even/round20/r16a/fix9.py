s = open('mk_r3.py').read()
old = "*[cut(x, 1500) for x in L('e20plan-24.out')]"
new = "cut(L('e20plan-23.out')[0], 300), *[cut(x, 1500) for x in L('e20plan-24.out')]"
assert s.count(old) == 1; s = s.replace(old, new)
old = "out.append(open('r3-f.md').read())"
new = "out.append(open('r3-e2.md').read())\nout.append(block(*[cut(x, 700) for x in L('v18-1.out')]))\nout.append(open('r3-f.md').read())"
assert s.count(old) == 1; s = s.replace(old, new)
open('mk_r3.py', 'w').write(s)
