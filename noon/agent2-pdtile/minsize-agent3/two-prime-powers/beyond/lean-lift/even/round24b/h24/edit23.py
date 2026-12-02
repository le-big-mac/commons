s = open('assemble.py').read()
a = "cut(rd(name), 450 if name == 'tabh24.out' else 210))"
b = "cut(rd(name), 300 if name == 'tabh24.out' else 210))"
assert s.count(a) == 1; s = s.replace(a, b)
open('assemble.py', 'w').write(s)
s = open('part3.md').read()
a = "a line longer than 450 characters in the table, 210 elsewhere, is cut at \" …\""
b = "a line longer than 300 characters in the table, 210 elsewhere, is cut at \" …\""
assert s.count(a) == 1; s = s.replace(a, b)
open('part3.md', 'w').write(s)
print('edit 23 made')
