# z2145.py: the numbers of Proposition 10 (primes 3, 5, 11, 13), exact.
from fractions import Fraction as F
def f(p): return F(1, 2 ** (p - 2))
def K(ps):
    tot = F(0)
    for mask in range(1, 2 ** len(ps)):
        w = F(1); bits = 1
        for i, p in enumerate(ps):
            if mask >> i & 1: w *= f(p); bits |= bits << p
            else: w *= 1 - f(p)
        tot += w * bin(bits).count('1')
    return tot / 2
def NC(ps5):
    X = F(1); Y = F(1)
    for p in ps5: X *= 1 + f(p); Y *= 1 - f(p)
    return (3 * X - Y) / 4
Kf = K([3, 5, 11, 13]); N = NC([5, 11, 13])
print('family on the primes 3, 5, 11, 13: K = %s = %d/33554432; NC({5, 11, 13}) = %s; NC - K = %s = 2^-25: %s' % (Kf, Kf * 33554432, N, N - Kf, N - Kf == F(1, 2 ** 25)))
print('f_13/4 = %s = 2^-13: %s;  f_11 f_13 / 2 = %s = 2^-21: %s;  both exceed NC - K: %s' % (f(13) / 4, f(13) / 4 == F(1, 2 ** 13), f(11) * f(13) / 2, f(11) * f(13) / 2 == F(1, 2 ** 21), min(f(13) / 4, f(11) * f(13) / 2) > N - Kf))
for Q in ([5, 11], [5, 13], [11, 13], [5], [11], [13]):
    print('  NC(%s) = %s, below K by %s' % (Q, NC(Q), Kf - NC(Q)))
