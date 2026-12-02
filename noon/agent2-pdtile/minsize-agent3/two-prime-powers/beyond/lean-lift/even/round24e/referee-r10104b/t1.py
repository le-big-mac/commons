# the criterion of rfb.py against the definition with complex numbers, and the two routines against each other
import random, sys, time
import numpy as np
from rfb import *
random.seed(5)
t0 = time.time()
nm = 0; npairs = 0
for trial in range(240):
    n = random.choice([45, 105, 315, 225, 1155, 135, 75, 525, 3465, 175, 385, 8505])
    m = random.randint(3, 10)
    if random.random() < 0.5:
        base = [random.randrange(n) for _ in range((m + 1) // 2)]
        B = (base + base)[:m]
    else:
        # few residues, so that bad signings exist at many divisors
        pool = [random.randrange(n) for _ in range(3)]
        g = random.choice([x for x in divisors(n) if x > 1])
        B = [(random.choice(pool) + (n // g) * random.randrange(g)) % n for _ in range(m)]
    S = signs(m)
    for d in divisors(n):
        bd = bad_direct(B, d)
        idx = bad_mitm(B, d, m // 2)
        bm = np.zeros(1 << m, dtype=bool); bm[idx] = True
        assert len(idx) == len(set(idx.tolist()))
        assert (bd == bm).all(), (B, n, d)
        for a in range(1 << m):
            assert bool(bd[a]) == bad_complex(B, d, S[a]), (B, n, d, a)
        npairs += int(bd.sum())
    nm += 1
print('%d multisets (3 to 10 elements, twelve moduli), every divisor, every signing: direct = meet of halves = complex definition (ASSERTED); %d bad (signing, divisor) pairs' % (nm, npairs))
print('seconds: %.1f' % (time.time() - t0))
