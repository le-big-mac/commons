s = open('assemble.py').read()
old = "values = dict(METLIST="
assert s.count(old) == 1
new = '''assert max(r[1] for key, r in rows.items() if key[0].startswith('C3 X=(8, 2, 2)')) == 10896
assert max(r[1] for key, r in rows.items() if key[0].startswith('C2')) == 10960
assert max(r[1] for key, r in rows.items() if key[1] == "N'(X) empty") == 10896 == max(h[7] for h in heads)
'''
open('assemble.py', 'w').write(s.replace(old, new + old))
