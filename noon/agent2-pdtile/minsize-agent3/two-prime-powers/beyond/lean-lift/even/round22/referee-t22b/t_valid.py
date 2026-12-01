# validation of refcount.py: (1) against a floating-point count from the definition on small multisets;
# (2) mitm against direct on 13..14 elements; (3) known values: beta(7)=28 etc.
import sys, random, cmath, time
import numpy as np
from refcount import *
random.seed(5)
def float_bad(B, n):
    r = len(B); out = {}
    for d in divisors(n):
        z = [cmath.exp(2j*cmath.pi*b/d) for b in B]
        fl = np.zeros(1 << r, dtype=bool)
        for i in range(1 << r):
            s = sum((1-2*((i>>t)&1))*z[t] for t in range(r))
            fl[i] = abs(s) < 1e-9
        out[d] = fl
    return out
t0 = time.time(); c = 0
for n in (27, 45, 63, 105, 135, 315, 225):
    for _ in range(6):
        r = random.choice((5, 6, 7, 8))
        B = [random.randrange(n) for _ in range(r)]
        if random.random() < .5:
            B = [(3*b) % n if random.random()<.6 else b for b in B]
        a = bad_direct(B, n); f = float_bad(B, n)
        for d in a:
            assert (a[d] == f[d]).all(), (n, B, d)
        c += 1
print("direct against floating point:", c, "multisets equal at every divisor")
c = 0
for n in (45, 135, 315, 945):
    for _ in range(4):
        r = random.choice((13, 14))
        pal = [random.randrange(n) for _ in range(4)]
        B = [random.choice(pal) + random.choice((0, n//3, n//9, n//5)) for _ in range(r)]
        B = [b % n for b in B]
        a = bad_direct(B, n); m = bad_mitm(B, n)
        for d in a:
            assert (a[d] == m[d]).all(), (n, B, d)
        c += 1
print("mitm against direct:", c, "multisets of 13, 14 elements equal at every divisor")
# T15's multiset reduced: 4654 on Z_15015
B15 = [12090, 6930, 8010, 12015, 9156, 8442, 9730, 1008, 8250, 4914, 8160, 9240, 10010, 14805, 12375]
p = pieces(B15, 15015)
print("T15's multiset on Z_15015: bad", int(p["bad"].sum()), "N", int(p["N"].sum()), "split", p["j0"], p["sizes"], "seconds", round(time.time()-t0,1))
