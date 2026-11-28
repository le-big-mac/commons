# r_cstar.py -- referee: K_fam({3..P}) = (1/2) E[sigma(F); F nonempty], sigma(F) = number of different subset sums of the set F
# of flat primes (signed sums over odd sets <-> subset sums of one parity, after adding the sum of the primes of sign -;
# sizes and sums have the same parity because the primes are odd).  Exact integers; depth-first over the primes.
import sys
from fractions import Fraction as Fr
from decimal import Decimal, getcontext
getcontext().prec = 50
def is_prime(m): return m > 1 and all(m % q for q in range(2, int(m ** 0.5) + 1))
P = int(sys.argv[1])
primes = [p for p in range(3, P + 1) if is_prime(p)]
n = len(primes)
E = sum(p - 2 for p in primes)
wn = [2 ** (p - 2) - 1 for p in primes]                 # P(not flat) * 2^(p-2)
suffix = [1] * (n + 1)
tot = 0
def rec(i, bits, w, nonempty):
    global tot
    if i == n:
        if nonempty: tot += w * bin(bits).count("1")
        return
    rec(i + 1, bits, w * wn[i], nonempty)
    rec(i + 1, bits | (bits << primes[i]), w, True)
sys.setrecursionlimit(10000)
rec(0, 1, 1, False)
K = Fr(tot, 2 ** (E + 1))
d = lambda x: str((Decimal(x.numerator) / Decimal(x.denominator)).quantize(Decimal(10) ** -30))
print("primes up to", P, "(%d primes): K_fam = %s" % (n, d(K)))
if P == 23: print("   equals the eight-prime fraction:", K == Fr(6391709291291146263790167, 9671406556917033397649408))
if P == 29: print("   equals the nine-prime fraction:", K == Fr(857880709594147424788992189740527, 1298074214633706907132624082305024))
# upper tail: adding a prime q raises K_fam by at most f_q * E[number of even subsets of F] <= f_q * (prod(1+f_p) + prod(1-f_p))/2 < 1.1 f_q
nxt = next(q for q in range(P + 1, 10 ** 6) if is_prime(q))
tail = Fr(11, 10) * Fr(4, 3) * Fr(1, 2 ** (nxt - 2))
print("   c* lies in [K_fam, K_fam + %.3e]: upper end %s" % (float(tail), d(K + tail)))
B29 = Fr(660887260980341792922583845587, 10 ** 30); B23 = Fr(660887260980380651151856356038, 10 ** 30)
print("   B_29 - K_fam = %.6e (an upper bound for B_29 - c*) ; B_29 - upper end = %.6e ; B_23 - K_fam = %.6e" % (float(B29 - K), float(B29 - K - tail), float(B23 - K)))
