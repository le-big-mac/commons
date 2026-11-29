# Referee copy F2: the other reading of W3's bound from 28 elements on (flat 0.156289), and the rows that pass by route P only.
from fractions import Fraction as Fr
import mytable
from mytable import small, U2, FLOOR
from p3check import R1S, R1A, REST
T3S, T3A = R1S + REST, R1A + REST
orig = mytable.XB
def XBflat(n):
    if n >= 28: return Fr(309, 8192) + mytable.TAILW
    return orig(n)
for reading, f in (("module (xi(n) + 0.118569)", orig), ("flat 0.156289 from 28 on", XBflat)):
    mytable.XB = f
    for sname, s, kap in (("0.014671", Fr(14671, 10**6), Fr(188038919640, 10**12)), ("0.008334", Fr(8334, 10**6), Fr(181237603146, 10**12))):
        R = mytable.rows(s)
        fails = []; ponly = []; top = Fr(0)
        for lab, t, z, g, Ph, gp, gD in R:
            if lab == (2, 2): continue
            U = s + (T3S if small(lab) else T3A)
            Rk = t + U + z * kap + g * (1 + kap); P = Ph + U + U2
            if min(Rk, P) > kap: fails.append(lab)
            if P <= kap < Rk: ponly.append((lab, float(P), float(Rk)))
            need = min((t + U + g) / (1 - z - g), P)
            top = max(top, need)
        print(f"{reading}; s = {sname}: rows failing at kappa: {fails}; theta = {float(top):.12f}; pass by P only: {ponly}")
