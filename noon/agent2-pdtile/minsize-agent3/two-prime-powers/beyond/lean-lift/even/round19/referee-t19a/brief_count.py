# Referee: the brief's multiset counted by the tensor counter, every divisor of the modulus.
import sys, time
import numpy as np
from tens19 import divisors, bad_at
B = [2152150, 4304300, 636636, 3435432, 1384383, 4183179, 2335620, 1458030, 76560, 3230010, 4430925, 1474830, 3053655, 3246810, 700245, 2550765, 2121480, 4708065, 3015375]
for n in (4849845, 255255):
    t0 = time.time()
    allbad = set()
    least = {}
    for d in divisors(n):
        s = bad_at([b % n for b in B], d)
        new = set(s.tolist()) - allbad
        if new:
            least[d] = 2 * len(new)
        allbad |= new
    print(n, "bad signings:", 2 * len(allbad), "by the least divisor:", least, "seconds", round(time.time() - t0, 1))
