s = open('assemble.py').read()
old = """        if int(big) > r[1]: r[1] = int(big); r[3] = where
        if nx == "N'(X) empty" or r[2] is None or int(bound) > r[2]: r[2] = int(bound) if r[2] is None else max(r[2], int(bound))
"""
new = """        if int(big) > r[1]: r[1] = int(big); r[2] = int(bound); r[3] = where
"""
assert s.count(old) == 1
s = s.replace(old, new)
old = "the number of the case (the largest that the runs held it against)"
assert s.count(old) == 1
s = s.replace(old, "the number of the case for that pair")
open('assemble.py', 'w').write(s)
