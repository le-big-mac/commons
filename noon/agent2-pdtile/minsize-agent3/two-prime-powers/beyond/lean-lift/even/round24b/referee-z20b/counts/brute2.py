# brute2.py -- the counts copy.  A second criterion for "bad at d": floating roots of unity, every signing (two halves, every
# pair of half sums added), |sum| < 1e-8; held against the exact sets of zc20.bad_at at every divisor of the modulus.
# usage: brute2.py FILE     (FILE holds (n, [b1, ..., bm]))
import sys
import numpy as np
from zc20 import bad_at, divisors
n, C = eval(open(sys.argv[1]).read()); m = len(C); hA = m // 2
def half(vals):
    S = np.zeros(1, dtype=np.complex128)
    for v in vals: S = np.concatenate([S - v, S + v])
    return S
same = True; tot = 0
for d in divisors(n):
    z = [np.exp(2j * np.pi * ((b % d) / d)) for b in C]
    A = half(z[:hA]); B = half(z[hA:])
    bad = np.zeros(len(A) * len(B), dtype=bool)
    for k in range(len(B)):
        bad[k * len(A):(k + 1) * len(A)] = np.abs(A + B[k]) < 1e-8
    ex = bad_at(C, d, hA)
    eq = bool(np.array_equal(bad, ex)); same = same and eq; tot += int(bad.sum())
    if not eq: print('divisor %d: DIFFERENT (%d by floats, %d exact)' % (d, int(bad.sum()), int(ex.sum())))
print('Z_%d, %d elements, %d divisors: the sets "bad at d" by floating roots equal the exact sets at every divisor: %s (sum of their sizes %d)' % (n, m, len(divisors(n)), same, tot))
