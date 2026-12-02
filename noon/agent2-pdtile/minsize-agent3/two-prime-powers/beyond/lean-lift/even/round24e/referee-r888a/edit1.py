import re
s = open('ck_n16.py').read()
old = """    c, lg = count(R, P, 'built')
    print(f'   |N\\'| = {c:4d}  large: {lg}   {name}')
"""
new = """    c, lg = count(R, P, 'built')
    modb, elb = rc.crt(R, P)
    fc = float_count(elb, modb)
    assert fc == c, (name, c, fc)
    print(f'   |N\\'| = {c:4d}  large: {lg}   {name}')
"""
assert s.count(old) == 1
s = s.replace(old, new)
old2 = "    print(f'   |N\\'| = {c:4d}  large: {lg}   {name}')\n    if lg is None:"
assert s.count(old2) == 1
open('ck_n16.py', 'w').write(s)
print('edited')
