p = 'part7.md'; s = open(p).read()
old = "a multiset whose 3-tree has one level.\n"
new = """a multiset whose 3-tree has one level. Two short searches for this lead (runs F and G of `mix20.py`: ten pairs, the residues modulo 3 held, 200 seconds each, on Z_105, Z_525, Z_735, Z_1155, where 3 divides the modulus once, III is empty, and a count is 184756 + E + |S′| + |N′|, with E = 26334 for (12,4,4) and 26656 for (8,8,4); a count above 213646, respectively 214294, would say that such a trade cannot close the row; few starts, a look and no more):

@@OUT:s-FG.short:240@@
"""
assert old in s; open(p, 'w').write(s.replace(old, new)); print('part 7: runs F and G inserted')
