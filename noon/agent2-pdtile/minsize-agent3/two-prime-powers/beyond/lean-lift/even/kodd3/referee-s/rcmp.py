"""Referee: numbers for the comparison of the two texts (S and U), by my own programs."""
from fractions import Fraction as Fr
from decimal import Decimal, getcontext, ROUND_CEILING, ROUND_FLOOR
getcontext().prec = 60
from rsys import n_exact
from rnum import kfam, f
import rsq
def dec(x, n, mode=ROUND_CEILING): return (Decimal(x.numerator) / Decimal(x.denominator)).quantize(Decimal(10) ** -n, rounding=mode)
# one element shared between 11 and 13 on {3,5,11,13}
A = {3: [0, 1], 5: [2, 3, 4, 5], 11: list(range(6, 16)), 13: [15] + list(range(16, 27))}
kf = kfam((3, 5, 11, 13)); n1 = n_exact(A, (3, 5, 11, 13))
print("{3,5,11,13}, one element shared between 11 and 13 (27 elements): N =", n1, "; K_fam - N =", kf - n1, "; = 5/2^23:", kf - n1 == Fr(5, 2 ** 23))
# U7: one element shared between 5 and 13 and one between 11 and 13; then one more shared between 3 and 13
A = {3: [0, 1], 5: [2, 3, 4, 5], 11: list(range(6, 16)), 13: [5, 15] + list(range(16, 26))}
n2 = n_exact(A, (3, 5, 11, 13))
A2 = {3: [0, 1], 5: [2, 3, 4, 5], 11: list(range(6, 16)), 13: [5, 15, 1] + list(range(16, 25))}
n3 = n_exact(A2, (3, 5, 11, 13))
print("U7's pair: N =", n2, "= %d/2^25" % (n2 * 2 ** 25), "; with one more element shared between 3 and 13: N =", n3, "= %d/2^25" % (n3 * 2 ** 25))
k23 = rsq.kfam([3, 5, 7, 11, 13, 17, 19, 23]); k29 = rsq.kfam([3, 5, 7, 11, 13, 17, 19, 23, 29])
print("K_fam(3..23) =", dec(k23, 22, ROUND_FLOOR), "; K_fam(3..29) =", dec(k29, 22, ROUND_FLOOR))
S7 = [5, 7, 11, 13, 17, 19, 23]; S8 = S7 + [29]
b23 = rsq.hi - rsq.SQ(S7) + k23; b29 = rsq.hi - rsq.SQ(S8) + k29
print("K_fam(3..23) + SQ - SQ(S_7) <", dec(b23, 24), " (text S's Theorem 6; text U's B_23 is printed as < 0.660887260980380652)")
print("K_fam(3..29) + SQ - SQ(S_8) <", dec(b29, 24), " (what S's form would give at 29, if its list were made; text U's B_29 is printed as < 0.660887260980341793)")
print("minus K_fam(3..61):", dec(b23 - rsq.K61, 20), dec(b29 - rsq.K61, 20))
