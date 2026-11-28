"""K_fam for the odd primes up to P (own code): (1/2) sum over the nonempty F of P(F) sigma(F), sigma by bit masks.
A lower bound for c* (the family's value grows with the set of primes: Road C, C1 (b)).  usage: kbig.py P"""
import sys
from fractions import Fraction as Fr
from decimal import Decimal, getcontext
getcontext().prec = 60
P = int(sys.argv[1]); ps = [p for p in range(3, P + 1) if all(p % d for d in range(2, int(p**0.5) + 1))]
den = 1
for p in ps: den *= 2**(p - 2)
tot = 0
def rec(i, mask, w, nonempty):
    global tot
    if i == len(ps):
        if nonempty: tot += w * bin(mask).count("1")
        return
    p = ps[i]
    rec(i + 1, mask, w * (2**(p - 2) - 1), nonempty)
    rec(i + 1, mask | (mask << p), w, True)
rec(0, 1, 1, False)
K = Fr(tot, 2 * den)
print("primes 3..%d (%d primes): K_fam = %s" % (P, len(ps), (Decimal(K.numerator) / Decimal(K.denominator)).quantize(Decimal(10) ** -30)))
G7 = Fr(350156715564427853, 9671406556917033397649408)
hi = Fr(66088729718573642562058462, 10**26)          # upper end of SQ (sqnum.out, rounded up)
d = hi - G7 - K
print("SQ - G(S_7) - K_fam <", (Decimal(d.numerator) / Decimal(d.denominator)).quantize(Decimal(10) ** -30))
