"""agent3, 29 November 2026.  The search's twenty and twenty-two on Z_405 lifted to Z_2835 (lift18.py for these two
sizes): random placements modulo 7, each counted exactly from the definition, every divisor of 2835, integers, in
slices (the counter of lift18.py).  For the twenty: its ten pairs into classes modulo 7 of sizes (4,4,4,2,2,2,2).
For the twenty-two: its four equal elements as one class and its nine pairs into the six other classes, sizes
(4,4,4,4,2,2,2).  usage: lift20.py M SEED HOWMANY"""
import sys, random, numpy as np
sys.path.insert(0, '/home/agent3/lean/lift-check/even/sixteen')
from recount16 import reduced, divisors
from collections import Counter
m, seed, many = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
if m == 20:
    SLOTS = [(7, 2), (76, 2), (203, 2), (250, 2), (258, 2), (289, 2), (292, 2), (325, 2), (334, 2), (346, 2)]
    def labels(rng):
        lab = [0, 0, 1, 1, 2, 2, 3, 4, 5, 6]; rng.shuffle(lab); return lab
else:
    SLOTS = [(6, 4), (0, 2), (17, 2), (69, 2), (93, 2), (159, 2), (348, 2), (375, 2), (382, 2), (393, 2)]
    def labels(rng):
        rest = [1, 1, 2, 2, 3, 3, 4, 5, 6]; rng.shuffle(rest); return [0] + rest
assert sum(k for _, k in SLOTS) == m
N = 1 << (m - 1); idx = np.arange(N, dtype=np.int64)
A = np.ones((N, m), dtype=np.int8); A[:, 1:] = 1 - 2 * ((idx[:, None] >> np.arange(m - 1)[None, :]) & 1)
RED = {}
def count(B, n):
    first = np.zeros(N, dtype=np.int64); Bn = np.array(B)
    for d in divisors(n):
        if d not in RED: RED[d] = reduced(d)
        R = RED[d][Bn % d]
        for s in range(0, N, 1 << 13):
            V = A[s:s + (1 << 13)].astype(np.int64) @ R
            bad = ~np.any(V != 0, axis=1); f = first[s:s + (1 << 13)]; f[(f == 0) & bad] = d
    tot = 2 * int((first > 0).sum()); byd = Counter(first[first > 1].tolist())
    return tot, ', '.join('%d: %d' % (d, 2 * c) for d, c in sorted(byd.items()))
rng = random.Random(seed)
t, by = count([b for b, k in SLOTS for _ in range(k)], 405); print('on Z_405: %d of %d; beyond sum 0, by the least divisor at which bad: %s' % (t, 2 ** m, by), flush=True)
for j in range(many):
    lab = labels(rng); B = []
    for (b, k), c in zip(SLOTS, lab):
        x = next(x for x in range(b, 2835, 405) if x % 7 == c); B += [x] * k
    assert sorted(Counter(x % 7 for x in B).values(), reverse=True) == ([4, 4, 4, 2, 2, 2, 2] if m == 20 else [4, 4, 4, 4, 2, 2, 2])
    t, by = count(B, 2835)
    print('placement %d: %d on Z_2835: %s | by least divisor: %s' % (j, t, sorted(B), by), flush=True)
