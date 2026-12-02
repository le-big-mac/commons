# The lead continued: a second level of 5. The class of fourteen modulo 5 (a class of ten with the class of four) is made
# one full group modulo 25, as (4,4,2,2,2) or (6,2,2,2,2) in pairs; the other class of ten keeps the digit 0.
import time, itertools, sys
from rfb import *
from rrow import analyse, line
n = 42525
B1 = [1464, 1464, 1540, 1540, 2935, 2935, 3160, 3160, 3456, 3456, 4870, 4870, 5105, 5105, 6318, 6318, 6831, 6831, 7535, 7535, 8022, 8022, 8425, 8425]
assert total_bad(B1, 8505) == 3183700
def crt3(a, b, c):
    for x in range(a, n, 243):
        if x % 25 == b and x % 7 == c:
            return x
pairs = sorted(set(B1))
r5c = {}
for b in pairs: r5c.setdefault(b % 5, []).append(b)
packed = [c for c in r5c.values() if len(c) == 7][0]
print('the class of fourteen modulo 5 (pairs):', packed, 'their residues modulo 3:', [b % 3 for b in packed])
def build(dig):
    return sorted(crt3(b % 243, b % 5 + 5 * dig.get(b, 0), b % 7) for b in pairs for _ in range(2))
t0 = time.time()
res = []
# (2,2,1,1,1) in pairs
for s0 in itertools.combinations(range(7), 2):
    rest = [i for i in range(7) if i not in s0]
    for s1 in itertools.combinations(rest, 2):
        if s1[0] < s0[0]:
            continue
        r2 = [i for i in rest if i not in s1]
        dig = {}
        for i in s0: dig[packed[i]] = 0
        for i in s1: dig[packed[i]] = 1
        for k, i in enumerate(r2): dig[packed[i]] = 2 + k
        B = build(dig)
        res.append((total_bad(B, n), '(4,4,2,2,2)', (s0, s1), B))
print('(4,4,2,2,2): %d multisets, seconds %.0f' % (len(res), time.time() - t0), flush=True)
k0 = len(res)
for s0 in itertools.combinations(range(7), 3):
    r2 = [i for i in range(7) if i not in s0]
    dig = {}
    for i in s0: dig[packed[i]] = 0
    for k, i in enumerate(r2): dig[packed[i]] = 1 + k
    B = build(dig)
    res.append((total_bad(B, n), '(6,2,2,2,2)', (s0,), B))
print('(6,2,2,2,2): %d multisets, seconds %.0f' % (len(res) - k0, time.time() - t0), flush=True)
res.sort(key=lambda t: -t[0])
vals = {}
for t in res:
    vals.setdefault((t[1], t[0]), 0)
    vals[(t[1], t[0])] += 1
print('counts on Z_%d by structure of the fourteen at 25 and value: %s' % (n, sorted(vals.items(), key=lambda kv: -kv[0][1])))
for t in res[:2]:
    print(t[0], t[1], 'pairs (by position in the class) with equal digits:', t[2], t[3])
    o = analyse(t[3], n)
    print('   ', line(o), flush=True)
