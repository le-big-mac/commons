s = open('t22.py').read()
old = "    N14 = L.nprime(A14, n)\n    N12 = L.nprime(A12, n)\n"
new = "    N14 = L.nprime([B[i] for i in A14], n)\n    N12 = L.nprime([B[i] for i in A12], n)\n"
assert s.count(old) == 1
open('t22.py', 'w').write(s.replace(old, new))
