s = open('gform.py').read()
old = """assert len(vals) == 13
"""
new = """assert len(vals) == 13
WANT = {(0, 1, 2): 16192, (1, 0, 2): 16192, (0, 2, 1): 16096, (2, 0, 1): 16096, (1, 2, 0): 15816, (2, 1, 0): 15816,
        (0, 1, 1): 14272, (1, 0, 1): 14272, (1, 1, 0): 13384, (0, 1, 0): 10496, (1, 0, 0): 10496, (0, 0, 1): 10112,
        (0, 0, 0): 5632}
assert vals == WANT, "one of the 13 values of G differs from the text"
assert 16192 == 8 * 70 * 20 + 8 * 24 * 20 + 2 * 24 * 24
"""
assert s.count(old) == 1
s = s.replace(old, new)
old2 = """    nchoices = len(c8) * len(c8) * len(c6)
"""
new2 = """    nchoices = len(c8) * len(c8) * len(c6)
    assert best == {1: 11200, 2: 15040, 3: 16192, 4: 16192, 5: 16192}[L]
    assert nchoices == {1: 400, 2: 30250, 3: 968000, 4: 17892875, 5: 224448224}[L]
"""
assert s.count(old2) == 1
s = s.replace(old2, new2)
old3 = """    print("  without O:", none, " largest G:", best, " at", name(arg))
"""
new3 = """    print("  without O:", none, " largest G:", best, " at", name(arg))
    assert best == {('K',): 15040, ('D',): 14560, ('C',): 14560, ('D', 'K'): 11200, ('C', 'D'): 9800, ('C', 'K'): 11200}[none]
"""
assert s.count(old3) == 1
s = s.replace(old3, new3)
s += '''assert bestE[1] == 11200 and bestE[2] == 15040 and bestE[3] == 16192
print("ALL ASSERTED: the 13 values, the largest values without O, the largest F on 1..5 levels, the numbers of choices, 11200 / 15040 by exponents")
'''
open('gform.py', 'w').write(s)
print("gform patched")
