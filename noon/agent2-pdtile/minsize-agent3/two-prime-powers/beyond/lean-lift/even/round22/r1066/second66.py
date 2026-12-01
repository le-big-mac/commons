"""R1066: a second count, by another method, of the bad signings of a multiset of eleven PAIRS of equal elements.
A pair with signs (+,+), (-,-) weighs +2, -2 and with opposite signs 0 (two ways): the signings are the vectors
t in {-1,0,1}^11 with multiplicity 2^(number of zeros).  t is bad at d if sum_i t_i zeta^(b_i) = 0 for a primitive d-th
root zeta; here this is tested in complex floating point at THREE primitive d-th roots (exponents 1, 2 and the least
unit above d/3), with the tolerance 1e-7: not exact arithmetic (the other counter is), another method.
usage: second66.py n:b1,...,b11 [...]"""
import sys, itertools
from math import gcd
import numpy as np
def divisors(n): return [d for d in range(1, n + 1) if n % d == 0] if n < 10 ** 6 else None
T = np.array(list(itertools.product((-1, 0, 1), repeat=11)), dtype=np.int8)
W = (2 ** (T == 0).sum(axis=1)).astype(np.int64)
assert int(W.sum()) == 1 << 22
for a in sys.argv[1:]:
    n, bs = a.split(':'); n = int(n); P = [int(x) for x in bs.split(',')]; assert len(P) == 11
    bad = np.zeros(len(T), bool); first = {}
    for d in divisors(n):
        units = [u for u in range(1, d + 1) if gcd(u, d) == 1]
        us = sorted(set([units[0], units[min(1, len(units) - 1)], next(u for u in units if u >= d / 3)]))
        ok = np.ones(len(T), bool)
        for u in us:
            z = np.exp(2j * np.pi * u * (np.array(P) % d) / d)
            ok &= np.abs(T.astype(np.float64) @ z) < 1e-7
        new = ok & ~bad
        if new.any(): first[d] = int(W[new].sum())
        bad |= ok
    print('Z_%d, pairs at %s: %d bad signings of %d; %d of sum 0; outside sum 0: %d' % (n, P, int(W[bad].sum()), 1 << 22, first.get(1, 0), int(W[bad].sum()) - first.get(1, 0)))
    print('   first bad at (in the order of the divisors): %s' % ', '.join('%d: %d' % kv for kv in sorted(first.items())))
