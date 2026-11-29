import sys
s = open('result.md').read()
def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:60])
    s = s.replace(old, new)
rep("So after Theorem 6 the crossed case is worth at most 0.0003 for the s in question: **what holds the bound now is the row (6, 10), then (6, 6), then the floor 0.176773 under κ_3, then s itself**.",
    "So after Theorem 6 the crossed case is worth at most 0.0003 for the s in question. **What holds the bound now:** for s = 0.014671 the row (6, 10) (0.188039), then (6, 6) (0.187907), then (2, 2) (0.187575, of which 0.176773/4 is the floor under κ_3); for the three smaller s the row (2, 2) through that floor, then (6, 10); and s itself in every row.")
rep("closed 01:43 UTC by `date`)", "closed " + sys.argv[1] + " UTC by `date`)")
open('result.md', 'w').write(s)
print('ok', len(s))
