"""c4.py -- the two ten-digit numbers of the referee's change 4, in exact fractions.
Lower bounds: the sums over the primes 5..97; upper bounds: the same plus the tail (4/3) 2^-97."""
from fractions import Fraction as Fr
P = [p for p in range(5, 98, 2) if all(p % d for d in range(3, int(p ** 0.5) + 1, 2))]
f = lambda p: Fr(1, 2 ** (p - 2)); tail = Fr(4, 3) * Fr(1, 2 ** 97)
F_lo = sum(f(p) for p in P); F_hi = F_lo + tail; Q_lo = sum(f(p) ** 2 for p in P); Q_hi = Q_lo + tail
print("F_5 > 0.1587300394 :", F_lo > Fr(1587300394, 10 ** 10), "; F_5 < 0.1587300395 :", F_hi < Fr(1587300395, 10 ** 10), "; F_5 = %.15f..." % float(F_lo))
print("Q_5 > 0.0166056166 :", Q_lo > Fr(166056166, 10 ** 10), "; Q_5 < 0.0166056167 :", Q_hi < Fr(166056167, 10 ** 10), "; Q_5 = %.15f..." % float(Q_lo))
