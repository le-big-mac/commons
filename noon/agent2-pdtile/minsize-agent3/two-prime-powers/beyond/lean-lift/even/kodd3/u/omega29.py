# omega29.py -- the sum of the weights omega(d*) = 2^-(G-1) prod f_p over all patterns that contain a prime >= 29,
# by the base text's formula (its section 7): patterns on Q with G <= g have sum prod f_p = F_Q(g) = prod_{p in Q}(1 + J(p,g) f_p) - 1,
# J(p,g) = 1 + floor((g-1)/(p-1)), and the sum of omega over the patterns on Q is sum over odd g of (3/4) 2^-(g-1) F_Q(g).
# Exact fractions; primes up to 199 and g <= 301 (the text's two truncations, its section 7, bound what is left by 10^-50).
from fractions import Fraction as Fr
def primes_upto(n): return [p for p in range(3, n + 1, 2) if all(p % q for q in range(3, int(p ** 0.5) + 1, 2))]
def f(p): return Fr(1, 2 ** (p - 2))
def J(p, g): return 1 + (g - 1) // (p - 1)
def prod(Q, g):
    a = Fr(1)
    for p in Q: a *= 1 + J(p, g) * f(p)
    return a
def omega(Q, gmax=301):
    return sum(Fr(3, 4) / 2 ** (g - 1) * (prod(Q, g) - 1) for g in range(1, gmax + 1, 2))
allp = primes_upto(199); small = [p for p in allp if p <= 23]; big = [p for p in allp if p >= 29]
tot = omega(allp)
pp = sum(f(p) / (1 - Fr(1, 2 ** (p - 1))) for p in allp)
print("check against the base text: all patterns %.9f (text 0.964005672) ; without 3: %.9f (text 0.172292773) ; two primes or more: %.9f (text 0.129777572)"
      % (float(tot), float(omega(allp[1:])), float(tot - pp)))
om29 = sum(Fr(3, 4) / 2 ** (g - 1) * prod(small, g) * (prod(big, g) - 1) for g in range(1, 302, 2))
assert om29 == tot - omega(small)
print("Omega_29 = sum of omega over the patterns containing a prime >= 29 (primes <= 199, G <= 301): %.12e" % float(om29))
terms = [float(Fr(3, 4) / 2 ** (g - 1) * prod(small, g) * (prod(big, g) - 1)) for g in (1, 3, 5, 7, 9)]
print("  its terms for g = 1, 3, 5, 7, 9: " + ", ".join("%.4e" % t for t in terms))
K23 = Fr(6391709291291146263790167, 9671406556917033397649408)
ub = K23 + om29 + Fr(1, 10 ** 40)
print("K_fam({3..23}) = %.16f ; K_fam + Omega_29 = %.16f" % (float(K23), float(ub)))
print("  minus c* = 0.6608872609803322459: %.6e ; SQ - c* = 3.6205404e-08" % (float(ub) - 0.6608872609803322459))
print("for comparison Sum_{p>=29} f_p (p <= 199) = %.6e" % float(sum(f(p) for p in big)))
