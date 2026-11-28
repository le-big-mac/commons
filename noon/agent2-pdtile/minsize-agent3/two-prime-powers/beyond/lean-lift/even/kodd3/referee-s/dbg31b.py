import random, itertools
from fractions import Fraction as Fr
from rlib import *
from rt6 import make, single_structure
rng = random.Random(3); n = 0; both = 0; compat = 0; b12free = 0
for _ in range(1500):
    D, L = make(rng); fac = factor(L); P = sorted(p for p in fac if p >= 5)
    ss = {p: single_structure(D, L, p) for p in P}
    sing = [p for p in P if ss[p] is not None]
    n += 1
    if len(sing) >= 2:
        both += 1
        res3 = [b % 3 for b in D]; b12 = {res3.index(1), res3.index(2)}
        for p, q in itertools.combinations(sing, 2):
            if not (set(ss[p][1]) & set(ss[q][1])):
                compat += 1
                if not (set(ss[p][1]) & b12) and not (set(ss[q][1]) & b12): b12free += 1
print(n, "decorations; with two single primes:", both, "; compatible pairs:", compat, "; of them both compatible with 3:", b12free)
