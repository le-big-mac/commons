"""Reader of section 52: the one line of arithmetic that sb's proof of Theorem 5 (iii) has new after its second
looks and of which N takes the sum: T/(1 - q), T = 64 * 0.5783^31 * (63^2 * 21)^(1/4), q = 0.5783 * (65/63)^(3/4) * (33/32);
and that the quotient of consecutive terms t(u) = 2 sqrt(2u+1) (u+1) x^u ((2u+1)/3)^(1/4) falls with u."""
from decimal import Decimal as D, getcontext
getcontext().prec = 60
x = D('0.5783')
def root4(v): return v.sqrt().sqrt()
T = 64 * x ** 31 * root4(D(63 * 63 * 21))
q = x * root4((D(65) / D(63)) ** 3) * D(33) / D(32)
print('T =', T, ' below 4.6042e-5:', T < D('4.6042e-5'))
print('q =', q, ' below 0.610516:', q < D('0.610516'))
S = T / (1 - q)
print('T/(1-q) =', S, ' between 0.000118212650 and 0.000118212651:', D('0.000118212650') < S < D('0.000118212651'), ' below 0.000118213:', S < D('0.000118213'))
def t(u): return 2 * D(2 * u + 1).sqrt() * (u + 1) * x ** u * root4(D(2 * u + 1) / 3)
print('t(31) equals T to 50 places:', abs(t(31) - T) < D('1e-50'))
r = [t(u + 1) / t(u) for u in range(31, 400)]
print('quotient t(32)/t(31) equals q to 50 places:', abs(r[0] - q) < D('1e-50'), '; quotients fall at every step u = 31..398:', all(r[i + 1] < r[i] for i in range(len(r) - 1)))
tot = sum(t(u) for u in range(31, 3000))
print('sum of t(u), u = 31..2999:', tot, ' at most T/(1-q):', tot <= S)
print('three sums of N\'s "Given": 0.000278170 + 0.000002514 + 0.000118213 =', D('0.000278170') + D('0.000002514') + D('0.000118213'))
