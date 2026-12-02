s = open('t_last.py').read()
old = """    for z in (2, 407, 812, 1217 % 1215, 5):      # 2 modulo 3, five residues modulo 5
        zz = next(c for c in range(2, 1215, 3) if c % 5 == z % 5)
"""
new = """    for t in range(5):                           # the class of four: 2 modulo 3, each residue t modulo 5
        zz = next(c for c in range(2, 1215, 3) if c % 5 == t)
"""
assert s.count(old) == 1
open('t_last.py', 'w').write(s.replace(old, new))
