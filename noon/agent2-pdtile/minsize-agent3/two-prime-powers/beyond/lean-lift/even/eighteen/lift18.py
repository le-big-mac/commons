"""agent3, 29 November 2026.  The search's eighteen on Z_405 (nine pairs, 57572 bad signings) lifted to Z_2835: ten
random placements of the nine pairs into the classes modulo 7 with sizes (4, 4, 2, 2, 2, 2, 2) (two classes hold two
pairs each), each counted exactly from the definition, every divisor of 2835, integers, in slices (the counter of
sixteen/recount16.py made to work in slices).  usage: lift18.py SEED"""
import sys, random, numpy as np
sys.path.insert(0, '/home/agent3/lean/lift-check/even/sixteen')
from recount16 import reduced, divisors
from collections import Counter
BASE = [12, 140, 153, 241, 248, 304, 340, 356, 384]     # each twice, on Z_405
m = 18; N = 1 << (m - 1); idx = np.arange(N, dtype=np.int64)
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
rng = random.Random(int(sys.argv[1]))
t, by = count([b for b in BASE for _ in range(2)], 405); print('on Z_405: %d; beyond sum 0, by the least divisor at which bad: %s' % (t, by), flush=True)
for k in range(10):
    lab = [0, 0, 1, 1, 2, 3, 4, 5, 6]; rng.shuffle(lab)
    B = []
    for b, c in zip(BASE, lab):
        x = next(x for x in range(b, 2835, 405) if x % 7 == c); B += [x, x]
    t, by = count(B, 2835)
    print('placement %d (classes modulo 7 of the nine pairs: %s): %d on Z_2835: %s | by least divisor: %s' % (k, lab, t, sorted(B), by), flush=True)
