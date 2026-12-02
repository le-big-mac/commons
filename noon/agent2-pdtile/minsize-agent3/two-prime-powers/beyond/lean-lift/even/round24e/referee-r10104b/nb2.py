# single moves from the new multiset on Z_42525 (3185236): two elements exchange their residues modulo 25, or modulo 7;
# one element takes another residue modulo 25, or modulo 7; two PAIRS exchange their residues modulo 25. Each counted exactly.
import time
from rfb import *
n = 42525
B0 = [13610, 13610, 16040, 16040, 16527, 16527, 18550, 18550, 21880, 21880, 23328, 23328, 26979, 26979, 28450, 28450, 37180, 37180, 37476, 37476, 40851, 40851, 42445, 42445]
def crt3(a, b, c):
    for x in range(a, n, 243):
        if x % 25 == b and x % 7 == c:
            return x
T = [(b % 243, b % 25, b % 7) for b in B0]
assert [crt3(*t) for t in T] == B0
t0 = time.time()
base = total_bad(B0, n)
assert base == 3185236
print('the start: %d bad signings on Z_%d; class sizes modulo 5: %s, modulo 25: %s, modulo 7: %s' % (base, n,
      sorted([sum(1 for t in T if t[1] % 5 == r) for r in range(5)], reverse=True),
      sorted([c for c in [sum(1 for t in T if t[1] == r) for r in range(25)] if c], reverse=True),
      sorted([sum(1 for t in T if t[2] == r) for r in range(7)], reverse=True)), flush=True)
moves = {'x25': [], 'x7': [], 'n25': [], 'n7': [], 'pairs x25': []}
for i in range(24):
    for j in range(i + 1, 24):
        if T[i][1] != T[j][1]:
            U = list(T); U[i] = (T[i][0], T[j][1], T[i][2]); U[j] = (T[j][0], T[i][1], T[j][2]); moves['x25'].append(U)
        if T[i][2] != T[j][2]:
            U = list(T); U[i] = (T[i][0], T[i][1], T[j][2]); U[j] = (T[j][0], T[j][1], T[i][2]); moves['x7'].append(U)
    for r in range(25):
        if r != T[i][1]:
            U = list(T); U[i] = (T[i][0], r, T[i][2]); moves['n25'].append(U)
    for r in range(7):
        if r != T[i][2]:
            U = list(T); U[i] = (T[i][0], T[i][1], r); moves['n7'].append(U)
for i in range(0, 24, 2):
    for j in range(i + 2, 24, 2):
        assert T[i] == T[i + 1] and T[j] == T[j + 1]
        if T[i][1] != T[j][1]:
            U = list(T)
            U[i] = U[i + 1] = (T[i][0], T[j][1], T[i][2]); U[j] = U[j + 1] = (T[j][0], T[i][1], T[j][2]); moves['pairs x25'].append(U)
cache = {}
for kind in ('x25', 'x7', 'n25', 'n7', 'pairs x25'):
    ms = set()
    for U in moves[kind]:
        ms.add(tuple(sorted(crt3(*t) for t in U)))
    vals = []
    for Bm in sorted(ms):
        if Bm not in cache:
            cache[Bm] = total_bad(list(Bm), n)
        vals.append(cache[Bm])
    top = max(vals)
    print('%s: %d moves, %d different multisets, each counted exactly; %d of them above %d, %d equal to it; the largest %d, the least %d'
          % (kind, len(moves[kind]), len(ms), sum(1 for v in vals if v > base), base, sum(1 for v in vals if v == base), top, min(vals)), flush=True)
    if top > base:
        print('   above:', [(v, b) for b, v in cache.items() if v > base][:3])
print('seconds %.0f' % (time.time() - t0))
