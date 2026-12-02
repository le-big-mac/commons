# sanity of rblib against floating point on small cases
import numpy as np, cmath, itertools, random
from rblib import *
random.seed(5)
tot = 0
for n in (45, 105, 225, 63, 75, 315):
    for t in range(40):
        m = random.choice([6, 7, 8, 9])
        pool = [random.randrange(n) for _ in range(random.choice([2, 3, 4, 9]))]
        B = [random.choice(pool) for _ in range(m)]
        for d in divisors(n):
            M = bad_at(B, d)
            h = m // 2
            z = cmath.exp(2j * cmath.pi / d)
            for i in range(1 << h):
                for j in range(1 << (m - h)):
                    e = list(signs(h)[i]) + list(signs(m - h)[j])
                    s = sum(int(x) * z ** b for x, b in zip(e, B))
                    assert (abs(s) < 1e-9) == bool(M[i, j]), (n, B, d, i, j)
                    tot += 1
print("signings compared with floating point:", tot, "all agree")
