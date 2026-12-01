# self-test of the counter against a direct complex evaluation on small cases, and against known values
import numpy as np, itertools, cmath, random
from rcount import *
random.seed(5)
def brute(B, n):
    m = len(B); res = {}
    for d in divisors(n):
        z = cmath.exp(2j * cmath.pi / d)
        pw = [z ** (b % d) for b in B]
        s = set()
        for idx in range(1 << m):
            t = sum((pw[i] if (idx >> i) & 1 else -pw[i]) for i in range(m))
            if abs(t) < 1e-9: s.add(idx)
        res[d] = s
    return res
bad = 0
for trial in range(60):
    n = random.choice([15, 21, 35, 45, 63, 105, 75, 27, 25, 49])
    m = random.choice([6, 8, 9, 10])
    k = random.choice([2, 3, 5, 7])
    pool = [random.randrange(n) for _ in range(k)]
    B = [random.choice(pool) if random.random() < .7 else random.randrange(n) for _ in range(m)]
    br = brute(B, n)
    for d in divisors(n):
        mine = set(int(v) for v in bad_at(B, d))
        if mine != br[d]:
            bad += 1; print("DIFFERS", B, n, d, len(mine), len(br[d]))
print("self-test: 60 random small multisets, every divisor, exact counter against complex evaluation; differences:", bad)
# known: beta(8) = 39/128 -> 78 bad signings of 256 at the best; four pairs on Z_15 ... just print a count
B = [0, 0, 1, 1, 3, 3, 9, 9]
tot = set()
for d in divisors(45): tot |= set(int(v) for v in bad_at([b % 45 for b in B], d))
print("four pairs [0,0,1,1,3,3,9,9] on Z_45: bad signings", len(tot))
