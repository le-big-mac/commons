# Referee: a heavy element beside at most three other elements: is every bad signing of sum 0?  (every signing, every divisor)
import random
from math import comb
from reflib import bad_sets, union, divisors
rng = random.Random(41)
n_checked = 0
for m in (8, 10, 12):
    for n in (9, 15, 21, 27, 45, 63, 105, 135):
        for r in (1, 2, 3):
            for _ in range(40):
                x = rng.randrange(n)
                others = []
                while len(others) < r:
                    y = rng.randrange(n)
                    if rng.random() < 0.5:       # structured: differences that are multiples of n/p
                        p = rng.choice([q for q in (3, 5, 7) if n % q == 0])
                        y = (x + (n // p) * rng.randrange(1, p)) % n
                    if y != x:
                        others.append(y)
                B = [x] * (m - r) + others
                bad = bad_sets(B, n)
                nb = int(union(bad, divisors(n), 1 << m).sum())
                assert nb == comb(m, m // 2), (B, n, nb)
                n_checked += 1
print("multisets with m - r equal elements and r <= 3 others (m = 8, 10, 12; eight moduli):", n_checked,
      "; every one has exactly C(m, m/2) bad signings (asserted)")
