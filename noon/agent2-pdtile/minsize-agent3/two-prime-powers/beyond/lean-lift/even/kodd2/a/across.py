"""Cross-check of alib.Dec (rows of class sums with binomial weights) against the author's kodd_lib.K_pair (every signing listed),
on random multisets with repeated residues; and of the new-value probabilities at every divisor."""
import numpy as np
from collections import Counter
from fractions import Fraction as Fr
from alib import Dec, divisors
import kodd_lib_copy_of_the_authors as kl
rng = np.random.default_rng(5); n = 0; bad = 0
for M in (25, 75, 175, 125, 45, 105):
    for _ in range(60):
        r = int(rng.integers(2, 11)); pool = [int(x) for x in rng.integers(0, M, size=int(rng.integers(1, 6)))]
        D = [pool[int(rng.integers(0, len(pool)))] if rng.random() < 0.6 else int(rng.integers(0, M)) for _ in range(r)]
        d = Dec(M, dict(Counter(D))); vals = kl.values(M, D); ks, ko = kl.K_pair(M, D, vals); n += 1
        if (d.K(True), d.K(False)) != (ks, ko): bad += 1; print("DIFFERENT K", M, D)
        for e in divisors(M):
            if e > 1 and d.prob(d.new_at(e)) != Fr(int(kl.new_at(vals, e).sum()), 2**r): bad += 1; print("DIFFERENT new", M, D, e)
print(f"{n} multisets of 2 to 10 elements on Z_25, 75, 175, 125, 45, 105: K_same, K_other and P(new at e) for every e compared; differences: {bad}")
