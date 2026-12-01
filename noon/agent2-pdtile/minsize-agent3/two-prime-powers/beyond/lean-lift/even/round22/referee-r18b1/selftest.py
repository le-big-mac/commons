# Referee: the counter against a brute force with complex numbers on small cases, and a known count
import cmath, itertools, random
import numpy as np
from rl import *
rng = random.Random(5)
for trial in range(40):
    n = rng.choice([15, 21, 35, 45, 75, 105, 49, 25, 175])
    m = rng.randint(3, 10)
    B = [rng.randrange(n) for _ in range(m)]
    if rng.random() < 0.5:
        B = [rng.randrange(n)] * 2 + [rng.randrange(n) for _ in range(m - 2)]
    for d in divisors(n):
        got = bad_at(B, d)
        z = cmath.exp(2j * cmath.pi / d)
        for idx in range(1 << m):
            s = sum((1 - 2 * ((idx >> t) & 1)) * z ** (B[t] % d) for t in range(m))
            assert (abs(s) < 1e-9) == bool(got[idx]), (n, B, d, idx)
print("selftest: 40 small multisets, every divisor, every signing: agree with the complex brute force")
# beta(6) = 11/32: a multiset of six with 22 bad signings of 64 is known to exist; here only a sanity count on Z_15
B = [0, 5, 10, 0, 3, 6]
tot = np.zeros(1 << 6, dtype=bool)
for d in divisors(15): tot |= bad_at(B, d)
print("sanity count", B, int(tot.sum()))
