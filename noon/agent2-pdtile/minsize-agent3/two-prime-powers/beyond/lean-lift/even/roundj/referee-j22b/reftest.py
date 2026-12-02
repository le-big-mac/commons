# Test of refcount.py against the definition evaluated in floating point (complex numbers), on small multisets:
# for every divisor d and every signing, |sum eps_b exp(2 pi i b/d)| < 1e-9  <=>  refcount.bad_at says bad at d.
# Also: prod_{e | d} Phi_e = x^d - 1 for the divisors of several moduli.
import sys, random, cmath
import numpy as np
import refcount as rc

rng = random.Random(20261202)

# (1) the cyclotomic polynomials multiply to x^d - 1
nchk = 0
for n in [1, 3, 9, 15, 21, 27, 45, 63, 105, 135, 225, 315, 385, 945, 1155, 3465, 2835]:
    prod = np.array([1], dtype=object)
    for e in rc.all_divisors(n):
        prod = np.convolve(prod, rc.cyclotomic(e).astype(object))
    want = np.zeros(n + 1, dtype=object)
    want[0] = -1
    want[n] = 1
    assert len(prod) == n + 1 and all(int(a) == int(b) for a, b in zip(prod, want)), n
    nchk += 1
print("products of cyclotomic polynomials equal to x^n - 1: %d moduli checked" % nchk)

# (2) the counter against floating point
ncase = 0
nsign = 0
ndiff = 0
moduli = [3, 5, 9, 15, 21, 25, 27, 35, 45, 49, 63, 75, 81, 105, 135, 147, 165, 189, 225, 231, 315, 385, 405, 945]
for n in moduli:
    for trial in range(10):
        m = rng.choice([2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])
        kind = rng.randrange(3)
        if kind == 0:
            B = [rng.randrange(n) for _ in range(m)]
        elif kind == 1:
            half = [rng.randrange(n) for _ in range((m + 1) // 2)]
            B = (half + half)[:m]
        else:
            # few classes: a subgroup coset structure
            ds = [d for d in rc.all_divisors(n) if d > 1]
            d = rng.choice(ds)
            B = [(rng.randrange(3) + (n // d) * rng.randrange(d)) % n for _ in range(m)]
        h = m // 2
        S = np.concatenate([np.repeat(rc.sign_table(h)[None, :, :], 1 << (m - h), axis=0).reshape(-1, h),
                            np.repeat(rc.sign_table(m - h), 1 << h, axis=0)], axis=1)   # index i1 + (i2 << h)
        for d in rc.all_divisors(n):
            mine = rc.bad_at(B, d)
            z = np.array([cmath.exp(2j * cmath.pi * (b % d) / d) for b in B])
            val = np.abs(S @ z)
            fl = val < 1e-9
            amb = ((val > 1e-9) & (val < 1e-6)).sum()
            assert amb == 0
            nsign += len(mine)
            if not (mine == fl).all():
                ndiff += 1
                print("DIFFERENCE", n, d, B)
        ncase += 1
print("multisets: %d on %d moduli; signings times divisors tested: %d; differences: %d" % (ncase, len(moduli), nsign, ndiff))
assert ndiff == 0
