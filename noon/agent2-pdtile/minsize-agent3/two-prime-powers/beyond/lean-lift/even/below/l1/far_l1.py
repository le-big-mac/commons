# far_l1.py : U(r)/M(r) "by the weights" at sizes beyond the exact runs, in exact fractions, and the bounds there.
# For odd r >= 801 every pattern with kappa+ <= 400 has need <= 2*400 - 3 <= r and r - 2k + 2 >= 1, so
#     u400(r) := sum_{k<=400} w_k 2^(1-k) R(r, 2k-2)  <=  U(r)/M(r)  <=  u400(r) + V * (1/2)/c_r,
# V = the weight of the patterns with kappa+ > 400 (< 5.7e-40 by Statement 5 (c)).  R(r, 2k-2) = prod_{i=h-k+2}^{h} 2i/(2i-1).
# Checks at each r: against the exact U(r) where u_l1-10001.tsv or ufar_l1.tsv has it; Statement 6 (i) with r0 = r, (ii), (iii), (iv).
# Also: the sum T of Step 3 by plain floating point summation, and the true far sum with the exact weights.
import sys, time
from fractions import Fraction as Fr
from math import isqrt, comb, sqrt, pi
from pat_l1 import tally_formula

tal, _ = tally_formula(lambda q, s: s + q - 1 <= 400)
w = {}
for (k, need), c in tal.items():
    if k <= 400:
        w[k] = w.get(k, 0) + c
S = 10 ** 40
def sqrt_up(x):
    return Fr(isqrt(x.numerator * x.denominator * S * S) + 1, x.denominator * S)
W400 = sum(Fr(2 * c, 2 ** k) for k, c in w.items())
WUP = W400 + Fr(77, 10) / 2 ** 133
def C_up(r0):
    return sum(Fr(2 * c, 2 ** k) * r0 * (sqrt_up(Fr(r0 + 1, r0 + 1 - (2 * k - 2))) - 1) for k, c in w.items() if k <= 100) + Fr(4, 10 ** 6)
exact = {}
with open("u_l1-10001.tsv") as f:
    next(f)
    for line in f:
        p = line.split("\t")
        if int(p[0]) in (801, 2001, 10001):
            exact[int(p[0])] = int(p[2])
with open("ufar_l1.tsv") as f:
    for line in f:
        p = line.split("\t")
        exact[int(p[0])] = int(p[2], 16)
def d30(x):
    n = x.numerator * 10 ** 30 // x.denominator
    return "0." + str(n).rjust(30, "0")
for r in (801, 2001, 10001, 20001, 50001, 100001, 1000001, 10000001, 1000000001):
    h = (r + 1) // 2
    rho = Fr(1)          # R(r, 2k-2) for k = 1
    u = Fr(0)
    for k in range(2, 401):
        i = h - k + 2
        rho *= Fr(2 * i, 2 * i - 1)
        c = w.get(k, 0)
        if c:
            u += Fr(2 * c, 2 ** k) * rho
    # upper end: u + V*(1/2)/c_r with (1/2)/c_r < sqrt(pi (r+2)/8) < sqrt(r+2)
    up = u + Fr(57, 10 ** 41) * (isqrt(r + 2) + 1)
    line = "r = %d: u400 = %s" % (r, d30(u))
    if r in exact:
        m = comb(r, r // 2)
        e = Fr(exact[r], m)
        line += " ; exact U/M within [u400, u400 + 5.7e-40*sqrt(r+2)]: %s" % (u <= e <= up)
    cr = C_up(r)
    b1 = up <= WUP + cr / r
    b2 = up <= Fr(190110, 10 ** 6) + Fr(85, 100) / r
    b2b = up <= Fr(190110, 10 ** 6) + Fr(822, 1000) / r
    b3 = up <= Fr(1901091160, 10 ** 10) + Fr(79342, 10 ** 5) / r + Fr(659, 100) / (r * r)
    b4 = u >= Fr(1901091159, 10 ** 10) + Fr(79341, 10 ** 5) / (r + 2)
    line += " ; (i) with r0 = r: %s (room %.2e); (ii) 0.85: %s, 0.822: %s; (iii): %s (room %.2e); (iv): %s (room %.2e); r*(u400 - W_400) = %.9f" % (
        b1, float(WUP + cr / r - up), b2, b2b, b3, float(Fr(1901091160, 10 ** 10) + Fr(79342, 10 ** 5) / r + Fr(659, 100) / (r * r) - up),
        b4, float(u - Fr(1901091159, 10 ** 10) - Fr(79341, 10 ** 5) / (r + 2)), float(r * (u - W400)))
    print(line)
# T by plain summation (floating point), and the true far sum
T = sum(2 ** (1 - k / 3) * 2 * (k - 1) * sqrt(pi * (2 * k - 1)) for k in range(101, 3000))
far = sum(float(Fr(2 * c, 2 ** k)) * 2 * (k - 1) * sqrt(pi * (2 * k - 1)) for k, c in w.items() if k > 100)
print("T = sum_{k=101}^{2999} 2^(1-k/3) psi(k) = %.6e (floating point; the text bounds it by 3.792628e-06 and by 4e-6)" % T)
print("the far sum with the exact weights, sum_{100<k<=400} w_k 2^(1-k) psi(k) = %.3e" % far)
