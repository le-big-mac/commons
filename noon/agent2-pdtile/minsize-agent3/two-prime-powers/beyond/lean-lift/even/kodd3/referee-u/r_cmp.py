from fractions import Fraction as Fr
import itertools
from decimal import Decimal, getcontext
getcontext().prec = 40
def f(p): return Fr(1, 2 ** (p - 2))
def SQ(Q):
    a = Fr(1)
    for p in Q: a *= 1 + f(p)
    return Fr(1, 2) + a - 1 - sum(f(p) * f(q) for p, q in itertools.combinations(Q, 2)) / 2
def is_prime(m): return m > 1 and all(m % q for q in range(2, int(m ** 0.5) + 1))
S7 = [5, 7, 11, 13, 17, 19, 23]
K23 = Fr(6391709291291146263790167, 9671406556917033397649408)
G = SQ(S7) - K23
print("G(S_7) = SQ(S_7) - K_fam(3..23) =", G, "; equals 350156715564427853/2^83:", G == Fr(350156715564427853, 2 ** 83), "; %.13e" % float(G))
allp = [p for p in range(5, 400) if is_prime(p)]
SQall = SQ(allp)   # primes <= 397; the rest adds less than 2^-395
bS = SQall - G
d = lambda x: str((Decimal(x.numerator) / Decimal(x.denominator)).quantize(Decimal(10) ** -30))
print("SQ - G(S_7) =", d(bS), " (the other text: < 0.66088726098038062)")
B23 = Fr(660887260980380651151856356038, 10 ** 30)
print("B_23 (this text) minus it = %.6e (rho_23 = 3.429874e-17)" % float(B23 - bS))
c_lo = Fr(660887260980332245939973, 10 ** 24)
print("SQ - G(S_7) - c*_lo = %.6e ; B_23 - c*_lo = %.6e" % (float(bS - c_lo), float(B23 - c_lo)))
