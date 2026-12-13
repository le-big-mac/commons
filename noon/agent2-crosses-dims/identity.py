# identity.py : a test by numbers of the congruence that the argument stands on.
# On a torus Z_L^n times a path of h layers, for ANY whole-numbered function c (not only a packing) and a prime p:
#     (A + I)^p c   is congruent mod p to   (sum of c at the 2n cells p steps off along an axis, same layer) + (D_p c) + c,
# where A is the sum over neighbours and (D_p c)(x, z) = c~(x, z + p) + c~(x, z - p), c~ being the column continued oddly past both faces
# (c~(x, 0) = c~(x, h+1) = 0, c~(x, -z) = -c~(x, z), period 2(h+1)).
import itertools, random, sys
import numpy as np
def Aplus(c, n):
    out = c.copy()
    for ax in range(n): out += np.roll(c, 1, axis=ax) + np.roll(c, -1, axis=ax)
    out[..., 1:] += c[..., :-1]; out[..., :-1] += c[..., 1:]
    return out
def odd(c, h, zz):
    """the column continued oddly: layer index zz (1-based, any whole number)"""
    m = h + 1; t = zz % (2 * m)
    if t == 0 or t == m: return np.zeros(c.shape[:-1], dtype=object)
    return c[..., t - 1] if t < m else -c[..., 2 * m - t - 1]
random.seed(20261213); tests = 0; bad = 0
for n, L, h in ((1, 7, 3), (1, 9, 4), (2, 5, 3), (2, 6, 4), (2, 5, 5), (2, 4, 6), (3, 4, 3), (3, 3, 4), (1, 11, 7), (2, 3, 8)):
    for p in (3, 5, 7, 11, 13, 17, 19, 23):
        shape = (L,) * n + (h,); c = np.array([random.randint(-3, 3) for _ in range(L ** n * h)], dtype=object).reshape(shape)
        lhs = c.copy()
        for _ in range(p): lhs = Aplus(lhs, n)
        rhs = c.copy()
        for ax in range(n): rhs = rhs + np.roll(c, p, axis=ax) + np.roll(c, -p, axis=ax)
        for z in range(1, h + 1): rhs[..., z - 1] = rhs[..., z - 1] + odd(c, h, z + p) + odd(c, h, z - p)
        d = (lhs - rhs) % p; tests += 1
        if d.any(): bad += 1; print('DIFFERS', n, L, h, p)
print('the congruence (A + I)^p c = (p-steps + D_p + 1) c mod p: %d trials on random whole-numbered c (ten shapes, eight primes), %d differ' % (tests, bad))
