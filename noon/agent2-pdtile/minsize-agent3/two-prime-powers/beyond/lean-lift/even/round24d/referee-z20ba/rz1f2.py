# rz1f2.py -- referee z20ba, second look: the clause on 32302 of Statement 3 (my F2 as the author wrote it), asserted on classes
# of twenty with the 3-split (16,2,2): if |Y(C)| > 518, then A and A' are each one full group (4,4,4,4,2) at a level of 5;
# |Z(C)| > 32302 only if |Y(C)| > 518.  Families of rz1.py ('fixed', 'rand'), with all its other assertions.
import sys, io, random
import rz1
from zcore import split
def g44442(n, A):
    for i in range(1, rz1.v5n(n) + 1):
        if len(set(b % 5**(i-1) for b in A)) != 1: continue
        cl = {}
        for b in A: cl[b % 5**i] = cl.get(b % 5**i, 0) + 1
        if tuple(sorted(cl.values(), reverse=True)) == (4, 4, 4, 4, 2): return True
    return False
rng = random.Random(int(sys.argv[1])); cnt = int(sys.argv[2])
items = [(n, C) for name, n, C in rz1.FIXED]
while len(items) < cnt + 4:
    n, C = rz1.fam_rand(rng)
    if tuple(len(c) for c in split(n, C)[1]) == (16, 2, 2): items.append((n, C))
big = 0; tot = 0; fails = 0; other = 0; lists = {}
for n, C in items:
    buf = io.StringIO()
    r = rz1.check("f2", n, C, buf)
    j1, cl = split(n, C)
    C16 = [C[t] for t in cl[0]]; A = C16 + [C[t] for t in cl[1]]; A2 = C16 + [C[t] for t in cl[2]]
    tot += 1; other += r['fails']
    if r['nY'] > 518:
        big += 1
        if not (g44442(n, A) and g44442(n, A2)): fails += 1; print('FAILURE', n, C)
    if r['nZ'] > 32302 and not r['nY'] > 518: fails += 1; print('FAILURE (number)', n, C)
print(f"seed {sys.argv[1]}: {tot} classes of twenty with the 3-split (16,2,2); with |Y(C)| > 518: {big}; failures of the clause on 32302: {fails}; failed assertions of rz1.py: {other}")
