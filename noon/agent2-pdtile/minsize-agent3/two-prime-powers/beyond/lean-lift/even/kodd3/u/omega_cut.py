# omega_cut.py P -- as omega29b.py, for the cut after the prime P (23 or 29): the bound K_fam({3..P}) + Omega''_(next prime)
import sys, itertools
from fractions import Fraction as Fr
from ushare import K_other, family_types
def primes_upto(n): return [p for p in range(3, n + 1, 2) if all(p % q for q in range(3, int(p ** 0.5) + 1, 2))]
def f(p): return Fr(1, 2 ** (p - 2))
def J(p, g): return 1 + (g - 1) // (p - 1)
P = int(sys.argv[1])
allp = primes_upto(199); small = [p for p in allp if 5 <= p <= P]; big = [p for p in allp if p > P]
Ps = Fr(1)
for p in small: Ps *= 1 + f(p)
def Pbig(g):
    a = Fr(1)
    for p in big: a *= 1 + J(p, g) * f(p)
    return a
G1_all = Ps * (Pbig(1) - 1)
half = sum(f(p) * f(q) for p in small for q in big) / 2 + sum(f(p) * f(q) for p, q in itertools.combinations(big, 2)) / 2
total = sum(Fr(3, 4) / 2 ** (g - 1) * Ps * (Pbig(g) - 1) for g in range(1, 302, 2))
rho = total - G1_all
om = G1_all - half + rho + Fr(1, 10 ** 40)
KP = K_other([3] + small, family_types([3] + small))
B = KP + om
def dec(x, n=24): return "0." + str(int(x * 10 ** n)).rjust(n, "0")
cstar_lo = Fr(660887260980332245939973, 10 ** 24); cstar_hi = Fr(660887260980332245940468, 10 ** 24)
print("cut after %d: K_fam({3..%d}) = %s ; Omega'' = %.12e (ranks 1: %.6e, half of the pairs: %.6e, a later prime of rank >= 2: %.3e)" % (P, P, dec(KP), float(om), float(G1_all), float(half), float(rho)))
print("   bound B_%d = K_fam + Omega'' = %s (truncated; the next digit rounds it up)" % (P, dec(B)))
print("   B - c* lies between %.6e and %.6e (Road C's enclosure of c*) ; f_p/4 for the next primes: %s" % (float(B - cstar_hi), float(B - cstar_lo), ", ".join("%d: %.3e" % (p, float(f(p) / 4)) for p in big[:6])))
