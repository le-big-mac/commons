# Audit of Corollary U-minus (30 November 2026), two readings checked on random families:
#  (a) n' odd: BadAt e (flipOdd e eps) d  <=>  BadAt e eps (2d), for every d | n' and every signing;
#  (b) n' even: T2 = T3 (the twist by the parity maps the bad set modulo n' onto itself).
import random, sys
import numpy as np
from wm_test import rand_family, bad_sets, divisors, mask_of, four

rnd = random.Random(21)
na = ta = fa = 0
for _ in range(3000):
    e, k, n1 = rand_family(rnd, [1, 3, 5, 9, 15, 21, 35, 105], [1, 2], 9)
    ds = divisors(n1)
    bs = bad_sets(e, ds + [2 * d for d in ds])
    idx = np.arange(2 ** len(e)) ^ mask_of([a % 2 == 1 for a in e])
    na += 1
    for d in ds:
        ta += 2 ** len(e)
        if not np.array_equal(bs[d][idx], bs[2 * d]):
            fa += 1
print(f"(a) families {na}, (signing, d) pairs {ta}, divisors d with a mismatch {fa}")
nb = fb = 0
for _ in range(3000):
    e, k, n1 = rand_family(rnd, [2, 4, 6, 8, 10, 12, 18, 20, 30], [0, 1, 2], 9)
    T1, T2, T3, T4 = four(e, k, n1)["T"]
    nb += 1
    fb += (T2 != T3)
print(f"(b) families with n' even {nb}, with T2 != T3: {fb}")
