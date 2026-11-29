# exact fixed point of the binding row (10, 10), to 15 places; and the row at kappa = 0.226173266 exactly
from fractions import Fraction as Fr
import mytable as T
c = T.c(10); x = T.XB(10); t = T.t1(10, 10); g = 2*x*c + x*x
k = (t + T.U1 + g)/(1 - c*c - g)
print("exact fixed point of (10,10): %d/10^15 (floor), i.e. 0.%015d..." % (k*10**15, k*10**15))
kb = Fr(226173266, 10**9)
R = t + T.U1 + c*c*kb + g*(1 + kb)
print("R_(10,10)(0.226173266) - 0.226173266 = %.3e  (must be <= 0 for the row to pass at that number)" % float(R - kb))
print("t1 =", t, " g =", g, " c^2 =", c*c)
# with U_1 replaced by its rounded-up value 0.042208
k2 = (t + Fr(42208, 10**6) + g)/(1 - c*c - g); print("with U = 0.042208: fixed point %.12f" % float(k2))
# (6,14) by route P
c6, c14 = T.c(6), T.c(14); ph = T.phi(T.t1(6, 14), c6, c14, T.xi(6), T.xi(14))
print("P_(6,14) = %.12f ; with U_1 + U_2 replaced by 0.0811091 (one allowance): %.12f" % (float(ph + T.U1 + T.U2), float(ph + Fr(811091, 10**7))))
