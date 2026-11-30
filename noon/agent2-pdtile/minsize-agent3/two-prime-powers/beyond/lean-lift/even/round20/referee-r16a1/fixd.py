s = open('tt.py').read()
old = """    ch = rng.choice(menu[size])
"""
new = """    ch = rng.choice(menu.get(size, [(size,)]))
"""
assert s.count(old) == 1; s = s.replace(old, new)
open('tt.py', 'w').write(s)
print("ok")
