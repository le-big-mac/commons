# checks of the referee's engine: Ramanujan sums against a direct sum; mask() against reduction modulo the
# cyclotomic polynomial; the brief's multiset.
import sys, cmath, math, random, time
import numpy as np
import rb
# 1. Ramanujan sums against the complex sum
bad = 0; tested = 0
for d in range(1, 121):
    for k in range(d):
        s = sum(cmath.exp(2j * math.pi * a * k / d) for a in range(1, d + 1) if math.gcd(a, d) == 1)
        tested += 1
        if abs(s - rb.ram(d, k)) > 1e-6: bad += 1
print("Ramanujan sums: pairs (d,k) tested", tested, "different", bad)
# 2. the brief's multiset
B = [12090, 6930, 8010, 12015, 9156, 8442, 9730, 1008, 8250, 4914, 8160, 9240, 10010, 14805, 12375]
n = 15015
t = time.time()
tot = np.zeros(1 << 15, bool); per = {}
for d in rb.divisors(n):
    mk = rb.mask(B, d)
    if mk.any(): per[d] = int(mk.sum())
    tot |= mk
print("brief's multiset: by divisor", per, "total", int(tot.sum()), "seconds %.2f" % (time.time() - t))
# 3. mask against the slow reduction modulo the cyclotomic polynomial, all signings
rng = random.Random(5)
cmpd = 0; diff = 0
for d in (3, 5, 7, 11, 13, 15, 21, 35, 105, 165, 1155):
    a = rb.mask(B, d); b = rb.mask_slow(B, d); cmpd += 1; diff += int((a != b).any())
for trial in range(60):
    nn = rng.choice([15, 45, 75, 105, 135, 225, 315, 525, 735, 1155])
    m = rng.choice([9, 12, 14, 15])
    if rng.random() < 0.5:
        A = [rng.randrange(nn) for _ in range(m)]
    else:
        base = [rng.randrange(nn) for _ in range(4)]
        A = [rng.choice(base) + rng.choice([0, 0, nn // 3, nn // 5, 2 * nn // 5, nn // 15]) for _ in range(m)]
        A = [x % nn for x in A]
    for d in rb.divisors(nn):
        if d == 1: continue
        a = rb.mask(A, d); b = rb.mask_slow(A, d); cmpd += 1; diff += int((a != b).any())
print("mask against reduction modulo the cyclotomic polynomial: pairs (multiset, divisor) compared", cmpd, "different", diff)
