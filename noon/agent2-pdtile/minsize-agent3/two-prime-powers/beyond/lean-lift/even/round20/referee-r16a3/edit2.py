# one-off edit of my own famtest.py: three size lists did not add up to twenty
p = 'famtest.py'
s = open(p).read()
for old, new in [("(4, 4, 4, 4, 3, 1)[:5]", "(4, 4, 4, 4, 3, 1)[:4] + (4,)"),
                 ("(10, 2, 2, 2, 2, 2)[:5]", "(10, 4, 4, 1, 1)"),
                 ("(4, 4, 2, 2, 2, 2, 2, 2)[:7]", "(4, 4, 4, 3, 3, 1, 1)")]:
    assert s.count(old) == 1, old
    s = s.replace(old, new)
old = '''    sizes = list(sizes)
    if all(s % 2 == 0 for s in sizes) and rnd.random() < pairprob:
        units'''
new = '''    sizes = list(sizes)
    assert sum(sizes) == 20, sizes
    if all(s % 2 == 0 for s in sizes) and rnd.random() < pairprob:
        units'''
assert s.count(old) == 1
s = s.replace(old, new)
open(p, 'w').write(s)
import famtest
for L in (famtest.H20, famtest.L1_OTHER, famtest.SEVEN):
    for x in L: assert sum(x) == 20, x
for l1, l2 in famtest.TWO:
    assert sum(l1) == 20, l1
    for ci, sz in l2.items(): assert sum(sz) == l1[ci], (l1, sz)
print("lists add up")
