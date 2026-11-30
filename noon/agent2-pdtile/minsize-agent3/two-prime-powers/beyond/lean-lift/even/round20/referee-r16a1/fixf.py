s = open('chk2.py').read()
old = """def new18k():
    st = chk.new18()
"""
new = """_new = chk.new18

def new18k():
    st = _new()
"""
assert s.count(old) == 1; s = s.replace(old, new)
open('chk2.py', 'w').write(s)
print("ok")
