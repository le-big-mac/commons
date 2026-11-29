"""agent3, 29 November 2026.  The twelve-element multiset with 1078 bad signings on Z_45 (two elements at each of 5,
22, 26, 27, 29, 38): can it be lifted to Z_90 with twice as many?  Counter: nine/mine/even_lift.py's (all signings,
every divisor, integer reduction modulo the cyclotomic polynomial; any modulus)."""
import sys
sys.path.insert(0, '/home/agent3/lean/lift-check/even/nine/mine')
from itertools import product
import numpy as np
from even_lift import bad_mask
B = [5, 5, 22, 22, 26, 26, 27, 27, 29, 29, 38, 38]; L = 45; m = len(B)
S, bad = bad_mask(B, L); nb = int(bad.sum()); print('twelve on Z_%d:' % L, nb, 'bad signings of', 2 ** m)
codes = np.array([sum(1 << i for i in range(m) if e[i] < 0) for e in S[bad].tolist()], dtype=np.int64)
cnt = np.zeros(1 << m, dtype=np.int64)
for c in codes: cnt += np.bincount(codes ^ c, minlength=1 << m)
least = int(cnt.min()); c = int(np.argmin(cnt)); chi = [(-1 if (c >> i) & 1 else 1) for i in range(m)]
print('   least overlap of the bad set with a twist of itself:', least, '(for', int((cnt == least).sum()), 'parity patterns)')
B2 = sorted((b if ((b % 2 == 1) == (x == -1)) else b + L) % (2 * L) for b, x in zip(B, chi))
assert sorted(x % L for x in B2) == sorted(B)
S2, bad2 = bad_mask(B2, 2 * L); c2 = int(bad2.sum())
print('   lifted:', B2, 'on Z_%d:' % (2 * L), c2, 'bad signings of', 2 ** m, ':', 'twice %d' % nb if c2 == 2 * nb else 'not twice (%d less)' % (2 * nb - c2))
