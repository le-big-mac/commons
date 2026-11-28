# Referee: spot-checks of numbers of the author's search (its section 7) with my evaluator, all signings.
from ref import *
from big import K_big
print("(OO) on Z_315, [15, 28, 47, 76, 90, 160, 179, 255, 275]: (K_same, K_other) =", K([15, 28, 47, 76, 90, 160, 179, 255, 275], 315), " text: K_other 31/64")
print("(S1n) on Z_105, [15, 48, 59, 61, 67, 100]:", K([15, 48, 59, 61, 67, 100], 105), " text: 17/32")
print("(OO) on Z_105, [3, 15, 29, 30, 30, 31, 45, 85, 85, 92, 95]:", K([3, 15, 29, 30, 30, 31, 45, 85, 85, 92, 95], 105), " text: 7/16")
print("(S11) on Z_15, [1, 2, 3, 9]:", K([1, 2, 3, 9], 15), " text: 5/8 with four elements")
# Z_75, class sums climb: 'four full classes', b1 = 25, b2 = 50 (both 0 mod 25), all twenty multiples of 3 prime to 5
D = [25, 50] + [3*j for j in range(1, 25) if j % 5]
r = K_big(D, 75)
print("Z_75, 22 elements, b1 = 25, b2 = 50 and the twenty multiples of 3 prime to 5, all 2^22 signings:", r, " text (class sums): 545545/1048576")
# one full class: c1 = c2 = 20 (mod 25), multiples of 3 at [1, 6, 7, 8, 9, 11, 16, 21] by the 0/1 vector of z75_climb_51.out
m = (0, 1, 0, 0, 0, 0, 1, 1, 1, 1, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0)
import itertools
def el(three, c):  # the residue modulo 75 that is = three mod 3 and = c mod 25
    return next(x for x in range(75) if x % 3 == three and x % 25 == c)
for label, conv in (("residue j mod 25", lambda j: el(0, j)), ("the element 3j", lambda j: (3*j) % 75)):
    D = [el(1, 20), el(2, 20)] + [conv(j) for j in range(25) for _ in range(m[j])]
    print("Z_75, one full class, 10 elements, reading the vector as", label, ":", K(D, 75), " text: 37/64")
