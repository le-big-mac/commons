import re
s = open('uanal.py').read()
a = "zsub.setdefault(1 if tot > 0 else -1, set()).add(cls)"
b = "zsub.setdefault('v', set()).add(cls)"
assert s.count(a) == 1
s = s.replace(a, b)
a2 = """    for v in (1, -1):
        if len(zsub.get(v, ())) > 1:
            F.append(('S2C the places z are not in one subclass', zsub[v]))
"""
b2 = """    if len(zsub.get('v', ())) > 1:
        F.append(('S2C the places z are not in one subclass', zsub['v']))
"""
assert s.count(a2) == 1
s = s.replace(a2, b2)
open('uanal.py', 'w').write(s)
print('fixed')
