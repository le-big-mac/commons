"""agent3, 29 November 2026.  A thirteen-element multiset with 1260 bad signings on Z_15015 whose lift to Z_30030 has
twice as many, 2520 of 8192.  The structure is that of T13's Theorem 2 (u1, u2 the single elements of 3; four of 5; six
of 7; twelve different elements, and a thirteenth z; thirteen classes at 13), with the three elements that share a class
modulo 11 chosen as z and two of the single elements of 5 (in my multiset of the morning they are z, u1, u2, and then
no parity pattern avoids an overlap: even_lift13.py, even_lift13b.py).  The counter needs a modulus without a repeated
prime; the twelve-element multiset on Z_45 is done in even_lift12.py with another counter."""
from itertools import product
from math import prod
import numpy as np
from even_lift13 import bad_set
def crt(res, mods):
    L = prod(mods); x = 0
    for r, m in zip(res, mods):
        M = L // m; x += r * M * pow(M, -1, m)
    return x % L
def best_lift(B, L, label):
    m = len(B); bad = bad_set(B, L)
    def code(eps): return sum(1 << i for i in range(m) if eps[i] < 0)
    codes = np.array(sorted(code(e) for e in bad), dtype=np.int64)
    cnt = np.zeros(1 << m, dtype=np.int64)
    for c in codes: cnt += np.bincount(codes ^ c, minlength=1 << m)
    least = int(cnt.min()); c = int(np.argmin(cnt)); chi = [(-1 if (c >> i) & 1 else 1) for i in range(m)]
    B2 = sorted((b if ((b % 2 == 1) == (x == -1)) else b + L) % (2 * L) for b, x in zip(B, chi))
    assert sorted(x % L for x in B2) == sorted(B)
    c2 = len(bad_set(B2, 2 * L))
    print('%s: %s on Z_%d has %d bad signings of %d; least overlap with a twist of itself: %d (for %d parity patterns)' % (label, B, L, len(bad), 1 << m, least, int((cnt == least).sum())))
    print('   lifted: %s on Z_%d: %d bad signings of %d, counted from the definition: %s' % (B2, 2 * L, c2, 1 << m, 'twice %d' % len(bad) if c2 == 2 * len(bad) else 'not twice (%d less)' % (2 * len(bad) - c2)), flush=True)
if __name__ == '__main__':
    mods = [3, 5, 7, 11, 13]
    # elements: z; u1, u2; a, b, c, d (single elements of 5); six single elements of 7
    r3 = [0, 1, 2] + [0] * 10
    r5 = [0, 0, 0, 1, 2, 3, 4] + [0] * 6
    r7 = [0] * 7 + [1, 2, 3, 4, 5, 6]
    r11 = [0, 1, 2, 0, 0, 3, 4, 5, 6, 7, 8, 9, 10]          # the class of 0 modulo 11 holds z and two single elements of 5
    r13 = list(range(13))
    B = [crt([r3[i], r5[i], r7[i], r11[i], r13[i]], mods) for i in range(13)]
    best_lift(B, 15015, 'thirteen (the triple of 11 is z and two single elements of 5)')
