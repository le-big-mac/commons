"""Referee n24a, second look: Remark M24 against counts.  A multiset on a modulus with 23 or 29: N'(B) as a SET of signings
is the same when the elements are reduced modulo the part of the modulus made of the primes up to 19 (asserted).
usage: tm24.py m24 MODULUS SEED SECONDS   (MODULUS = 805, 8855: with 23, laid by tref.make; 1015, 11165: with 29)"""
import sys, time
import numpy as np
from tref import MODE, N, SEED, SECONDS, rnd, F, T0, make, FOUR, PURE7
from cntref import analyse, union, crt, live_levels, factor
small = 1
for p, a in F.items():
    if p <= 19: small *= p ** a
n = 0; live_big = 0; top = 0; nonempty = 0
while time.time() - T0 < SECONDS:
    B, L, res, desc = make(rnd, list(PURE7))
    if 29 in F:
        t = rnd.random()
        if t < 0.4: r29 = rnd.sample(range(29), 24)
        elif t < 0.7:
            vals = rnd.sample(range(29), rnd.choice([1, 2, 3])); r29 = [rnd.choice(vals) for _ in range(24)]
        else: r29 = [rnd.randrange(29) for _ in range(24)]
        mods = list(res); B = [crt([res[q][j] for q in mods] + [r29[j]], mods + [29]) for j in range(24)]
    rs, live = analyse(B, N); big = union(list(rs.values()))
    B2 = [b % small for b in B]; rs2, live2 = analyse(B2, small); sm = union(list(rs2.values()))
    n += 1; top = max(top, len(big)); nonempty += bool(len(big))
    if any(live.get(q) for q in (23, 29)): live_big += 1
    assert len(big) == len(sm) and (big == sm).all(), ('M24 fails', sorted(B), N)
print('Remark M24, modulus %d reduced to %d, seed %d, %.0f s: %d multisets, %d of them with a live level of 23 (none can be live for 29), %d with N\' not empty, the largest |N\'| %d; asserted for each: N\'(B) is the same set of signings after the reduction' % (N, small, SEED, time.time() - T0, n, live_big, nonempty, top))
