# Referee: the tail of the pattern sums.  cnt(N) by the count formula of root/one §4 (my implementation), exact, for
# odd N up to NMAX; prints sum over 35..61 and over 63..NMAX of cnt(N) 2^-(N-2) and of cnt(N) sqrt(N) 2^-(N-2), and the
# ratio of the last terms (to see the geometric decay).  Not a proof beyond NMAX.
import sys
from fractions import Fraction as Fr
from math import sqrt

NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 401
PR = [p for p in range(3, NMAX + 1, 2) if all(p % q for q in range(3, int(p ** 0.5) + 1, 2))]


def J(q, g):
    return 1 + (g - 1) // (q - 1) if g >= 1 else 0


def upto(P, g):
    if g < 1:
        return 0
    n = J(P, g)
    for q in PR:
        if q >= P:
            break
        n *= 1 + J(q, g)
    return n


def cnt(N):
    return sum(upto(P, N - P + 1) - upto(P, N - P) for P in PR if P <= N)


print("cnt(3..21):", [cnt(N) for N in range(3, 23, 2)])
mid = sum(Fr(cnt(N), 2 ** (N - 2)) for N in range(35, 62, 2))
print("sum over N = 35..61 of cnt(N) 2^-(N-2) = %.6e" % float(mid))
s1 = Fr(0); sh = 0.0; last = None
for N in range(63, NMAX + 1, 2):
    t = Fr(cnt(N), 2 ** (N - 2))
    s1 += t; sh += float(t) * sqrt(N)
    if N in (63, 65, 101, 201, NMAX - 2, NMAX):
        print("  N = %d: cnt(N) 2^-(N-2) = %.4e%s" % (N, float(t), "" if last is None else " ; ratio to the term before %.4f" % float(t / last)))
    last = t
print("sum over N = 63..%d of cnt(N) 2^-(N-2) = %.6e ; with sqrt(N): %.6e ; the texts' allowance 5.5e-5" % (NMAX, float(s1), sh))
