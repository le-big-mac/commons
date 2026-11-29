p = open('part0.md').read()
old = ('  of two earlier texts taken as given (part 4 says which, and that I checked none of them line by line); three of them\n'
       '  are used with no slack: β(8) = 39/128, β(6) = 11/32, and "N′ of ten elements has at most 2 signings".\n')
assert old in p
p = p.replace(old, '  of two earlier texts taken as given (part 4 says which, and that I checked none of them line by line); two of them\n'
       '  are used with no slack, in the row (8,2,2): β(8) = 39/128 and "N′ of ten elements has at most 2 signings"; and\n'
       '  β(6) = 11/32 is needed exactly in the row (6,4,2).\n')
open('part0.md', 'w').write(p)
a = open('assemble.py').read()
a = a.replace("`fix8.py`, `fix9.py`;", "`fix8.py`, `fix9.py`, `fix10.py`;"); open('assemble.py', 'w').write(a); print('ok')
