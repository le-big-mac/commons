# fix4.py -- table200.py: a third name, 'starlow', for a remark: NP*(m) of sa also at m = 10, ..., 24 (in the place of
# T24's NP(10), ..., NP(24)) and U(r) of R also at r = 5, ..., 23 (in the place of T24's NU(5), ..., NU(23)).
p = 'table200.py'
s = open(p).read()
old = "if name == 'star':\n    NP = dict(star); tag = 'star'\n"
new = "override = None\nif name == 'star':\n    NP = dict(star); tag = 'star'\nelif name == 'starlow':\n    NP = dict(star); tag = 'starlow'\n    override = dict([(('NP', r), star[r]) for r in range(10, 25, 2)] + [(('NU', r), U[r]) for r in range(5, 24, 2)])\n"
assert s.count(old) == 1
s = s.replace(old, new)
old = "res = core200.recursion(given, NP, U, top, rowfile='rows-%s.tsv.gz' % tag)\n"
new = "res = core200.recursion(given, NP, U, top, rowfile='rows-%s.tsv.gz' % tag, override=override)\n"
assert s.count(old) == 1
s = s.replace(old, new)
open(p, 'w').write(s)
print('done')
