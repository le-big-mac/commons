s = open('tabh24.py').read()
a = "        if cur: out.append(tuple(cur))"
b = "        if cur: out.append(tuple(sorted(cur, reverse=True)))"
assert s.count(a) == 1
s = s.replace(a, b)
open('tabh24.py', 'w').write(s)
