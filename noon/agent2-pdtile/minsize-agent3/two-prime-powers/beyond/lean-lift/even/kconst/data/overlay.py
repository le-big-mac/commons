"""Overlay decorations for odd m: p - 1 elements nonzero modulo p, one in each nonzero class, for each prime p of a list,
on as few elements as possible (the largest p - 1), by the Chinese remainder theorem.  Prints the elements.
usage: overlay.py p1,p2,...  [variant]"""
import sys
from math import prod
ps = [int(x) for x in sys.argv[1].split(',')]; variant = int(sys.argv[2]) if len(sys.argv) > 2 else 0
L = prod(ps); r = max(ps) - 1
def crt(res):
    x = 0
    for p, a in zip(ps, res):
        M = L // p; x = (x + a * M * pow(M, -1, p)) % L
    return x
D = []
for i in range(r):
    res = []
    for p in ps:
        j = (i + variant * ps.index(p)) % r          # which elements carry the classes of p: a window of p - 1 of them
        res.append(j + 1 if j < p - 1 else 0)
    D.append(crt(res))
print(L, ','.join(str(b) for b in D))
