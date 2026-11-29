"""Sanity of dlib against a floating-point evaluation at roots of unity (independent of the reduction tables)."""
import numpy as np, cmath, random
from dlib import *
random.seed(5)
tot = 0
for M in (9, 15, 27, 45, 75, 105, 135, 225, 315):
    mod = Mod(M)
    for n in (3, 4, 6, 7, 8):
        Bs = np.array([[random.randrange(M) if random.random() < .5 else random.choice([0, 1, 3, 5, 9, 15, M // 3, M // 5 if M % 5 == 0 else 2]) for _ in range(n)] for _ in range(40)])
        o = analyse(Bs, mod); E = signs(n)
        for d in mod.divs:
            z = np.exp(2j * np.pi * (Bs % d) / d)       # K x n
            val = np.abs(z @ E.T.astype(float))          # K x 2^n
            assert ((val < 1e-9) == o['flat'][d]).all(), (M, n, d)
        tot += 40
print('sanity: multisets compared with floating-point roots at every divisor:', tot, 'no difference')
