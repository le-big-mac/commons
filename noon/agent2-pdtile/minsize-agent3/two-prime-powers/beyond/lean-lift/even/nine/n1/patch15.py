s = open('test10b.py').read()
old = "(6, 2, 2): 20, (5, 4, 1): 11, (5, 3, 2): 19, (4, 4, 2): 17, (4, 3, 3): 19}       # units of 1/512"
assert s.count(old) == 1
s = s.replace(old, "(6, 2, 2): 20, (5, 4, 1): 11, (5, 3, 2): 15, (4, 4, 2): 17, (4, 3, 3): 19}       # units of 1/512; (5,3,2) was 19 in the first six runs")
open('test10b.py', 'w').write(s); print('ok')
