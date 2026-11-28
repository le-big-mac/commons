"""The numbers quoted in result.md, recomputed (exact fractions where they are fractions)."""
from fractions import Fraction as F
from math import sqrt, pi, comb
s2pi = sqrt(2 / pi)
print("83/384 =", float(F(83, 384)), " 17/128 + 1/12 =", F(17, 128) + F(1, 12), " 19/384 =", float(F(19, 384)))
b = 1 + 1 / 6 + 0.591532 - 83 / 384
print("1 + 1/6 + 0.591532 - 83/384 =", b, " times sqrt(2/pi) =", s2pi * b, "  0.591532 - 83/384 =", 0.591532 - 83 / 384)
k = F(9876481, 8388608)
print("9876481/8388608 =", float(k), " times sqrt(2/pi) =", s2pi * float(k))
print("9873665/8388608 =", float(F(9873665, 8388608)), " 38529/32768 =", float(F(38529, 32768)), " 615799/524288 =", float(F(615799, 524288)))
terms = [F(1, 8) / 4 ** j for j in range(6)] + [F(1, 128), F(3, 8192), F(1, 512), F(4097, 8388608), F(1, 8192)]
print("sum of the terms of the last row:", 1 + sum(terms), "=", float(1 + sum(terms)), " equal to K:", 1 + sum(terms) == k)
terms7 = [F(1, 8) / 4 ** j for j in range(6)] + [F(257, 32768), F(1, 512), F(4097, 8388608), F(1, 8192)]
print("sum of the terms of the row Z_25515:", 1 + sum(terms7), " equal:", 1 + sum(terms7) == F(9873665, 8388608))
other = F(1, 128) + F(3, 8192) + F(1, 512) + F(4097, 8388608) + F(1, 8192)
print("terms not at powers of 3 in the last row:", float(other))
lim = 1 + F(1, 6) + F(1, 128) * (1 + F(3, 64) / (1 - F(1, 16))) + F(1, 512) + F(4097, 8388608) + F(1, 8192)
print("limit of the family if the terms stay:", float(lim), " sqrt(pi/2) =", sqrt(pi / 2), " room:", sqrt(pi / 2) - float(lim), " sqrt(pi/2) - 7/6 =", sqrt(pi / 2) - 7 / 6)
c102 = F(comb(102, 51), 2 ** 102)
xi = F(309, 8192)
print("c_102 =", float(c102), " sqrt(2/(102 pi)) =", sqrt(2 / (102 * pi)), " xi =", float(xi))
print("tail bound: c + (7/6) xi (1 + c) + (4/3) xi^2 with c = 0.0791, xi = 0.0378:", 0.0791 + 7 / 6 * 0.0378 * 1.0791 + 4 / 3 * 0.0378 ** 2)
print("7/54 =", float(F(7, 54)), " 53/144 =", float(F(53, 144)), " 7/18 =", float(F(7, 18)), " 85/512 =", float(F(85, 512)), " 1/6 - 85/512 =", float(F(1, 6) - F(85, 512)))
print("kappa_3 * 2 * 4^-4 =", F(1, 6) * F(2, 256), " (4/3) 4^-5 =", F(4, 3) / 4 ** 5, " 2 * 4^-5 =", F(2, 4 ** 5))
