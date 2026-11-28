# rnd.py (after the referee's report): decimal strings of exact fractions with a stated direction of rounding.
from fractions import Fraction as F
def sci(x, digits, up):
    """x as d.ddd…e±XX with `digits` places, rounded up (up=True) or down (up=False) in VALUE."""
    x = F(x)
    if x == 0: return '0'
    neg = x < 0
    a = -x if neg else x
    e = 0
    while a >= 10: a /= 10; e += 1
    while a < 1: a *= 10; e -= 1
    s = a * 10 ** digits
    lo = s.numerator // s.denominator
    mag_up = (up != neg)
    m = lo if (s.denominator == 1 or not mag_up) else lo + 1
    if m == 10 ** (digits + 1): m //= 10; e += 1
    t = str(m)
    return ('-' if neg else '') + t[0] + '.' + t[1:] + 'e%+03d' % e
def dec(x, k, up):
    """x >= 0 with k decimal places, rounded up or down."""
    x = F(x); s = x * 10 ** k
    i = s.numerator // s.denominator
    if up and s.denominator != 1: i += 1
    t = str(i).rjust(k + 1, '0')
    return t[:-k] + '.' + t[-k:]
