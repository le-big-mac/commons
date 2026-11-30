"""one-off edit of test20.py: the mode 'alt5' (the other even structures of 5, with the trees of 3-split (6,6,4) and the structure (4,4,4,2,2,2,2) of 7, ten pairs)."""
p = 'test20.py'; s = open(p).read()
old = """    elif mode == 'mixed': brk = 0.5
"""
assert s.count(old) == 1
s = s.replace(old, old + """    elif mode == 'alt5': trees = C664; s5 = rnd.choice([(4, 2, 2, 1, 1), (3, 2, 2, 2, 1), (3, 2, 2, 2, 1), (3, 3, 2, 1, 1), (5, 2, 1, 1, 1), (6, 1, 1, 1, 1)]); s7 = (2, 2, 2, 1, 1, 1, 1)
""")
open(p, 'w').write(s); print('test20.py edited (alt5)')
