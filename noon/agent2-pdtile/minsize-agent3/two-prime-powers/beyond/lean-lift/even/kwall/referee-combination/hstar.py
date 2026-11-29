# Referee: Lemma C's table h*(n) = max over the sizes (r0, r1, r2), at least two positive, of min over u of bb(n - r_u) c_(r_u),
# recomputed from W1's text (statement 3 and "The numbers" of Theorem 6's proof), and compared with c_(n-2)/2.
from fractions import Fraction as Fr
from math import comb
def c(n): return Fr(comb(n, n // 2), 2**n)
XBAR = {10: Fr(17, 256), 12: Fr(63, 1024), 14: Fr(289, 4096), 16: Fr(631, 8192),
        18: Fr(10659, 131072), 20: Fr(24421, 262144), 22: Fr(96611, 1048576),
        24: Fr(812941, 8388608), 26: Fr(3232973, 33554432), 28: Fr(12892379, 134217728),
        30: Fr(53795249, 536870912)}
SMALL = {0: Fr(1), 1: Fr(0), 2: Fr(1, 2), 3: Fr(1, 4), 4: Fr(3, 8), 5: Fr(1, 4), 6: Fr(11, 32), 7: Fr(7, 32), 8: Fr(39, 128),
         9: Fr(55, 256), 11: Fr(105, 512), 13: Fr(831, 4096)}
def bb(r, use6=True):
    if r in SMALL: return SMALL[r]
    if r % 2: return Fr(1, 4)
    if use6 and r in XBAR: return min(c(r) + XBAR[r], Fr(47, 128))
    return Fr(47, 128)
def hstar(n, use6=True):
    best = None
    for r0 in range(n, 0, -1):
        for r1 in range(min(r0, n - r0), 0, -1):
            r2 = n - r0 - r1
            if r2 > r1 or r2 < 0: continue
            v = min(bb(n - r, use6) * c(r) for r in (r0, r1, r2))
            if best is None or v > best[0]: best = (v, (r0, r1, r2))
    return best
last_eq = None; first_ne = None
for n in range(4, 102, 2):
    v, at = hstar(n)
    eq = (v == c(n - 2) / 2)
    le_c = v <= c(n)
    if n <= 50 or not le_c:
        print('n = %3d  h* = %.6f at %-12s c_(n-2)/2 = %.6f  equal: %-5s  h* <= c_n: %s  (c_n = %.6f)' % (
            n, float(v), at, float(c(n - 2) / 2), eq, le_c, float(c(n))))
    if eq and first_ne is None: last_eq = n
    if not eq and first_ne is None: first_ne = n
print('equal to c_(n-2)/2 for every even n from 4 to %s; first n where it is not: %s' % (last_eq, first_ne))
print('c_(n-2)/2 <= c_n for every even n from 4 to 240: %s' % all(c(n - 2) / 2 <= c(n) for n in range(4, 242, 2)))
print('without Theorem 6 (47/128 for every even r >= 10): equal for n =', [n for n in range(4, 48, 2) if hstar(n, False)[0] == c(n - 2) / 2])
print('c_r + xbar*(r) <= 47/128 for even 10 <= r <= 30: %s' % all(c(r) + XBAR[r] <= Fr(47, 128) for r in XBAR))
# decimals of W1's table rounded up
for n in sorted(XBAR):
    q = XBAR[n] * 10**6; k = q.numerator // q.denominator + (1 if q.denominator != 1 else 0)
    print('xbar*(%d) rounded up: 0.%06d' % (n, k), end=';  ')
print()
print('first even n with c_n/2 < 309/8192:', next(n for n in range(28, 400, 2) if c(n) / 2 < Fr(309, 8192)))
import math
kp = Fr(4,3)*(Fr(1,8)+Fr(39902865327162978427051055863697978602273137, 2177807148294006166165597487563316553318400000))
print('sqrt(2/pi) * 1.191097 = %.9f ;  sqrt(2/pi) * (1 + kappa_p) = %.9f' % (math.sqrt(2/math.pi)*1.191097, math.sqrt(2/math.pi)*(1+float(kp))))
# 2/pi < 0.63662 ; (0.9504/1.191097)^2 in exact fractions
lhs = Fr(9504, 10**4)**2 / Fr(1191097, 10**6)**2
print('(0.9504/1.191097)^2 = %.9f > 2/pi = %.9f : %s (pi > 3.14159 gives 2/pi < %.9f)' % (float(lhs), 2/math.pi, lhs > Fr(2*100000, 314159), 2/3.14159))
