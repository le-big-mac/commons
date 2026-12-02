# one-off edit of my own buildb.py: parts() also returns the number of T''-signings that are not in A(B)
t = open('buildb.py').read()
a = "'t2_new': 2 * len(np.setdiff1d(T2, uni([P, HI, A]))),\n"
assert t.count(a) == 1
t = t.replace(a, a + "            't2_not_a': 2 * len(np.setdiff1d(T2, A)),\n")
open('buildb.py', 'w').write(t)
print('edited')
