# nums.py: the constant of Corollary 4, in exact fractions with a tail.
from fractions import Fraction as F
import sys
def primes(lo, hi):
    return [p for p in range(lo, hi + 1) if all(p % d for d in range(2, int(p ** .5) + 1))]
P = int(sys.argv[1]) if len(sys.argv) > 1 else 73
ps = primes(5, P)
X = F(1); Y = F(1); e1 = F(0); e2 = F(0)
for p in ps:
    f = F(1, 2 ** (p - 2))
    e2 += e1 * f; e1 += f
    X *= 1 + f; Y *= 1 - f
T = F(4, 3) / 2 ** P          # sum of f_p over the primes above P is at most (4/3) 2^-P  (odd n >= P + 2)
# NC(Q) = (3 X_Q - Y_Q)/4 increases with Q; X_inf <= X (1 + 2T) (e^T <= 1 + 2T for T <= 1), Y_inf >= Y (1 - T)
lo = (3 * X - Y) / 4; hi = (3 * X * (1 + 2 * T) - Y * (1 - T)) / 4
def dec(x, k=24, up=False):
    s = x * 10 ** k
    i = s.numerator // s.denominator
    if up and s.denominator != 1: i += 1
    t = str(i).rjust(k + 1, '0')
    return t[:-k] + '.' + t[-k:]
print('primes 5 ..', P, '(', len(ps), 'primes ); tail T <', float(T))
print('NC = (3 X - Y)/4 = 1/2 + sum over odd sets of prod f + (1/2) sum over even nonempty sets of prod f')
print('  %s <= NC_inf <= %s' % (dec(lo), dec(hi, up=True)))
SQlo = F(1, 2) + X - 1 - (e2 + 2 * e1 * T + T * T) / 2; SQhi = F(1, 2) + X * (1 + 2 * T) - 1 - e2 / 2
print('  SQ (Road A, Road C: U_inf) between %s and %s' % (dec(SQlo), dec(SQhi, up=True)))
print('  SQ - NC (the even sets of four or more primes, half their weight): between %.6e and %.6e' % (float(SQlo - hi), float(SQhi - lo)))
# check of the identity on the finite set: SQ_P - NC_P = (1/2) * sum over even sets of size >= 4
ev4 = (X + Y) / 2 - 1 - e2
print('  on the finite set: SQ_P - NC_P = %.12e, (1/2)(sum over even sets of >= 4 primes) = %.12e, equal: %s' % (float(F(1, 2) + X - 1 - e2 / 2 - lo), float(ev4 / 2), F(1, 2) + X - 1 - e2 / 2 - lo == ev4 / 2))
cstar_lo = F(660887260980332245939973, 10 ** 24); cstar_hi = F(660887260980332245940468, 10 ** 24)
print('  c* (Road C, C1 (d), primes up to 73; quoted, not recomputed): [0.660887260980332245939973, 0.660887260980332245940468]')
print('  NC_inf - c* between %.6e and %.6e' % (float(lo - cstar_hi), float(hi - cstar_lo)))
print('  sqrt(2/pi) * NC_inf < %.10f' % (float(hi) * 0.797884561))
# the first sets
for Q in ([5, 7, 11, 13], [5, 11, 13], [5, 7, 11]):
    X = F(1); Y = F(1)
    for p in Q: f = F(1, 2 ** (p - 2)); X *= 1 + f; Y *= 1 - f
    print('  NC(%s) = %s = %.12f' % (Q, (3 * X - Y) / 4, float((3 * X - Y) / 4)))
