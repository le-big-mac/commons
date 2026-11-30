"""R16a: the brief's multiset of twenty elements recounted from the definition by a program that shares no code with lib18.py:
the rows x^b modulo the cyclotomic polynomial of d come from the brief's sixteen/recount16.py (function `reduced`: integer
division of x^d - 1), and for every divisor d and every signing (first sign +, in slices of 16384) the whole signed sum of
those integer vectors is formed; a signing is bad at d when it is the zero vector.  No screen by a random functional."""
import sys, time
import numpy as np
from collections import Counter
sys.path.insert(0, '/home/agent3/lean/lift-check/even/sixteen')
import recount16
B = [36, 36, 59, 59, 60, 60, 94, 94, 357, 357, 993, 993, 1836, 1836, 1965, 1965, 2232, 2232, 2598, 2598]; n = 2835
m = len(B); N = 1 << (m - 1); first = np.zeros(N, dtype=np.int64); t0 = time.time(); CH = 16384
ar = np.arange(m - 1)[None, :]
for d in recount16.divisors(n):
    R = recount16.reduced(d)[np.array(B) % d].astype(np.int64)
    for s in range(0, N, CH):
        idx = np.arange(s, min(N, s + CH), dtype=np.int64)
        A = np.ones((len(idx), m), dtype=np.int64); A[:, 1:] = 1 - 2 * ((idx[:, None] >> ar) & 1)
        bad = ~np.any(A @ R != 0, axis=1)
        w = first[s:s + CH]; w[(w == 0) & bad] = d
tot = 2 * int((first > 0).sum()); byd = Counter(first[first > 0].tolist())
print('recount20: Z_%d %s: %d bad signings of %d; %d of sum 0; %d outside sum 0; by the least divisor: %s; %.0f seconds' % (n, B, tot, 2 ** m, 2 * byd[1], tot - 2 * byd[1], {d: 2 * c for d, c in sorted(byd.items())}, time.time() - t0))
