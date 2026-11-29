"""Checks made before the changes after the referee's report (each by my own programs)."""
import sys, glob, ast, math
from fractions import Fraction as Fr
import numpy as np
from tools import *
# (1) the constant: the five numbers with 0.018323, with 0.0183225 and with the exact fraction
U = Fr(39902865327162978427051055863697978602273137, 2177807148294006166165597487563316553318400000)
K = Fr(248953, 10**6)
def five(u):
    b1 = Fr(9, 8) + u + K / 4                        # pairs, Theorem K
    return [b1, Fr(9, 8) + u + (b1 - 1) / 4, 1 + Fr(4, 3) * (Fr(1, 8) + u), Fr(9, 8) + u + (Fr(14671, 10**6) + Fr(3, 8) * K) / 4, Fr(9, 8) + u + (Fr(14671, 10**6) + Fr(660888, 10**6) / 4) / 4]
printed = [Fr(1205561, 10**6), Fr(1194713, 10**6), Fr(1191097, 10**6), Fr(1170330, 10**6), Fr(1188296, 10**6)]
print("exact U_1* =", float(U), " U_1* < 0.0183225:", U < Fr(183225, 10**7))
for lab, u in (("0.018323", Fr(18323, 10**6)), ("0.0183225", Fr(183225, 10**7)), ("exact", U)):
    print(f"  with {lab}:", [f"{float(v):.8f}" for v in five(u)], "all at most the printed bounds:", all(v <= p for v, p in zip(five(u), printed)), "all below:", all(v < p for v, p in zip(five(u), printed)))
print("the referee's remark: 1 + 1/8 + U + (1/4) 0.170827 =", float(Fr(9, 8) + U + Fr(170827, 10**6) / 4), " with 0.0183225:", float(Fr(9, 8) + Fr(183225, 10**7) + Fr(170827, 10**6) / 4))
# (4) the margins for one prime: 5 and 7
print("prime 5: bound 0.008885 - 1/120 =", 0.008885 - 1 / 120, "; prime 7: bound 0.000992 - 4097/8388608 =", 0.000992 - 4097 / 8388608, "; kappa_7 = 1/2016 =", 1 / 2016, "; sum of the two margins:", 0.008885 - 1 / 120 + 0.000992 - 4097 / 8388608)
# (9) the referee's decoration on Z_75
D = [55, 10, 5, 35, 15, 45, 51, 6, 36, 66, 21]; L = 75; d = 75; r = len(D); S = signs(r); V = allvalues(S, D, L)
ex, v = V[d]; new = ex.copy()
for p in (3, 5):
    e2, v2 = V[d // p]; new &= ~(e2 & (v2 == v))
share = Fr(int((new & ((v - r) % 2 == 0)).sum()), 1 << r)
d0 = 5; cells = {b % d0 for b in D} | {0}
print("Z_75,", sorted(D), ": classes mod 3:", [sum(1 for b in D if b % 3 == t) for t in (0, 1, 2)], " cells of 75 (classes of B modulo 5):", sorted(cells), " P(v_75 new at 75, = r mod 2) =", share, " bound (ii) with k =", len(cells), ":", Fr(1, 2**(len(cells) - 1)) * Fr(1, 4**4), " K_same =", ksame(D, L))
