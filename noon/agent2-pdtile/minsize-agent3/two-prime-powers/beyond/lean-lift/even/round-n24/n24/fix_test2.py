"""one-off: test24.py: a second list of the family 'eleven' did not add up to 24 ((8,3,3,1^8)); it is (10,3,3,1^8) now.  All lists are checked here."""
s = open('test24.py').read()
old = "(8, 3, 3) + (1,) * 8, (7, 6, 3)"; new = "(10, 3, 3) + (1,) * 8, (7, 6, 3)"
assert s.count(old) == 1; s = s.replace(old, new); open('test24.py', 'w').write(s)
import re
for name, p in (('EL11', 11), ('EL13', 13), ('TOP7L', 7)):
    line = [l for l in s.split('\n') if l.startswith(name + ' = ')][0]
    for t in eval(line.split(' = ', 1)[1], {'L11': (4,) + (2,) * 10}): assert sum(t) == 24 and len(t) <= p, (name, t)
print('lists checked')
