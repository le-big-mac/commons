# Reader's check (road A part): the two limits sqrt(2/pi)*K from the two bounds, with a rigorous enclosure of pi.
# pi is enclosed by 3.14159265358979323846 < pi < 3.14159265358979323847 (classical digits); sqrt by integer isqrt.
from fractions import Fraction as F
from math import isqrt
PI_LO = F(314159265358979323846, 10**20); PI_HI = F(314159265358979323847, 10**20)
def sqrt_lo(x, digs=30):
    n = x.numerator * 10**(2*digs) // x.denominator      # floor
    return F(isqrt(n), 10**digs)
def sqrt_hi(x, digs=30):
    n = -((-x.numerator * 10**(2*digs)) // x.denominator)  # ceil
    r = isqrt(n); r = r if r*r == n else r + 1
    return F(r, 10**digs)
c_lo = sqrt_lo(F(2) / PI_HI); c_hi = sqrt_hi(F(2) / PI_LO)
print('sqrt(2/pi) in [%s, %s]' % (float(c_lo), float(c_hi)))
def show(name, lo, hi):
    print(name, 'lower: %.13f' % float(c_lo * lo), ' upper: %.13f' % float(c_hi * hi))
show('ends as stated 0.6608872609 / 0.6608872972       ', F(6608872609, 10**10), F(6608872972, 10**10))
show('ten primes 0.6608872609462 / SQ<0.6608872971858  ', F(6608872609462, 10**13), F(6608872971858, 10**13))
show('section 23 ends 0.660887 / 0.661843              ', F(660887, 10**6), F(661843, 10**6))
print('0.6608872972 - 0.6608872609 =', float(F(6608872972, 10**10) - F(6608872609, 10**10)))
print('SQ_hi - ten primes =', float(F(6608872971858, 10**13) - F(6608872609462, 10**13)))
print('SQ_hi - c* (0.6608872609803322459) =', float(F(6608872971858, 10**13) - F(6608872609803322459, 10**19)))
print('SQ_lo - c*_hi =', float(F(6608872971857, 10**13) - F(6608872609803322460, 10**19)))
print('337/512 =', 337/512, ' minus 0.656564 =', 337/512 - 0.656564, '; 86549/131072 =', 86549/131072, ' minus 0.656564 =', 86549/131072 - 0.656564)
print('0.6608872972 - 0.656564 =', 0.6608872972 - 0.656564, '; 0.661843 - 0.656564 =', 0.661843 - 0.656564)
print('137/240 =', 137/240, ' 103/240 =', 103/240, ' 103/240 - 0.0214862 =', 103/240 - 0.0214862)
print('coincidences + even patterns: 3.4155e-8 + 2.0503e-9 =', 3.4155e-8 + 2.0503e-9)
