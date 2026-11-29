# Lemma N12, the four structures with N_7 nonempty, built on Z_245 and Z_1225 (and perturbed), against exact counts.
# usage: ra_n7.py seed secs
import sys, time, random
sys.path.insert(0, '/home/agent3/lean/lift-check/even/twelve/referee-t12a')
import numpy as np
from rlib import *
from ra_common import *
seed, secs = int(sys.argv[1]), float(sys.argv[2])
rng = random.Random(seed)
t0 = time.time()
kinds = {}
fails = []
cnt = 0

def build(n):
    b5 = vp(n, 5)
    c7 = vp(n, 7)          # 2
    kind = rng.choice(['i-a', 'i-b', 'ii', 'iii', 'iv'])
    p5 = list(range(5)); rng.shuffle(p5)
    p7 = list(range(7)); rng.shuffle(p7)
    c, c2 = rng.sample(range(7), 2)
    lvl7 = rng.choice([1, 2])
    def seven(d, grp=c):
        # residue modulo 49 of an element of the full group with digit d at the live level
        if lvl7 == 1:
            return d + 7 * rng.randrange(7)
        return grp + 7 * d
    out7 = lambda: (c2 + 7 * p7[0]) if lvl7 == 2 else None
    k = rng.randint(1, b5)
    def five(d):
        return (d * 5 ** (k - 1) + rng.randrange(5 ** (b5 - k)) * 5 ** k) % 5 ** b5
    el = []
    if kind == 'i-a':     # (6,1^6): T of six with (3,1,1,1,1) at 5 together with b_0
        d7 = [p7[0]] * 6 + p7[1:7]
        d5 = rng.choice([[p5[0], p5[0], p5[1], p5[2], p5[3], p5[4]] , [p5[0], p5[0], p5[0], p5[1], p5[2], p5[3]]])
        a = p5[0] if d5[2] == p5[1] else p5[4]
        d5 = d5 + [a] * 6
    elif kind == 'i-b':   # (6,1^6): T u b_0 = (1,1,1,1,1) and a pair elsewhere at 5 (needs two classes modulo 5^(k-1)): done by level k = 2
        d7 = [p7[0]] * 6 + p7[1:7]
        d5 = [p5[1], p5[2], p5[3], p5[4], p5[1], p5[1]] + [p5[0]] * 6
    elif kind == 'ii':    # (4,3,1^5)
        d7 = [p7[0]] * 4 + [p7[1]] * 3 + p7[2:7]
        t3 = rng.choice([[p5[0], p5[1], p5[1]], [p5[0], p5[2], p5[2]], [p5[0], p5[0], p5[0]], [p5[0], p5[1], p5[2]]])
        d5 = [p5[1], p5[2], p5[3], p5[4]] + t3 + [p5[0]] * 5
    elif kind == 'iii':   # (4,1^6) and two outside
        d7 = [p7[0]] * 4 + p7[1:7] + [None, None]
        o = rng.randrange(5)
        d5 = [p5[1], p5[2], p5[3], p5[4]] + [p5[0]] * 6 + [o, o]
    else:                 # (1^7) and five outside
        d7 = p7[:] + [None] * 5
        d5 = [p5[0]] * 7 + p5[:]
    if None in d7 and lvl7 == 1:
        lvl7 = 2
    r7 = [(seven(d) if d is not None else out7()) for d in d7]
    r5 = [five(d) for d in d5]
    if kind == 'i-b' and b5 >= 2:
        # T u b_0 at level 2 of 5: a full group (1,1,1,1,1) (four of T and b_0) and the other two of T as a pair in another group
        g, g2 = rng.sample(range(5), 2)
        q = rng.randrange(5)
        r5 = [g + 5 * p5[1], g + 5 * p5[2], g + 5 * p5[3], g + 5 * p5[4], g2 + 5 * q, g2 + 5 * q] + [g + 5 * p5[0]] * 6
    return kind, [crt([a, b], [5 ** b5, 7 ** c7]) for a, b in zip(r5, r7)]

while time.time() - t0 < secs:
    n = rng.choice([245, 1225])
    kind, B = build(n)
    if rng.random() < 0.3:
        B = list(B)
        B[rng.randrange(12)] = rng.randrange(n)
        kind += '+1'
    r = analyse(B, n)
    f, info = check_N12(B, n, r)
    cnt += 1
    key = (kind, info['s7'], info['n7'], info['n5'])
    kinds[key] = kinds.get(key, 0) + 1
    if f:
        fails.append((n, sorted(B), f))
        print('FAILURE', n, sorted(B), f, flush=True)
print('== built for N_7 (Lemma N12, largest prime 7), seed %d: %d multisets on Z_245 and Z_1225' % (seed, cnt))
print('  kind built, structure at the live level of 7 (sizes of the full group; outside), |N_7|, |N_5| : multisets')
for k, v in sorted(kinds.items(), key=lambda kv: (kv[0][0], -kv[1])):
    if v >= 20 or k[2]:
        print('   ', k, v)
print('  FAILURES:', len(fails), fails[:5])
print('seconds: %d' % (time.time() - t0))
