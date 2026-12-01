import time, sys
from cnt import *
import rulelib
# a sanity check on small objects against a brute force with complex numbers is in t_small.py; here: timing
n = 93555
import random
rng = random.Random(1)
B = sorted(rng.randrange(n) for _ in range(22))
t = time.time(); r = pieces(B, n); print(time.time() - t, {k: v for k, v in r.items() if k != 'byd'})
B = [3*rng.randrange(n//3) for _ in range(9)]*2 + [1, 1, 2, 2]
t = time.time(); r = pieces(B, n); print(time.time() - t, {k: v for k, v in r.items() if k != 'byd'})
