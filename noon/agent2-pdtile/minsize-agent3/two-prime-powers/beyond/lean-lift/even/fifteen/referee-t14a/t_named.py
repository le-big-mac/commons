# The counter against the definition in floating point, and the named multisets of the text.
import sys, cmath, math
import numpy as np
sys.path.insert(0, '/home/agent3/lean/lift-check/even/fifteen/referee-t14a')
import rlib

def count_float(B, n, only_prime_to_3=False, outside0=False):
    """from the definition: every n-th root of unity, floating point"""
    m = len(B)
    S = rlib.signs(m)
    bad = np.zeros(S.shape[0], dtype=bool)
    for k in range(n):
        d = n // math.gcd(n, k)        # order of the root
        if only_prime_to_3 and d % 3 == 0:
            continue
        z = np.array([cmath.exp(2j * cmath.pi * k * b / n) for b in B])
        bad |= np.abs(S @ z) < 1e-7
    if outside0:
        bad &= S.sum(axis=1) != 0
    return 2 * int(bad.sum())

def count_exact(B, n):
    S = rlib.signs(len(B))
    bad = np.zeros(S.shape[0], dtype=bool)
    for d in rlib.divisors(n):
        bad |= rlib.badmask_plain(B, d)
    return 2 * int(bad.sum())

named = [
    ([9, 12, 18, 36, 45, 54, 55, 55, 60, 66, 87, 108, 110, 110], 135),
    ([19, 19, 28, 28, 51, 51, 56, 56, 112, 112, 115, 115, 118, 118], 135),
    ([97, 97, 127, 127, 298, 298, 469, 469, 481, 481, 500, 500, 870, 870], 945),
]
for B, n in named:
    print(n, B, 'bad signings: exact', count_exact(B, n), 'floating point', count_float(B, n),
          '; outside sum 0 and bad at a divisor prime to 3 (floating point):', count_float(B, n, True, True))
np14 = [
    ([2, 4, 7, 15, 15, 19, 19, 20, 23, 25, 28, 31, 31, 34], 35),
    ([1, 25, 52, 74, 83, 100, 122, 128, 133, 139, 148, 152, 152, 161], 175),
    ([6, 6, 89, 114, 129, 162, 175, 186, 218, 231, 234, 240, 242, 243], 245),
    ([0, 0, 0, 2, 9, 12, 14, 16, 18, 21, 23, 35, 44, 44], 55),
    ([34, 106, 108, 142, 166, 212, 231, 231, 232, 269, 277, 320, 328, 340], 385),
]
for B, n in np14:
    tot, fails, info = rlib.check14(B, n)
    S = rlib.signs(14)
    same = all((rlib.badmask(B, d) == rlib.badmask_plain(B, d)).all() for d in rlib.divisors(n))
    print(n, B, "N' by check14:", tot, "; by the definition in floating point:", count_float(B, n, True, True),
          '; prefiltered masks equal plain masks:', same, '; failures:', fails, '; parts:', {k: info[k] for k in ('n5', 'n7c', 'n7x', 'n11', 'st5', 'st7x')})
