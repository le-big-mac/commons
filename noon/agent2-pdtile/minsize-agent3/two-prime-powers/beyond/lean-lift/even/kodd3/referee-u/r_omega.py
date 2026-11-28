# r_omega.py -- referee: the numbers of U8 and U3, recomputed from the definitions (not from omega_cut.py).
# A pattern = a finite nonempty set of odd primes with a rank j_p >= 1 each; G = max_p (1 + (j_p - 1)(p - 1));
# omega = 2^-(G-1) prod f_p, f_p = 2^-(p-2).
# Omega''_(>P) = [patterns without 3, all ranks 1, containing a prime > P]            (sum of prod f_p)
#              - (1/2) sum f_p f_q over pairs 5 <= p < q, q > P
#              + rho_P, rho_P = sum of omega over the patterns without 3, primes <= P at rank 1, some prime > P at rank >= 2.
# rho by the exact value of G (no summation by parts): the patterns with max over the big primes of G equal to g.
import sys, itertools
from fractions import Fraction as Fr
from decimal import Decimal, getcontext
getcontext().prec = 50
def is_prime(m): return m > 1 and all(m % q for q in range(2, int(m ** 0.5) + 1))
def f(p): return Fr(1, 2 ** (p - 2))
def dec(x, nd=30): return str((Decimal(x.numerator) / Decimal(x.denominator)).quantize(Decimal(10) ** -nd))
PMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 257
GMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 401
allp = [p for p in range(5, PMAX + 1) if is_prime(p)]
cstar_lo = Fr(660887260980332245939973, 10 ** 24); cstar_hi = Fr(660887260980332245940468, 10 ** 24)
KF = {23: Fr(6391709291291146263790167, 9671406556917033397649408),            # recomputed by r_lb.py (my program)
      29: Fr(857880709594147424788992189740527, 1298074214633706907132624082305024)}
