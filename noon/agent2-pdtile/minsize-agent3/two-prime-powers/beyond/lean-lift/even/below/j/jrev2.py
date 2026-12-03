# lambda = (2/pi) * 1.182175^2 to more places than jtable.out prints (referee ja's change 4)
import math
from fractions import Fraction as Fr
k2 = Fr(1182175, 10 ** 6) ** 2
print('1.182175^2 =', k2, '=', float(k2))
print('lambda in double precision: %.15f' % (2 * float(k2) / math.pi))
# pi between two fractions by Machin's formula, pi = 16 arctan(1/5) - 4 arctan(1/239), with the alternating series cut twice
def atan_inv(q, terms):
    s = Fr(0)
    for j in range(terms):
        s += Fr((-1) ** j, (2 * j + 1) * q ** (2 * j + 1))
    return s
lo = 16 * atan_inv(5, 40) - 4 * atan_inv(239, 11)      # arctan(1/5) cut after an even number of terms: below; arctan(1/239) after an odd number: above
hi = 16 * atan_inv(5, 41) - 4 * atan_inv(239, 10)
assert lo < hi and hi - lo < Fr(1, 10 ** 40)
l_hi = 2 * k2 / lo
l_lo = 2 * k2 / hi
def digits(x, n):
    return str((x * 10 ** n).__floor__())
print('lambda lies between 0.%s... and 0.%s... (20 places, cut)' % (digits(l_lo, 20), digits(l_hi, 20)))
assert Fr(889700151945, 10 ** 12) < l_lo and l_hi < Fr(889700151946, 10 ** 12)
assert l_hi < Fr(8897002, 10 ** 7)
print('so lambda = 0.889700151945... ; 0.8897002 is above lambda (asserted)')
