"""The numbers of Statement C5 (the referee's argument): X = prod_{p >= 5} (1 + f_p) enclosed, the bounds by shape,
and the margin U(L') - 3/8 - (3/2)(X_L' - 1) = 1/8 - (X_L' - 1)/2 - e_2(L')/2.  Exact fractions; tail T = (4/3) 2^-73.
Also: the family's (K_same, K_other) for the primes 3, 5, 11, 13 by formula C1 (a), to compare with the referee's count."""
from fractions import Fraction as Fr
from cstar import family, dec
ps = [p for p in range(5, 74) if all(p % q for q in range(2, p))]
X = Fr(1); A = Fr(0); e2 = Fr(0)
for p in ps:
    f = Fr(1, 2**(p - 2)); e2 += f * A; A += f; X *= 1 + f
T = Fr(4, 3) / 2**73
Xhi = X * (1 + 2 * T); e2hi = e2 + 2 * A * T + T * T
print("X = prod_{p>=5}(1+f_p) in [", dec(X, 24, False), ",", dec(Xhi, 24, True), "]")
print("e_2 = sum_{p<q} f_p f_q in [", dec(e2, 24, False), ",", dec(e2hi, 24, True), "]")
print("3/8 + (3/2)(X-1) <", dec(Fr(3, 8) + Fr(3, 2) * (Xhi - 1), 9, True), " (S1n)")
print("5/16 + (3/2)(X-1) <", dec(Fr(5, 16) + Fr(3, 2) * (Xhi - 1), 9, True), " (OO)")
print("(3/2)(X-1) <", dec(Fr(3, 2) * (Xhi - 1), 9, True), " (the shapes with t_3 = 0)")
print("X - 1 <", dec(Xhi - 1, 9, True), " (3 does not divide the modulus)")
print("margin 1/8 - (X-1)/2 - e_2/2 >", dec(Fr(1, 8) - (Xhi - 1) / 2 - e2hi / 2, 9, False))
ko, ks, noc, loss = family([3, 5, 11, 13])
print("family 3, 5, 11, 13 by C1 (a): K_other =", ko, ", K_same =", ks, "; U({5, 11, 13}) - K_other =", (Fr(1, 2) + (1 + Fr(1, 8)) * (1 + Fr(1, 512)) * (1 + Fr(1, 2048)) - 1 - (Fr(1, 8 * 512) + Fr(1, 8 * 2048) + Fr(1, 512 * 2048)) / 2) - ko)