for P in (23, 29):
    small = [p for p in allp if p <= P]; big = [p for p in allp if p > P]
    Ps = Fr(1)
    for p in small: Ps *= 1 + f(p)
    Pb = Fr(1)
    for p in big: Pb *= 1 + f(p)
    rank1 = Ps * (Pb - 1)                                    # all ranks 1, at least one big prime (single big primes included)
    half = Fr(0)
    for q in big:
        for p in small + big:
            if p < q: half += f(p) * f(q)
    half /= 2
    # rho: choose ranks for the big primes; number of patterns of big primes with G <= g:  prod(1 + J(p,g) f_p) - 1 in weight
    def cum(g):
        a = Fr(1)
        for p in big: a *= 1 + (1 + (g - 1) // (p - 1)) * f(p)
        return a - 1
    rho = Fr(0); prev = cum(1)
    for g in range(3, GMAX + 1, 2):
        c = cum(g)
        rho += Fr(1, 2 ** (g - 1)) * Ps * (c - prev)         # the patterns whose G is exactly g (>= 3: a big prime of rank >= 2)
        prev = c
    # tails, upward: (i) g > GMAX: cum(g+2)+1 <= (cum(g)+1) * prod(1+f_p) < 1.01 (cum(g)+1) for big primes; so the rest is at most
    tail_g = Fr(1, 2 ** (GMAX + 1)) * Ps * (prev + 1) * Fr(101, 100) * 2
    # (ii) primes above PMAX: every pattern with such a prime has prod f_p <= f_q * (weight of the rest or 1); sum over all ranks of
    #      2^-(G-1) is at most 2 per prime (ranks j: 2^-((j-1)(q-1))), so the missing part is at most 2 * sum_{q > PMAX} f_q * 3
    tail_p = 6 * Fr(4, 3) * Fr(1, 2 ** (PMAX - 1))
    om = rank1 - half + rho + tail_g + tail_p
    B = KF[P] + om
    print("P = %d: ranks 1 with a prime > P: %.9e ; half of the pairs: %.9e ; rho_P: %.6e ; tails: %.1e, %.1e" % (P, float(rank1), float(half), float(rho), float(tail_g), float(tail_p)))
    print("   Omega''_(>%d) = %.12e ; K_fam = %s ; B_%d = %s" % (P, float(om), dec(KF[P]), P, dec(B)))
    print("   B - c* between %.6e and %.6e ; f_next/4: %s" % (float(B - cstar_hi), float(B - cstar_lo), ", ".join("%d: %.4e" % (q, float(f(q) / 4)) for q in big[:6])))
    if P == 23: B23 = B
    # rho by a plain list of its largest patterns (a lower bound, for comparison): one big prime q at rank 2, small primes any subset
    lead = sum(Fr(1, 2 ** (q - 1)) * f(q) for q in big[:3]) * Ps
    print("   rho: plain leading terms (one prime > P at rank 2, alone or with primes <= P at rank 1; three primes): %.6e" % float(lead))
print("B_23 - f_29/4 - c*_lo = %.6e (must be negative)" % float(B23 - f(29) / 4 - cstar_lo))
# the full sums of the base text for comparison (its section 7), and Omega_(>23) of U8 (a)
def omega_all(Q, gmax=GMAX):
    tot = Fr(0); prev = Fr(0)
    for g in range(1, gmax + 1, 2):
        a = Fr(1)
        for p in Q: a *= 1 + (1 + (g - 1) // (p - 1)) * f(p)
        tot += Fr(1, 2 ** (g - 1)) * (a - 1 - prev); prev = a - 1
    return tot
ap3 = [3] + allp
S_all = omega_all(ap3); S0 = omega_all(allp)
pp = sum(f(p) / (1 - Fr(1, 2 ** (p - 1))) for p in ap3)
C_all = S_all - pp
C0 = S0 - sum(f(p) / (1 - Fr(1, 2 ** (p - 1))) for p in allp)
print("all patterns %.9f ; without 3 (S_0) %.9f ; two primes or more (C_all) %.9f ; C_0 %.9f ; A_5 %.9f" % (float(S_all), float(S0), float(C_all), float(C0), float(sum(f(p) for p in allp))))
Om23 = S_all - omega_all([p for p in ap3 if p <= 23])
print("Omega_(>23) (all patterns with a prime > 23) = %.9e ; K_fam(23) + it = %s ; minus c* = %.4e" % (float(Om23), dec(KF[23] + Om23, 14), float(KF[23] + Om23 - cstar_lo)))
# U3's numbers
f3 = f(5) + f(11) + f(13)
print("U3: 53/144 + f5+f11+f13 + C_all = %.7f ; (M0) 7/18 + .. + C_all - (1/4)(prod - 1) = %.7f ; (S1n) 3/8 + .. + C_0 + S_0/2 = %.7f ; K_fam = %.7f"
      % (float(Fr(53, 144) + f3 + C_all), float(Fr(7, 18) + f3 + C_all - ((1 + f(5)) * (1 + f(11)) * (1 + f(13)) - 1) / 4), float(Fr(3, 8) + f3 + C0 + S0 / 2), 21058579 / 33554432))
SQ = lambda Q: Fr(1, 2) + eval("__import__('functools').reduce(lambda a, p: a * (1 + f(p)), Q, Fr(1))") - 1 - sum(f(p) * f(q) for p, q in itertools.combinations(Q, 2)) / 2
print("SQ({5,11,13}) - K_fam = 2^-25:", SQ([5, 11, 13]) - Fr(21058579, 33554432) == Fr(1, 2 ** 25), "; f_13/4 =", f(13) / 4, "; K_fam + 2^-25 - 2^-13 < K_fam - 5/2^23:", Fr(1, 2 ** 25) - Fr(1, 2 ** 13) < -Fr(5, 2 ** 23))
print("SQ with 5..23 without 7, bound 1/2 + prod - 1 = %.8f ; without 5: %.8f" % (float(Fr(1, 2) + eval("__import__('functools').reduce(lambda a, p: a * (1 + f(p)), [5, 11, 13, 17, 19, 23], Fr(1))") - 1), float(Fr(1, 2) + eval("__import__('functools').reduce(lambda a, p: a * (1 + f(p)), [7, 11, 13, 17, 19, 23], Fr(1))") - 1)))
SQall = Fr(1, 2) + eval("__import__('functools').reduce(lambda a, p: a * (1 + f(p)), allp, Fr(1))") - 1 - sum(f(p) * f(q) for p, q in itertools.combinations(allp, 2)) / 2
print("SQ (primes <= %d) = %s ; SQ - 2^-23 = %s ; SQ - SQ({5..23}) = %.9e" % (PMAX, dec(SQall, 16), dec(SQall - Fr(1, 2 ** 23), 14), float(SQall - SQ([5, 7, 11, 13, 17, 19, 23]))))
