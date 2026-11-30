s = open('test19.py').read()
a = '''    fixed_ex = None
    if kind == "f":'''
b = '''    fixed_ex = None
    if kind == "g":      # two levels of 5 with signings outside sum 0 for the eighteen: (10,2,2,2,2), the ten as (2,2,2,2,2)
        forced[3] = [(17, 1, 1)]
        forced[5] = ["skip"] * rng.randint(0, 1) + [(11, 2, 2, 2, 2), (3, 2, 2, 2, 2)] + ([(1, 1, 1)] if rng.random() < 0.3 else [])
        keep5[0] = True
        forced[7] = [rng.choice(SHAPES7)] if rng.random() < 0.5 else None
    if kind == "f":'''
assert a in s
s = s.replace(a, b)
a = "others_skip=(p == 3 and keep3[0]))"
assert a in s
s = s.replace(a, "others_skip=(p == 3 and keep3[0]) or (p == 5 and keep5[0]))")
a = '''keep3 = [False]
'''
assert a in s
s = s.replace(a, '''keep3 = [False]
keep5 = [False]
''')
a = '''    keep3[0] = False
'''
assert a in s
s = s.replace(a, '''    keep3[0] = False
    keep5[0] = False
''')
a = '''if kind != "f" else rng.choice(["disjoint", "random"])'''
assert a in s
s = s.replace(a, '''if kind not in "fg" else (rng.choice(["disjoint", "random"]) if kind == "f" else "disjoint")''')
open('test19.py', 'w').write(s)
