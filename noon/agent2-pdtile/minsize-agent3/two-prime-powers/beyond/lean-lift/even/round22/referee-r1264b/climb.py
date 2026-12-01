"""Referee: a climb in the row (12,6,4): eleven pairs on Z_(3^5 * 25 * 7), first split held (the residues modulo 3 are
never moved); exact count of the bad signings at every divisor (cnt.py; results cached by divisor and residues).
Start: my lift of the planner's multiset (834300) or a random multiset with its residues modulo 3.
usage: climb.py seed seconds start(lift|random) temperature"""
import sys, time, random, math
import numpy as np
import cnt
from w16 import crt_list

MODS = (243, 25, 7)
N = 243 * 25 * 7
DIVS = cnt.divisors(N)
cache = {}


def count(B):
    seen = np.zeros(1 << 22, dtype=bool)
    for d in DIVS:
        key = tuple(b % d for b in B)
        c = cache.get(d)
        if c is None or c[0] != key:
            c = (key, cnt.bad_at(B, d))
            cache[d] = c
        seen[c[1]] = True
    return int(seen.sum())


def build(P):
    return [crt_list(list(p), MODS) for p in P for _ in (0, 1)]


seed, secs, start, temp = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3], float(sys.argv[4])
rnd = random.Random(seed)
lift = [2826, 3129, 13055, 19254, 22878, 28850, 35127, 39276, 40135, 40540, 40945]
P = [[b % 243, b % 25, b % 7] for b in lift]
if start == 'random':
    for p in P:
        p[0] = p[0] % 3 + 3 * rnd.randrange(81)
        p[1] = rnd.randrange(25)
        p[2] = rnd.randrange(7)
t0 = time.time()
cur = count(build(P)); best = cur; bestP = [p[:] for p in P]
print('start', start, cur, sorted(build(P)), flush=True)
ne = 0; nacc = 0
while time.time() - t0 < secs:
    Q = [p[:] for p in P]
    mv = rnd.random()
    i = rnd.randrange(11)
    if mv < 0.3:
        k = rnd.randrange(1, 5)
        dgt = (Q[i][0] // 3 ** k) % 3
        new = rnd.choice([x for x in range(3) if x != dgt])
        Q[i][0] += (new - dgt) * 3 ** k
    elif mv < 0.5:
        if rnd.random() < 0.5:
            Q[i][1] = (Q[i][1] // 5) * 5 + rnd.randrange(5)
        else:
            Q[i][1] = Q[i][1] % 5 + 5 * rnd.randrange(5)
    elif mv < 0.65:
        Q[i][2] = rnd.randrange(7)
    else:
        j = rnd.randrange(11)
        c = rnd.choice((0, 1, 1, 2, 2))
        if c == 0:
            if Q[i][0] % 3 != Q[j][0] % 3:
                continue
        Q[i][c], Q[j][c] = Q[j][c], Q[i][c]
    if Q == P:
        continue
    v = count(build(Q)); ne += 1
    if v >= cur or rnd.random() < math.exp((v - cur) / temp):
        P = Q; cur = v; nacc += 1
        if v > best:
            best = v; bestP = [p[:] for p in P]
            print('  better:', best, 'outside F_0', best - 705432, sorted(build(P)), 'after', ne, 'counts,', round(time.time() - t0), 's', flush=True)
print('counts', ne, 'accepted', nacc, 'best', best, 'outside F_0', best - 705432, 'on Z_%d' % N, sorted(build(bestP)), 'in', round(time.time() - t0), 's')
if best > 836930:
    print('ABOVE THE RECORD 836930')
