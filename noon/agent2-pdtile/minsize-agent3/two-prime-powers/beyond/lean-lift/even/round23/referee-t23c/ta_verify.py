# verification of the counter: (1) against a naive complex check on small multisets; (2) the brief's multiset.
import sys, time, random, cmath
import numpy as np
from itertools import product
from ta_lib import Cnt, divisors, factor

rng = random.Random(5)
nfail = 0
ncase = 0
for trial in range(60):
    n = rng.choice([15, 21, 35, 45, 63, 75, 105, 147, 225, 315, 385, 1155])
    m = rng.choice([4, 5, 6, 7, 8, 9, 10])
    # few distinct residues so that bad signings exist
    pool = [rng.randrange(n) for _ in range(rng.choice([2, 3, 4, 6, 10]))]
    B = [rng.choice(pool) + rng.choice([0, 0, n // 3 if n % 3 == 0 else 0, n // 5 if n % 5 == 0 else 0]) for _ in range(m)]
    B = [b % n for b in B]
    C = Cnt(B, n)
    for d in divisors(n):
        got = set(int(i) for i in C.bad_at(d))
        z = cmath.exp(2j * cmath.pi / d)
        want = set()
        for idx in range(1 << (m - 1)):
            s = sum(((1 if (idx >> j) & 1 else -1) if j < m - 1 else 1) * z ** (B[j] % d) for j in range(m))
            if abs(s) < 1e-9:
                want.add(idx)
        ncase += 1
        if got != want:
            nfail += 1
            print("MISMATCH", n, B, d, len(got), len(want))
print("naive check: %d (multiset, divisor) cases, mismatches %d" % (ncase, nfail), flush=True)

BR = [60920860, 16166150, 61056996, 93525432, 72645573, 51765714, 95708250, 72722925, 16418535, 42687480, 19702155,
      108263265, 18639810, 67301325, 48939345, 76271580, 109783800, 21609000, 109108545, 6933990, 109793970, 81964155,
      88174800]
for n in (15015, 4849845, 111546435):
    t0 = time.time()
    C = Cnt(BR, n)
    least = np.zeros(C.size, dtype=np.int64)
    by = {}
    for d in divisors(n):
        if d == 1:
            continue
        idx = C.bad_at(d)
        new = idx[least[idx] == 0]
        least[new] = d
        if len(new):
            by[d] = 2 * len(new)
    print("n =", n, "bad signings", sum(by.values()), "by least divisor", by, "seconds %.1f" % (time.time() - t0), flush=True)
