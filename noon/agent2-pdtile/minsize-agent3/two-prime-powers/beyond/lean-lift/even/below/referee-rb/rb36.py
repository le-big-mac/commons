# the row (12,12,12) of thirty-six elements with the Given numbers: what rule D changes (T24's (R0), (R2), (R4), (R4'))
from math import comb, isqrt
from fractions import Fraction
from rblib import *
nums = Nums()
s = (12, 12, 12)
E = Ecount(s)
p = ptab(s, nums)
a = sprime_bound(s, p, useD=False)
d = sprime_bound(s, p, useD=True)
Z12 = comb(12, 6)
O12 = Bv[12] - Z12
III = (Z12 + O12) ** 3 - Z12 ** 3
C36 = comb(36, 18)
# largest integer below 2^36/sqrt(36) = 2^36/6
allowed = (2 ** 36 - 1) // 6 - C36
print("E =", E, "; III outside F_0 by (R2) =", III, "; S' without D =", a, "; with D =", d)
print("C(36,18) =", C36, "; allowed outside F_0 (below 2^36/6) =", allowed)
restA = allowed - E - III - a
restD = allowed - E - III - d
print("room left for N'(B): without D %d (%.5f of C(36,18)); with D %d (%.5f of C(36,18))" % (restA, restA / C36, restD, restD / C36))
print("the plan's S0 number 0.0046355 * 2^36 = %.0f (%.5f of C(36,18)); NP at the share of 24 elements (30928/C(24,12) = %.5f)" % (0.0046355 * 2 ** 36, 0.0046355 * 2 ** 36 / C36, 30928 / comb(24, 12)))
assert E == 1258035376 and III == 463837528 and a == 535425536 and d == 212413504
