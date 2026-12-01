"""Referee: a climb on ONE level of 3: eleven pairs on Z_5775 = Z_(3*25*7*11), the classes modulo 3 held (six, three, two
pairs: first split (12,6,4)); there the count is 705432 + 100980 + |S' u N'(B)|.  Exact counts (cnt.py), cached by divisor.
Starts: my lift reduced modulo 5775 (|S' u N'| = 9458), or random residues.   usage: climb1.py seed seconds start temperature"""
import sys, time, random, math
import numpy as np
import cnt
from w16 import crt_list

MODS = (3, 25, 7, 11)
N = 3 * 25 * 7 * 11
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
lift = [61779, 156425, 173229, 211045, 235503, 310730, 338215, 417852, 428076, 464526, 465385]
P = [[b % 3, b % 25, b % 7, b % 11] for b in lift]
t0 = time.time()
best = 0; bestP = None; ne = 0; nstarts = 0
BASE = 705432 + 100980
while time.time() - t0 < secs:
    if start == 'random' or nstarts > 0:
        for p in P:
            p[1] = rnd.randrange(25); p[2] = rnd.randrange(7); p[3] = rnd.randrange(11)
    nstarts += 1
    cur = count(build(P))
    print('start', nstarts, cur, '|S\' u N\'| =', cur - BASE, flush=True)
    if cur > best:
        best = cur; bestP = [p[:] for p in P]
    stale = 0
    while time.time() - t0 < secs and stale < 400:
        Q = [p[:] for p in P]
        mv = rnd.random(); i = rnd.randrange(11)
        if mv < 0.25:
            Q[i][1] = (Q[i][1] // 5) * 5 + rnd.randrange(5)
        elif mv < 0.4:
            Q[i][1] = Q[i][1] % 5 + 5 * rnd.randrange(5)
        elif mv < 0.6:
            Q[i][2] = rnd.randrange(7)
        elif mv < 0.7:
            Q[i][3] = rnd.randrange(11)
        else:
            j = rnd.randrange(11); c = rnd.choice((1, 1, 2, 2, 3))
            Q[i][c], Q[j][c] = Q[j][c], Q[i][c]
        if Q == P:
            continue
        v = count(build(Q)); ne += 1
        if v >= cur or rnd.random() < math.exp((v - cur) / temp):
            if v > cur:
                stale = 0
            else:
                stale += 1
            P = Q; cur = v
            if v > best:
                best = v; bestP = [p[:] for p in P]
                print('  better:', best, '|S\' u N\'| =', best - BASE, sorted(build(P)), 'after', ne, 'counts,', round(time.time() - t0), 's', flush=True)
        else:
            stale += 1
print('starts', nstarts, 'counts', ne, 'best', best, '|S\' u N\'| =', best - BASE, 'on Z_%d' % N, sorted(build(bestP)), 'in', round(time.time() - t0), 's')
