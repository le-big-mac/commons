# tailnum.py -- referee: partial sums of the tail, cnt(N) by root/one's product formula.
# These are PARTIAL sums (N up to NMAX); they show the size, they do not bound the rest.
import sys
from fractions import Fraction as F

NMAX = int(sys.argv[1])
PR = [p for p in range(3, NMAX + 1) if all(p % r for r in range(2, int(p ** 0.5) + 1))]

def Jq(q, g):
    return 1 + (g - 1) // (q - 1) if g >= 1 else 0

def Fcount(P, g, pmin):
    if g < 1:
        return 0
    v = Jq(P, g)
    for q in PR:
        if q >= P:
            break
        if q >= pmin:
            v *= 1 + Jq(q, g)
    return v

def cnt(N, pmin):
    return sum(Fcount(P, N - P + 1, pmin) - Fcount(P, N - P, pmin) for P in PR if pmin <= P <= N)

for pmin in (3, 5):
    a = sum(F(cnt(N, pmin), 2 ** (N - 2)) for N in range(35, 62, 2))
    b = sum(F(cnt(N, pmin), 2 ** (N - 2)) for N in range(63, NMAX + 1, 2))
    last = F(cnt(NMAX, pmin), 2 ** (NMAX - 2))
    print('primes >= %d: sum 35..61 = %.4e ; sum 63..%d = %.4e ; last term (N = %d) = %.3e' % (pmin, float(a), NMAX, float(b), NMAX, float(last)))
# with the factor sqrt(N) as in root/one (floating point, for size only)
import math
b = sum(float(F(cnt(N, 3), 2 ** (N - 2))) * math.sqrt(N) for N in range(63, NMAX + 1, 2))
print('primes >= 3, with the factor sqrt(N): sum 63..%d = %.4e (root/one bounds the whole of it by 5.5e-5)' % (NMAX, b))
