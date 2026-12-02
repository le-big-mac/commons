# A walk from the new multiset on Z_42525 (3185236): moves of single elements and of pairs at 25 and 7 (exchanges of
# residues; one element takes another digit at 25 inside its class modulo 5; one element takes another residue modulo 7);
# a move is kept if the number of bad signings does not fall. Every multiset counted exactly. A walk bounds nothing.
import sys, time, random
from rfb import *
from rrow import analyse, line
n = 42525
B0 = [13610, 13610, 16040, 16040, 16527, 16527, 18550, 18550, 21880, 21880, 23328, 23328, 26979, 26979, 28450, 28450, 37180, 37180, 37476, 37476, 40851, 40851, 42445, 42445]
seed = int(sys.argv[1]); budget = float(sys.argv[2]); random.seed(seed)
def crt3(a, b, c):
    for x in range(a, n, 243):
        if x % 25 == b and x % 7 == c:
            return x
T = [(b % 243, b % 25, b % 7) for b in B0]
cur = total_bad(B0, n); assert cur == 3185236
best = cur; bestB = list(B0)
t0 = time.time(); k = kept = up = 0
cache = {}
while time.time() - t0 < budget:
    U = list(T)
    kind = random.choice(['x25', 'x7', 'd25', 'n7', 'px25', 'px7', 'x25', 'x7'])
    i, j = random.sample(range(24), 2)
    if kind == 'x25': U[i] = (T[i][0], T[j][1], T[i][2]); U[j] = (T[j][0], T[i][1], T[j][2])
    elif kind == 'x7': U[i] = (T[i][0], T[i][1], T[j][2]); U[j] = (T[j][0], T[j][1], T[i][2])
    elif kind == 'd25': U[i] = (T[i][0], T[i][1] % 5 + 5 * random.randrange(5), T[i][2])
    elif kind == 'n7': U[i] = (T[i][0], T[i][1], random.randrange(7))
    else:
        # two elements with the same triple each (a pair, if there is one) exchange with another such pair
        a = [x for x in range(24) if T[x] == T[i]]; b = [x for x in range(24) if T[x] == T[j]]
        if T[i] == T[j]: continue
        for x in a: U[x] = (T[x][0], T[j][1], T[x][2]) if kind == 'px25' else (T[x][0], T[x][1], T[j][2])
        for x in b: U[x] = (T[x][0], T[i][1], T[x][2]) if kind == 'px25' else (T[x][0], T[x][1], T[i][2])
    if U == T: continue
    B = tuple(sorted(crt3(*t) for t in U))
    if B not in cache: cache[B] = total_bad(list(B), n)
    v = cache[B]; k += 1
    if v >= cur:
        kept += 1
        if v > cur: up += 1
        T = U; cur = v
        if v > best: best = v; bestB = list(B)
print('walk, seed %d, Z_%d: %d moves tried, %d different multisets counted exactly, %d moves kept, %d of them upward; start 3185236, end %d, largest met %d' % (seed, n, k, len(cache), kept, up, cur, best))
print('the end:', sorted(crt3(*t) for t in T))
if best > 3185236:
    print('ABOVE:', bestB); print(line(analyse(bestB, n)))
print('seconds %.0f' % (time.time() - t0))
