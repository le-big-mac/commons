"""Link between the systems of sys2.py and decorations: for a random system on a set V of odd primes, the decoration on
Z_(prod V) whose element x is = t (mod p) if x is the t-th single of p and = 0 (mod p) otherwise; its K_other, counted
from the definition over all signings (slib.py), is compared with E[N] of the system (sys2.EN).  usage: sysdec.py seconds seed"""
import sys, time, random
import numpy as np
from fractions import Fraction as Fr
from slib import divisors, values, crt
from sys2 import EN
secs = float(sys.argv[1]); rng = random.Random(int(sys.argv[2])); t0 = time.time(); n = 0; bad = 0; shared = 0; byV = {}; maxr = 0
while time.time() - t0 < secs:
    V = rng.choice([[3, 5], [3, 7], [5, 7], [3, 5, 7], [3, 5, 11], [3, 5, 7, 11], [3, 11, 13], [3, 5, 13], [5, 7, 11], [3, 7, 11]])
    th = rng.choice([0.1, 0.4, 0.8, 0.95]); pool = []; A = {}; order = V[:]; rng.shuffle(order); c = 0
    for p in order:
        mine = []
        for _ in range(p - 1):
            cand = [x for x in pool if x not in mine]
            if cand and rng.random() < th: mine.append(rng.choice(cand))
            else: mine.append(c); pool.append(c); c += 1
        A[p] = mine
    if c > 16: continue
    extra = rng.randint(0, min(2, 16 - c)); r = c + extra
    L = 1
    for p in V: L *= p
    D = [crt([((A[p].index(x) + 1) if x in A[p] else 0, p) for p in V]) for x in range(r)]
    cols = [values(D, d) for d in divisors(L)]
    M = np.stack([np.where(ex, v, 10**9) for ex, v in cols], axis=1); M.sort(axis=1)
    first = np.ones_like(M, dtype=bool); first[:, 1:] = M[:, 1:] != M[:, :-1]
    ko = Fr(int((first & (M < 10**9) & (((M - r) % 2) != 0)).sum()), 1 << r)
    en = EN(V, A); n += 1; maxr = max(maxr, r); byV[tuple(V)] = byV.get(tuple(V), 0) + 1
    if c < sum(p - 1 for p in V): shared += 1
    if ko != en: bad += 1; print("FAILURE", V, A, D, ko, en, flush=True)
print("decorations", n, "(with a shared single:", shared, ") largest size", maxr, "; K_other = E[N] of the system in all but", bad)
print("by set of primes", byV)
