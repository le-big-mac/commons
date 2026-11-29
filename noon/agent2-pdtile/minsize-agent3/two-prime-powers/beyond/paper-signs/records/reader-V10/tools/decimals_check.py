from fractions import Fraction as F
from decimal import Decimal as D, getcontext
getcontext().prec = 50
# enclosure of pi by a well-known 40-digit value, checked by Machin's formula in exact decimals
def arctan_inv(n, terms=60):
    x = D(1) / D(n); s = D(0); p = x
    for k in range(terms):
        s += (p / (2 * k + 1)) * (1 if k % 2 == 0 else -1); p *= x * x
    return s
pi = 16 * arctan_inv(5) - 4 * arctan_inv(239)
print('pi', pi)
r = (D(2) / pi).sqrt(); R = (pi / D(2)).sqrt()
print('sqrt(2/pi)', r, ' sqrt(pi/2)', R)
lo, hi = D('1.1774991551864'), D('1.182175')
print('lower end of the limit', lo * r)
print('upper end of the limit', hi * r)
print('hi - lo', hi - lo)
print('sqrt(pi/2) - 1.248953', R - D('1.248953'))
print('sqrt(pi/2) - 1.182175', R - hi)
print('9876481/8388608', D(9876481) / D(8388608))
print('old ends', D(9876481) / D(8388608) * r, D('1.248953') * r)
def kappa(p): return 2 * F(1, 4 ** (p - 1)) / (1 - F(1, 2 ** (p - 1)))
for p in (3, 5, 7, 11, 13):
    print('1+kappa', p, 1 + kappa(p), float(1 + kappa(p)))
prod = (1 + kappa(5)) * (1 + kappa(7)) * (1 + kappa(11))
print('product 5,7,11', prod, D(prod.numerator) / D(prod.denominator))
cstar = D('0.66088726098033224')
print('sqrt(2/pi) c*', cstar * r)
print('1.009271 - 1.0088354247', D('1.009271') - D('1.0088354247'))
