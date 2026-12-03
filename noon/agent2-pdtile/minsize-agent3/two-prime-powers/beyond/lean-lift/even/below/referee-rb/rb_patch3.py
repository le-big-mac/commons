# dsame at 23 elements: one cancelling pair is added to a random class (rows (11,9,3), (11,11,1), (13,9,1)); nothing else
s = open('rbcount.py').read()
a = """            if npairs:
                b = rnd.choice(cands(n, lvl, 0, 5, rnd.randrange(5)))
                B += [b, b]
"""
assert s.count(a) == 1
s = s.replace(a, a + """            if mlo == 23:
                b = rnd.choice(cands(n, lvl, rnd.choice([0, 0, 0, 1, 2]), 5, rnd.randrange(5)))
                B += [b, b]
""")
open('rbcount.py', 'w').write(s)
print('patched 3')
