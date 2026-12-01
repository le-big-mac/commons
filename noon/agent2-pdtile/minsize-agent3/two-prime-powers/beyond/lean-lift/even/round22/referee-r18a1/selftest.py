# cross-check of the exact criterion of reflib.py against floating point from the definition, and the record's count
import sys, time, random
import numpy as np
import reflib as L

t0 = time.time()
rng = random.Random(5)
nchk = 0
for n in [45, 105, 315, 945, 1155, 3465, 225, 2205, 4725]:
    for m in [6, 9, 12, 14]:
        for rep in range(3):
            if rep == 0:
                B = [rng.randrange(n) for _ in range(m)]
            else:
                # structured: pairs and shifts by n/p
                base = [rng.randrange(n) for _ in range(3)]
                B = []
                while len(B) < m:
                    b = rng.choice(base)
                    p = rng.choice(list(L.factor(n).keys()))
                    B.append((b + rng.randrange(p) * (n // p)) % n)
            for d in L.divisors(n):
                a = L.bad_at(B, d)
                f = L.float_bad(B, n, d)
                assert len(a) == len(f) and np.array_equal(a, f), (n, B, d, len(a), len(f))
                nchk += 1
print("exact criterion = floating point from the definition on", nchk, "pairs (multiset, divisor); seconds", round(time.time() - t0, 1))

# the record: eleven pairs on Z_93555
n = 93555
R = [19483, 38207, 44540, 60401, 65930, 67814, 70931, 73805, 82098, 91979, 93047]
B = sorted(R + R)
m = len(B)
t0 = time.time()
bad = np.zeros(1 << m, dtype=bool)
for d in L.divisors(n):
    bad[L.bad_at(B, d)] = True
tot = int(bad.sum())
F0 = int(len(L.bad_at(B, 1)))
print("record: bad", tot, "sum 0:", F0, "outside:", tot - F0, "seconds", round(time.time() - t0, 1))
assert tot == 836930 and F0 == 705432
print("3-split:", [len(c) for c in L.split3(B)[1]], "split level", L.split3(B)[0])
