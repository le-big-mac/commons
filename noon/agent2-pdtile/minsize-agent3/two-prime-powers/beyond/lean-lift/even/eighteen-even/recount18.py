"""agent3, 30 November 2026.  My own recount of the best multisets known for four first splits of eighteen elements (two for the first split (6,6,6)), from
the definition: all 262144 signings, every divisor of the modulus, integer reduction modulo the cyclotomic polynomial
(nine/mine/eng.py's redmat), in slices; with the number of signings by the LEAST divisor at which each is bad.
usage: recount18.py"""
import sys, time
sys.path.insert(0, '/home/agent3/lean/lift-check/even/nine/mine')
import numpy as np
from eng import redmat, divisors
SETS = [('(6,6,6): the brief\'s, from my search of 29 November (section 33\'s count; the picture\'s marking)', [558, 558, 646, 646, 1355, 1355, 1463, 1463, 1555, 1555, 1599, 1599, 1924, 1924, 2037, 2037, 2381, 2381], 2835, 57604),
        ('(6,6,6): the best of the search of the eighteen-element text\'s author', [81, 81, 353, 353, 650, 650, 730, 730, 901, 901, 1757, 1757, 1869, 1869, 1947, 1947, 2773, 2773], 2835, 57604),
        ('(14,2,2): the eighteen-element text\'s family', [244, 244, 252, 252, 651, 651, 1215, 1215, 1647, 1647, 1755, 1755, 1784, 1784, 2598, 2598, 2691, 2691], 2835, 57594),
        ('(10,4,4): the eighteen-element text\'s third referee\'s', [66, 66, 443, 443, 928, 928, 1170, 1170, 1272, 1272, 1560, 1560, 1738, 1738, 2184, 2184, 2468, 2468], 2835, 57558),
        ('(8,6,4): built by the second referee of the text on that row', [1701, 1701, 3402, 3402, 2703, 2703, 3354, 3354, 1675, 1675, 955, 955, 235, 235, 3890, 3890, 1595, 1595], 4725, 57528)]
M = 18; N = 1 << M; idx = np.arange(N, dtype=np.int64)
SG = 1 - 2 * ((idx[:, None] >> np.arange(M)[None, :]) & 1)
for label, B, n, want in SETS:
    t0 = time.time(); first = np.zeros(N, dtype=np.int64)          # the least divisor at which bad; 0 = good
    for d in sorted(divisors(n), reverse=True):
        R = redmat(d); Mx = np.array([R[b % d] for b in B], dtype=np.int64)
        for i in range(0, N, 8192):
            bd = ~np.any(SG[i:i + 8192] @ Mx, axis=1); first[i:i + 8192][bd] = d
    nb = int((first > 0).sum()); vals, num = np.unique(first[first > 0], return_counts=True)
    split = sorted((sum(1 for b in B if b % 3 == r) for r in range(3)), reverse=True)
    print('%s: %s on Z_%d: %d bad signings of %d (%s: %d); classes modulo 3: %s; by the least divisor: %s; %d s'
          % (label, sorted(B), n, nb, N, 'as said' if nb == want else 'SAID', want, split, ', '.join('%d: %d' % (int(v), int(c)) for v, c in zip(vals, num)), time.time() - t0), flush=True)
