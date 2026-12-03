"""The arithmetic of section 51 (exact fractions and integers), and the worst shares on every Z_n for m <= 24 from the
exact values on the page of statements, times sqrt(m)."""
from fractions import Fraction as F
from math import isqrt, comb
print('2 * 0.997356 =', F(997356, 10**6) * 2, '=', float(F(997356, 10**6) * 2), '| equals 1.994712:', F(997356, 10**6) * 2 == F(1994712, 10**6))
# 2/sqrt(m) >= 1 iff 4 >= m ; 1.994712/sqrt(m) < 1 iff 1.994712^2 < m
for m in range(1, 8):
    print('m =', m, '| 2/sqrt(m) >= 1:', 4 >= m, '| 2/sqrt(m) > 1:', 4 > m, '| 1.994712/sqrt(m) < 1:', F(1994712, 10**6) ** 2 < m,
          '| most bad signings allowed by "share < 2/sqrt(m)":', min(2 ** m, (lambda t: t if t * t * m < 4 * 4 ** m else t - 1)(isqrt(4 * 4 ** m // m))), 'of', 2 ** m)
# exact beta(m), m = 2..24, as the page of statements has them (numerators over 2^m)
beta = {2: F(1, 2), 3: F(1, 4), 4: F(3, 8), 5: F(1, 4), 6: F(11, 32), 7: F(7, 32), 8: F(39, 128), 9: F(3, 16), 10: F(73, 256), 11: F(43, 256),
        12: F(539, 2048), 13: F(315, 2048), 14: F(2023, 8192), 15: F(2327, 16384), 16: F(7609, 32768), 17: F(8697, 65536),
        18: F(14401, 65536), 19: F(32763, 262144), 20: F(109595, 524288), 21: F(124231, 1048576), 22: F(418465, 2097152),
        23: F(236775, 2097152), 24: F(1603055, 8388608)}
print('m, beta(m)*sqrt(m), worst share on all Z_n by the page, that share*sqrt(m), below 2/sqrt(m)?')
for m, b in beta.items():
    w = 2 * b if m != 23 else 1 - F(405901, 524288)
    ok = (w * w * m < 4)
    print(m, '%.5f' % (float(b) * m ** 0.5), w, '%.5f' % (float(w) * m ** 0.5), ok)
print('all beta(m)^2*m < 1 for these m:', all(b * b * m < 1 for m, b in beta.items()))
print('1 - 2beta(18..24):', {m: 1 - 2 * beta[m] for m in (18, 19, 20, 21, 22, 24)})
for m in (100, 10000, 101, 10001):
    print('m =', m, '| 1 - 2/sqrt(m) = %.5f' % (1 - 2 / m ** 0.5), '| 1 - 3.12/sqrt(m) = %.5f' % (1 - 3.12 / m ** 0.5), '| 1 - 1.994712/sqrt(m) = %.5f' % (1 - 1.994712 / m ** 0.5))
# against section 17's general bounds: 1 - 2/sqrt(m) > 17/64 for even m >= 10 ? and > 1/4 at m = 6, 8 ?
print('1 - 2/sqrt(m) > 17/64 at even m from 10 on (checked to 60):', all((F(47, 64)) ** 2 * m > 4 for m in range(10, 61, 2)))
print('1 - 2/sqrt(m) > 1/4 at m = 6, 8:', [(F(3, 4)) ** 2 * m > 4 for m in (6, 8)])
# Z_2 with a copies of 0 and b copies of 1, a and b odd: share exactly 2*c_m (all signings, integers)
from itertools import product
for a, b in ((1, 1), (1, 3), (3, 3), (1, 5), (3, 5), (5, 5), (3, 7)):
    m = a + b; bad = 0
    for s in product((1, -1), repeat=m):
        s0 = sum(s[:a]); s1 = sum(s[a:])
        bad += (s0 + s1 == 0) or (s0 - s1 == 0)
    print('Z_2, %d zeros and %d ones: bad %d of %d; 2*C(m, m/2) = %d; share*sqrt(m) = %.4f' % (a, b, bad, 2 ** m, 2 * comb(m, m // 2), bad / 2 ** m * m ** 0.5))
