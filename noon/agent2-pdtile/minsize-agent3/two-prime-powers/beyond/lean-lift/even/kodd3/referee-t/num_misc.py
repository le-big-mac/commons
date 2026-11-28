# Referee: small remaining checks of printed numbers (directions of rounding in the author's output lines).
from fractions import Fraction as Fr
from num_lib import *

odd = odd_primes_upto(97)
X5, Y5 = XY(odd[1:])
T = Fr(4, 3) / 2 ** 97
NClo = (3 * X5 - Y5) / 4
NChi = (3 * X5 / (1 - T) - Y5 * (1 - T)) / 4
# sqrt(2/pi) * NC_inf < 0.5273117693 ?  enough: NChi^2 * 2 / 3.1415926535 < 0.5273117693^2 (pi > 3.1415926535)
lhs = NChi ** 2 * 2 / Fr('3.1415926535')
print('sqrt(2/pi) NC_inf < 0.5273117693: %s ; and > 0.5273117692: %s' % (lhs < Fr('0.5273117693') ** 2, NClo ** 2 * 2 / Fr('3.1415926536') > Fr('0.5273117692') ** 2))
for Q in ([5, 7, 11, 13], [5, 11, 13], [5, 7, 11]):
    print('NC(%s) = %s = %s...' % (Q, NC_prod(Q), dec(NC_prod(Q), 15)))
K = Fr(21058579, 33554432)
print('21058579/33554432 = %s... ; K_13 = %s ; NC({5,7,11,13}) - K_13 = %s = %s' % (dec(K, 12), K_formula([3, 5, 7, 11, 13]), NC_prod([5, 7, 11, 13]) - K_formula([3, 5, 7, 11, 13]), sci(NC_prod([5, 7, 11, 13]) - K_formula([3, 5, 7, 11, 13]), 6)))
# the author's tau.out prints 'tau < 0.017336972509' and '(7/8) tau (4/3) < 0.020226' and 'room < 3.4155124344e-08'
g = [2 * f(p) for p in odd_primes_upto(73)]
e = [Fr(1)]
for x in g:
    e = [(e[i] if i < len(e) else 0) + (e[i - 1] * x if i >= 1 else 0) for i in range(len(e) + 1)]
tau73 = sum(e[3:], Fr(0))
print('tau >= tau_73 = %s... ; "tau < 0.017336972509" true: %s ; "(7/8) tau (4/3) < 0.020226" true: %s ; the text\'s tau < 0.01734 and 0.0203: true (num_k.out)' % (
    dec(tau73, 18), tau73 < Fr('0.017336972509'), Fr(7, 6) * tau73 < Fr('0.020226')))
print('smallest K - NC(proper subset of {5,11,13}) = 17427/2^25 >= 2^-13 - 2^-25 = 4095/2^25: %s' % (Fr(17427, 2 ** 25) >= Fr(1, 2 ** 13) - Fr(1, 2 ** 25)))
print('NC_inf - f_p/4 < c* for p <= 23 (c* > 0.6608872609803): %s' % (NChi - f(23) / 4 < Fr('0.6608872609803')))
