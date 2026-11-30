# repairs my edit5.py: one pattern stood twice in rc20.py (in the self-test as well); anchor it on the line before
s = open('edit5.py').read()
old = """old = '''    tab = powtable(d) if d > 1 else None
'''
new = '''    tab = powtable(d) if (d > 1 and d * (len(cyclo(d)) - 1) <= 10 ** 8) else None
'''"""
new = """old = '''    h = m // 2
    tab = powtable(d) if d > 1 else None
'''
new = '''    h = m // 2
    tab = powtable(d) if (d > 1 and d * (len(cyclo(d)) - 1) <= 10 ** 8) else None
'''"""
assert s.count(old) == 1
open('edit5.py', 'w').write(s.replace(old, new))
print("edit5.py repaired")
