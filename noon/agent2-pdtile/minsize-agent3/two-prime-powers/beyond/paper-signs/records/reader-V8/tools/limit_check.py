"""Enclosure of sqrt(2/pi)*c* from the enclosure of c* in section 25, with an enclosure of pi made here
(Machin: pi = 16 atan(1/5) - 4 atan(1/239); alternating series with decreasing terms, so consecutive
partial sums bracket the value).  Exact fractions throughout; square roots by integer isqrt (floor / ceil)."""
from fractions import Fraction as Fr
from math import isqrt
def atan_inv_bracket(n, terms):
    # atan(1/n) = sum_{k>=0} (-1)^k / ((2k+1) n^(2k+1)); returns (lo, hi)
    s = Fr(0)
    for k in range(terms):
        s += Fr((-1) ** k, (2 * k + 1) * n ** (2 * k + 1))
    nxt = Fr((-1) ** terms, (2 * terms + 1) * n ** (2 * terms + 1))
    a, b = s, s + nxt
    return (min(a, b), max(a, b))
l5, h5 = atan_inv_bracket(5, 60)
l239, h239 = atan_inv_bracket(239, 20)
pi_lo = 16 * l5 - 4 * h239
pi_hi = 16 * h5 - 4 * l239
assert pi_lo < pi_hi
def dec(x, d=40):  # truncation of a positive fraction to d decimals
    n = int(x * 10 ** d); s = str(n).rjust(d + 1, '0'); return s[:-d] + '.' + s[-d:]
print("pi in [", dec(pi_lo), ",", dec(pi_hi), "]  width", float(pi_hi - pi_lo))
c_lo = Fr(660887260980332245939973, 10 ** 24)
c_hi = Fr(660887260980332245940468, 10 ** 24)
# sqrt(2/pi): lower from pi_hi, upper from pi_lo
S = 10 ** 60
def sqrt_lo(x):  # floor(sqrt(x)*S)/S
    return Fr(isqrt(int(x * S * S)), S)
def sqrt_hi(x):
    return Fr(isqrt(int(x * S * S)) + 1, S)
r_lo = sqrt_lo(2 / pi_hi); r_hi = sqrt_hi(2 / pi_lo)
print("sqrt(2/pi) in [", dec(r_lo), ",", dec(r_hi), "]")
lim_lo = r_lo * c_lo; lim_hi = r_hi * c_hi
print("sqrt(2/pi)*c* in [", dec(lim_lo, 30), ",", dec(lim_hi, 30), "]")
print("c* in [", dec(c_lo, 24), ",", dec(c_hi, 24), "]")
# the old ends
for name, k in (("0.660887", Fr(660887, 10**6)), ("0.661843", Fr(661843, 10**6)), ("0.661842562", Fr(661842562, 10**9)),
                ("9876481/8388608", Fr(9876481, 8388608)), ("1.248953", Fr(1248953, 10**6))):
    print(name, "times sqrt(2/pi) in [", dec(r_lo * k, 12), ",", dec(r_hi * k, 12), "]")
print("9876481/8388608 =", dec(Fr(9876481, 8388608), 12))
print("sqrt(pi/2) in [", dec(1 / r_hi, 12), ",", dec(1 / r_lo, 12), "]", " minus 1.248953:", dec(1 / r_hi - Fr(1248953, 10**6), 8))
