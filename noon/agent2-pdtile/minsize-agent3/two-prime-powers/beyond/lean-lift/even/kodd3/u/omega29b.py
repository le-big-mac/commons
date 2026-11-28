# omega29b.py -- the sharper sum of Theorem U9: patterns without 3, containing a prime >= 29, in which the primes
# 5..23 have rank 1; a pattern p*q with both ranks 1 at half weight; single primes >= 29 at f_p.
# Formula of the base text's section 7 (see omega29.py).  Exact fractions; primes <= 199, G <= 301.
from fractions import Fraction as Fr
import itertools
def primes_upto(n): return [p for p in range(3, n + 1, 2) if all(p % q for q in range(3, int(p ** 0.5) + 1, 2))]
def f(p): return Fr(1, 2 ** (p - 2))
def J(p, g): return 1 + (g - 1) // (p - 1)
allp = primes_upto(199); small = [p for p in allp if 5 <= p <= 23]; big = [p for p in allp if p >= 29]
Ps = Fr(1)
for p in small: Ps *= 1 + f(p)
def Pbig(g):
    a = Fr(1)
    for p in big: a *= 1 + J(p, g) * f(p)
    return a
G1_all = Ps * (Pbig(1) - 1)                      # all ranks 1, at least one prime >= 29 (single primes included)
half = sum(f(p) * f(q) for p in small for q in big) / 2 + sum(f(p) * f(q) for p, q in itertools.combinations(big, 2)) / 2
total = sum(Fr(3, 4) / 2 ** (g - 1) * Ps * (Pbig(g) - 1) for g in range(1, 302, 2))   # every G, primes 5..23 at rank 1
rho = total - G1_all                              # patterns in which some prime >= 29 has rank >= 2
om = G1_all - half + rho + Fr(1, 10 ** 40)
K23 = Fr(6391709291291146263790167, 9671406556917033397649408)
B = K23 + om
def dec(x, n=22): return str(int(x * 10 ** n)).rjust(n + 1, "0")
print("ranks 1, a prime >= 29 (single primes included): %.12e ; half of the pairs: %.6e ; a prime >= 29 of rank >= 2: %.3e" % (float(G1_all), float(half), float(rho)))
print("Omega''_29 = %.12e   (for comparison SQ - SQ({5..23}) = that without the last term)" % float(om))
print("K_fam({3..23}) + Omega''_29 = 0.%s... (22 digits, truncated)" % dec(B)[-22:])
cstar_lo = Fr(660887260980332245939973, 10 ** 24)
print("minus the lower end of Road C's enclosure of c* (0.660887260980332245939973): %.6e" % float(B - cstar_lo))
