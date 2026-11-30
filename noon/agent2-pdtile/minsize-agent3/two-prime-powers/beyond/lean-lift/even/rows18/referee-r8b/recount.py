# Referee: a multiset counted by four programs:
#  (1) my exact counter plib (integer vectors modulo Phi_d, power basis);
#  (2) a second counter of my own with other arithmetic: complex floating point, |sum| < 1e-7 (no exact step);
#  (3) T18's counter lib18.count and (4) the counter of T18's third referee rcount.Counter, both copied unchanged.
import sys, cmath
import numpy as np
import plib
import lib18_t18_copy as lib18
import rcount_t18c_copy as rcount


def float_count(B, n):
    m = len(B)
    h = m // 2
    bad = np.zeros(1 << m, dtype=bool)
    for d in plib.divisors(n):
        w = np.array([cmath.exp(2j * cmath.pi * (b % d) / d) for b in B])
        A = np.zeros(1, dtype=np.complex128)
        for x in w[:h]:
            A = np.concatenate([A + x, A - x])
        Bv = np.zeros(1, dtype=np.complex128)
        for x in w[h:]:
            Bv = np.concatenate([Bv + x, Bv - x])
        tot = (Bv[:, None] + A[None, :]).ravel()
        bad |= np.abs(tot) < 1e-7
    return int(bad.sum())


def exact_count(B, n):
    bad = np.zeros(1 << len(B), dtype=bool)
    for d in plib.divisors(n):
        bad |= plib.bad_at(B, n, d)
    return int(bad.sum())


for line in open(sys.argv[1]):
    line = line.split('#')[0].strip()
    if not line:
        continue
    n, bs = line.split(':')
    n = int(n)
    B = [int(x) for x in bs.split(',')]
    a = exact_count(B, n)
    b = float_count(B, n)
    c = lib18.count(B, n)
    d = rcount.Counter(n).count(B)
    print('Z_%d %s: bad signings: my exact counter %d; my floating counter %d; T18\'s counter %d; the counter of T18\'s third referee %d; %s'
          % (n, B, a, b, c, d, 'ALL FOUR EQUAL' if a == b == c == d else 'DIFFERENT'), flush=True)
