"""R1084: count2.py with half the rows (a signing and its negative are bad together), for the larger modulus Z_93555.
A second exact count of a multiset of eleven pairs of equal elements, by my own criterion (r1084lib.py's:
Phi_d divides the signed sum exactly if its product with the x^(d/p) - 1 vanishes modulo x^d - 1), with no routine of
exactn.py.  A signing of a pair gives it the weight +2, -2, or 0 in two ways; so the signed sums run over the rows
t in {-1, 0, 1}^11 with multiplicity 2^(number of zeros), 177147 rows for 4194304 signings.
usage: count2.py n:b1,...,b11 [n:...]"""
import sys, itertools, time
import numpy as np
import r1084lib as L

for arg in sys.argv[1:]:
    n, bs = arg.split(':'); n = int(n); P = [int(x) for x in bs.split(',')]; K = len(P); t0 = time.time()
    rows = np.array([t for t in itertools.product((-1, 0, 1), repeat=K) if not any(t) or next(x for x in t if x) == 1], dtype=np.int16)    # a row and its negative are bad together: half the rows, the weight doubled (not for the row 0)
    wt = (2 ** (rows == 0).sum(axis=1)).astype(np.int64) * np.where(rows.any(axis=1), 2, 1)
    assert int(wt.sum()) == 1 << (2 * K)
    bad = np.zeros(len(rows), dtype=bool); first = {}
    for d in L.divisors(n):
        primes = list(L.factor(d)); SL = max(256, (1 << 24) // d)
        bd = np.zeros(len(rows), dtype=bool)
        for s in range(0, len(rows), SL):
            T = rows[s:s + SL]
            C = np.zeros((len(T), d), dtype=np.int16)
            for i, b in enumerate(P): C[:, b % d] += 2 * T[:, i]
            for p in primes: C = np.roll(C, d // p, axis=1) - C
            bd[s:s + SL] = ~C.any(axis=1)
        new = int(wt[bd & ~bad].sum())
        if new: first[d] = new
        bad |= bd
    print('Z_%d, pairs %s: %d bad signings of %d (second count, my criterion); first bad at: %s; %d s' % (n, P, int(wt[bad].sum()), 1 << (2 * K), ', '.join('%d: %d' % kv for kv in sorted(first.items())), time.time() - t0), flush=True)
