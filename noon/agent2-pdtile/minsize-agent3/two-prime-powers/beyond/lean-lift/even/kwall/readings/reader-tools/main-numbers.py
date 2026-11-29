from fractions import Fraction as Fr
from decimal import Decimal, getcontext
getcontext().prec = 40
import math
r = (Decimal(2)/Decimal('3.14159265358979323846264338327950288')).sqrt()
print('sqrt(2/pi) =', r)
for k in ('1.1774991551864', '1.191097', '1.247776', '1.226174'):
    print(k, '->', r*Decimal(k))
print('1.191097 - 1.1774991551864 =', Decimal('1.191097')-Decimal('1.1774991551864'))
print('90113/8388608 =', float(Fr(90113,8388608)))
print('53795249/536870912 =', float(Fr(53795249,536870912)))
U = Fr(183224971772, 10**13)
print('(4/3)(1/8+0.0183225) =', float(Fr(4,3)*(Fr(1,8)+Fr(183225,10**7))))
k = Fr(4,3)*(Fr(1,8)+Fr(183225,10**7)); print('fixed point check k = 1/8+U+k/4:', k == Fr(1,8)+Fr(183225,10**7)+k/4)
print('17/256', 17/256, '15/256', 15/256, '1/512', 1/512, '5/512', 5/512)
print('gap 0.191097-0.0183225*...: kappa_p-(1.1774991551864-1) =', 0.19109666290297-0.1774991551864)
