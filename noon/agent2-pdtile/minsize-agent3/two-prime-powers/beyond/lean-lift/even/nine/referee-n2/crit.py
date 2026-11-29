# All critical configurations on Z_105, counted from the definition with the referee's counter.
import sys, time; sys.path.insert(0, '/home/agent3/lean/lift-check/even/nine/referee-n2')
from mylib import *
t0 = time.time()
# cross-check of the fast counter against the slow pure-integer one
import random
rng = random.Random(5)
ex = [0, 0, 0, 1, 2, 3, 39, 75, 90]
assert slow_count(ex, 105) == 96 and int(count_bad(np.array([ex]), 105)[0]) == 96
for n in (105, 45, 63, 75, 15, 21, 315):
    for _ in range(4 if n < 300 else 1):
        B = [rng.randrange(n) for _ in range(9)]
        assert slow_count(B, n) == int(count_bad(np.array([B]), n)[0]), (B, n)
print('fast counter == slow counter on the example (96) and on 25 random multisets of nine', flush=True)
I = range(9)
r3 = []
for D in itertools.combinations(I, 2):
    v = [0]*9; v[D[0]] = 1; v[D[1]] = 2; r3.append(v)
r5 = []
for Q in itertools.combinations(I, 4):
    v = [0]*9
    for t, e in enumerate(Q): v[e] = t+1
    r5.append(v)
r7 = []
for W in itertools.combinations(I, 3):
    v = [0]*9; t = 1
    for e in I:
        if e not in W: v[e] = t; t += 1
    r7.append(v)
r3 = np.array(r3); r5 = np.array(r5); r7 = np.array(r7)
print(len(r3), len(r5), len(r7), len(r3)*len(r5)*len(r7))
dist = Counter(); ntot = 0
divs = divisors(105)
for a in range(len(r3)):
    for b0 in range(0, len(r5), 42):
        blk5 = r5[b0:b0+42]
        Bs = (r3[a][None, None, :]*70 + blk5[:, None, :]*21 + r7[None, :, :]*15) % 105
        Bs = Bs.reshape(-1, 9)
        # the classes are what they should be
        assert (Bs % 3 == r3[a][None, :]).all()
        res = bad_by_div(Bs, 105, divs)
        u = np.zeros_like(res[1])
        for d in divs: u |= res[d]
        tot = 2*u.sum(axis=1)
        per = np.stack([2*res[d].sum(axis=1) for d in divs] + [tot], axis=1)
        for row, cnt in zip(*np.unique(per, axis=0, return_counts=True)): dist[tuple(int(x) for x in row)] += int(cnt)
        ntot += len(Bs)
    if a % 6 == 5: print(a+1, 'of 36', ntot, round(time.time()-t0), 's', flush=True)
print('configurations:', ntot)
print('divisors', divs, '+ total; distribution of (bad at d ..., total):')
for k, v in sorted(dist.items()): print('  ', k, v)
