# my counter against the bare definition in floating point (sum of signed roots of unity, absolute value below 1e-9), small multisets
import sys, random, cmath, math
sys.path.insert(0, '.')
import numpy as np
from cnt24 import bad_mask, divisors
rng = random.Random(5)
tot = 0; sets = 0; nb = 0
for n in (105, 315, 1155, 225, 2205, 3465, 675):
    for rep in range(6):
        m = rng.choice([8, 10, 11, 12])
        pool = [rng.randrange(n) for _ in range(rng.choice([3, 5, 12]))]
        els = [rng.choice(pool) if rng.random() < 0.7 else rng.randrange(n) for _ in range(m)]
        if rep % 2 == 0:  # structured: few residues modulo each prime power
            els = [(3 * rng.randrange(n // 3) + rng.choice([0, 0, 1])) % n if rng.random() < 0.5 else rng.choice(pool) for _ in range(m)]
        sg = np.array([[1 if (s >> k) & 1 else -1 for k in range(m)] for s in range(1 << m)], dtype=float)
        for d in divisors(n):
            z = np.array([cmath.exp(2j * math.pi * (b % d) / d) for b in els])
            val = np.abs(sg @ z)
            fl = val < 1e-9
            assert not ((val > 1e-9) & (val < 1e-6)).any()
            ex = bad_mask(els, d)
            assert (fl == ex).all(), (n, els, d)
            tot += 1; nb += int(ex.sum())
        sets += 1
print(f'RESULT: {sets} multisets of 8 to 12 elements, {tot} pairs (multiset, divisor) compared over all signings, {nb} bad signings in all; every bad set equal')
