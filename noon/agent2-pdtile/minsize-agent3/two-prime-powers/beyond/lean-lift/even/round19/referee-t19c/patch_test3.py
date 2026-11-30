s = open('test19.py').read()
a = "or (p == 5 and keep5[0]))"
assert a in s
s = s.replace(a, "or (p == 5 and keep5[0]) or (p == 7 and keep7[0]))")
a = '''keep5 = [False]
'''
assert a in s
s = s.replace(a, '''keep5 = [False]
keep7 = [False]
''', 1)
a = '''    keep5[0] = False
'''
assert a in s
s = s.replace(a, '''    keep5[0] = False
    keep7[0] = False
''', 1)
a = '''        need.append((7, len(forced[7])))
'''
assert a in s
s = s.replace(a, '''        need.append((7, len(forced[7])))
        keep7[0] = rng.random() < 0.85       # the pairs stay together at the deeper levels of 7
''', 1)
open('test19.py', 'w').write(s)
