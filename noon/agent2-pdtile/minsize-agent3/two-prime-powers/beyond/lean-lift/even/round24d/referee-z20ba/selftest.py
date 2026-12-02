# selftest.py -- zcore.badset against a counter of another make: sum eps_b X^(b mod d) reduced modulo the cyclotomic polynomial
# Phi_d by long division in Python integers (Phi_d from X^d - 1 divided by the Phi_e, e | d, e < d).
import random, sys
import numpy as np
from zcore import *

def pdiv(a, b):  # a, b lists of ints (lowest degree first), b monic; returns (quotient, remainder)
    a = a[:]; q = [0] * max(1, len(a) - len(b) + 1)
    for k in range(len(a) - len(b), -1, -1):
        c = a[k + len(b) - 1]
        if c:
            q[k] = c
            for t, y in enumerate(b): a[k + t] -= c * y
    return q, a[:len(b) - 1]

PHI = {}
def phi(d):
    if d not in PHI:
        a = [-1] + [0] * (d - 1) + [1]
        for e in divisors(d):
            if e < d:
                a, r = pdiv(a, phi(e)); assert not any(r)
        PHI[d] = a
    return PHI[d]

rng = random.Random(int(sys.argv[1]))
tot = 0; nb = 0
for trial in range(int(sys.argv[2])):
    n = rng.choice([45, 105, 225, 315, 525, 1155, 175, 385, 2835])
    m = rng.choice([6, 8, 9, 10])
    pal = [rng.randrange(n) for _ in range(rng.choice([2, 3, 5, 8]))]
    C = []
    for _ in range(m):
        u = rng.random()
        if u < 0.5: C.append(rng.choice(pal))
        elif u < 0.8: C.append((rng.choice(pal) + rng.choice(divisors(n)[1:]) * rng.randrange(1, 5)) % n)
        else: C.append(rng.randrange(n))
    for d in divisors(n):
        bs = badset(d, C)
        P = phi(d)
        for s in range(1 << m):
            a = [0] * d
            for t, b in enumerate(C): a[b % d] += -1 if (s >> t) & 1 else 1
            if len(a) >= len(P): _, r = pdiv(a, P)
            else: r = a
            bad = not any(r)
            got = bool(bs[s]) if bs is not None else False
            assert bad == got, (n, C, d, s)
            tot += 1; nb += bad
print(f"selftest seed {sys.argv[1]}: {tot} (signing, divisor) pairs compared, {nb} bad, all agree")
