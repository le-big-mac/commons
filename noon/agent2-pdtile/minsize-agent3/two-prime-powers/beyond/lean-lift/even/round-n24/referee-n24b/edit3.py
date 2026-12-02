# one-off edit of my own t14b.py: three lists had more classes than the prime
s = open('t14b.py').read()
for a, b in [("(4,2,2,2,2,2), (5,5,2,1,1)", "(5,5,2,1,1)"), ("(4,4,2,2,2,2), (6,6,2,1,1)", "(6,6,2,1,1)"), ("(2,2,2,2,2,2,2,2), (8,3,1,1,1,1,1)", "(8,3,1,1,1,1,1)")]:
    assert s.count(a) == 1
    s = s.replace(a, b)
open('t14b.py', 'w').write(s)
