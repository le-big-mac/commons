# Referee, second look: the numbers of Statement C5, recomputed (exact fractions, primes up to 73, tail T = (4/3) 2^-73).
from fractions import Fraction as Fr
from c1num import primes_upto, f, dec
ps = primes_upto(73, 5); T = Fr(4, 3)/2**73
X = Fr(1)
for p in ps: X *= 1 + f(p)
Xhi = X*(1 + 2*T)
A = sum(f(p) for p in ps)
e2 = sum(f(p)*f(q) for i, p in enumerate(ps) for q in ps[i+1:]); e2hi = e2 + A*T + T*T/2
print("X in [", dec(X, 24), ",", dec(Xhi, 24, 'ceil'), "]")
print("e_2 in [", dec(e2, 24), ",", dec(e2hi, 24, 'ceil'), "]")
print("3/8 + (3/2)(X-1) <", dec(Fr(3, 8) + Fr(3, 2)*(Xhi - 1), 12, 'ceil'))
print("5/16 + (3/2)(X-1) <", dec(Fr(5, 16) + Fr(3, 2)*(Xhi - 1), 12, 'ceil'))
print("(3/2)(X-1) <", dec(Fr(3, 2)*(Xhi - 1), 12, 'ceil'))
print("X - 1 <", dec(Xhi - 1, 12, 'ceil'))
print("margin 1/8 - (X-1)/2 - e_2/2 >", dec(Fr(1, 8) - (Xhi - 1)/2 - e2hi/2, 12))
U = Fr(1, 2) + Xhi - 1 - e2/2
print("U_inf - 2^-23 >", dec(Fr(1, 2) + X - 1 - e2hi/2 - Fr(1, 2**23), 12), " (to compare with 0.619553)")
