# Remark L (3): the single moves from the best multiset on Z_8505, every multiset counted exactly (all divisors, all signings)
import time
from rfb import *
n = 8505
B0 = [54, 54, 731, 731, 1468, 1468, 1540, 1540, 3322, 3322, 3404, 3404, 3429, 3429, 4620, 4620, 4636, 4636, 4861, 4861, 6318, 6318, 6567, 6567]
def crt3(a, b, c):
    # a mod 243, b mod 5, c mod 7
    for x in range(a, n, 243):
        if x % 5 == b and x % 7 == c:
            return x
T = [(b % 243, b % 5, b % 7) for b in B0]
assert [crt3(*t) for t in T] == B0
t0 = time.time()
base = total_bad(B0, n)
print('the start: %d bad signings on Z_%d; class sizes modulo 5: %s, modulo 7: %s' % (base, n,
      sorted([sum(1 for t in T if t[1] == r) for r in range(5)], reverse=True), sorted([sum(1 for t in T if t[2] == r) for r in range(7)], reverse=True)), flush=True)
assert base == 3182924
moves = {'x5': [], 'x7': [], 'n5': [], 'n7': []}
for i in range(24):
    for j in range(i + 1, 24):
        if T[i][1] != T[j][1]:
            U = list(T); U[i] = (T[i][0], T[j][1], T[i][2]); U[j] = (T[j][0], T[i][1], T[j][2]); moves['x5'].append(U)
        if T[i][2] != T[j][2]:
            U = list(T); U[i] = (T[i][0], T[i][1], T[j][2]); U[j] = (T[j][0], T[j][1], T[i][2]); moves['x7'].append(U)
    for r in range(5):
        if r != T[i][1]:
            U = list(T); U[i] = (T[i][0], r, T[i][2]); moves['n5'].append(U)
    for r in range(7):
        if r != T[i][2]:
            U = list(T); U[i] = (T[i][0], T[i][1], r); moves['n7'].append(U)
cache = {}
for kind in ('x5', 'x7', 'n5', 'n7'):
    ms = set()
    for U in moves[kind]:
        ms.add(tuple(sorted(crt3(*t) for t in U)))
    vals = []
    for Bm in sorted(ms):
        if Bm not in cache:
            cache[Bm] = total_bad(list(Bm), n)
        vals.append(cache[Bm])
    print('%s: %d moves, %d different multisets, each counted exactly; %d of them above %d, %d equal to it; the largest %d, the least %d'
          % (kind, len(moves[kind]), len(ms), sum(1 for v in vals if v > base), base, sum(1 for v in vals if v == base), max(vals), min(vals)), flush=True)
    assert max(vals) <= base
print('seconds %.0f' % (time.time() - t0))
