import sys, random
sys.path.insert(0, 'abcd')
from fractions import Fraction as Fr
from decimal import Decimal, getcontext
getcontext().prec = 30
# 1. exact decimals of xbar*(26), (28), (30)
for n, f in ((26, Fr(3232973, 33554432)), (28, Fr(12892379, 134217728)), (30, Fr(53795249, 536870912))):
    print('xbar*(%d) = %s = %s' % (n, f, Decimal(f.numerator) / Decimal(f.denominator)))
# 2. cross-check of my half-signing count against the fork's all-signings library
import numpy as np, dlib, t6
rng = random.Random(77)
nchk = 0
for M in (45, 105, 225, 135, 75):
    mod = dlib.Mod(M)
    for n in (6, 8, 10, 11):
        Bs = [[rng.randrange(M) if rng.random() < .5 else rng.choice([0, 3, 5, 9, 15, 25, 45]) % M for _ in range(n)] for _ in range(40)]
        out = dlib.analyse(np.array(Bs), mod)
        for k, B in enumerate(Bs):
            fl, sigma = t6.flats(M, B, rng)
            anyf = np.zeros(2 ** (n - 1), bool)
            for d in fl: anyf |= fl[d]
            assert 2 * int((anyf & (sigma != 0)).sum()) == int(out['xbar'][k]), (M, B)
            assert 2 * int(anyf.sum()) == int(out['bad'][k]), (M, B)
            for d in fl: assert 2 * int(fl[d].sum()) == int(out['flat'][d][k].sum()), (M, B, d)
            nchk += 1
print('cross-check of the two counting programs: %d multisets, equal at every divisor' % nchk)
