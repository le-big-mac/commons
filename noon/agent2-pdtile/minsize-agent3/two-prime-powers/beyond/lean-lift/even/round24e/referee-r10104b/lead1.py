# A lead for Remark L: the 3-adic and 7-adic residues of the best multiset kept, the residues modulo 5 laid anew:
# one class of ten together with the class of four in ONE class modulo 5, the other class of ten as (4,2,2,2) over the four others
# (then the union of that class of ten with Z is one full group (4,4,2,2,2) with Z one class of four: S_X can have 6720).
import time, itertools, sys
from rfb import *
from rrow import analyse, line
n = 8505
B0 = [54, 54, 731, 731, 1468, 1468, 1540, 1540, 3322, 3322, 3404, 3404, 3429, 3429, 4620, 4620, 4636, 4636, 4861, 4861, 6318, 6318, 6567, 6567]
def crt3(a, b, c):
    for x in range(a, n, 243):
        if x % 5 == b and x % 7 == c:
            return x
pairs = sorted(set(B0))
T = {b: (b % 243, b % 5, b % 7) for b in pairs}
cls = {}
for b in pairs:
    cls.setdefault(b % 3, []).append(b)
tens = [c for c in cls.values() if len(c) == 5]
four = [c for c in cls.values() if len(c) == 2][0]
t0 = time.time()
best = []
for which in (0, 1):
    spread = tens[which]; packed = tens[1 - which] + four
    for dbl in itertools.combinations(range(5), 2):
        others = [i for i in range(5) if i not in dbl]
        for perm in itertools.permutations([2, 3, 4]):
            r5 = {}
            for b in packed: r5[b] = 0
            for i in dbl: r5[spread[i]] = 1
            for i, r in zip(others, perm): r5[spread[i]] = r
            B = sorted(crt3(T[b][0], r5[b], T[b][2]) for b in pairs for _ in range(2))
            v = total_bad(B, n)
            best.append((v, which, dbl, perm, B))
best.sort(key=lambda t: -t[0])
print('%d multisets counted exactly on Z_%d; the largest %d, the least %d; number above 3182924: %d; seconds %.0f'
      % (len(best), n, best[0][0], best[-1][0], sum(1 for t in best if t[0] > 3182924), time.time() - t0), flush=True)
for t in best[:3]:
    print(t[0], 'spread class', t[1], 'pairs sharing a class', t[2], 'others', t[3], t[4])
    o = analyse(t[4], n)
    print('   ', line(o), flush=True)
