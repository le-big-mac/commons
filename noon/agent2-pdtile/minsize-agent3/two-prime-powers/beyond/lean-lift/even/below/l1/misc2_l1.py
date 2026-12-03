# misc2_l1.py : how much of W and of C(201) lies beyond the plain listing (kappa+ > 72), by the formula's weights.
from fractions import Fraction as Fr
from math import isqrt
from pat_l1 import tally_formula
tal, _ = tally_formula(lambda q, s: s + q - 1 <= 400)
w = {}
for (k, need), c in tal.items():
    if k <= 400:
        w[k] = w.get(k, 0) + c
S = 10 ** 40
def sqrt_up(x):
    return Fr(isqrt(x.numerator * x.denominator * S * S) + 1, x.denominator * S)
for K in (44, 60, 72):
    dW = sum(Fr(2 * c, 2 ** k) for k, c in w.items() if k > K)
    dC = sum(Fr(2 * c, 2 ** k) * 201 * (sqrt_up(Fr(202, 202 - (2 * k - 2))) - 1) for k, c in w.items() if K < k <= 100)
    print("beyond kappa+ = %d: W_400 - W_K = %.3e ; the terms K < k <= 100 of C(201) add %.3e" % (K, float(dW), float(dC)))
