# Referee copy F2: what the number of Theorem 6 needs (T3S only in the row (2,2)?), routes at the final kappa, Theorem L's number.
from fractions import Fraction as Fr
from decimal import Decimal, getcontext
from mytable import rows, small, U2, FLOOR
from p3check import NO3, R1S, R1A, REST
T3S, T3A = R1S + REST, R1A + REST
getcontext().prec = 30
print("sqrt(2/pi)*1.188039 =", (Decimal(2) / Decimal("3.14159265358979323846264338328")).sqrt() * Decimal("1.188039"))
for sname, s, kap in (("0.014671", Fr(14671, 10**6), Fr(188038919640, 10**12)), ("0.0100", Fr(1, 100), Fr(182903603146, 10**12)),
                      ("0.0089", Fr(89, 10**4), Fr(181803603146, 10**12)), ("0.008334", Fr(8334, 10**6), Fr(181237603146, 10**12))):
    R = rows(s)
    nR = nP = nboth = 0; fail_T3A = []; worst_big = Fr(0); maxK3 = Fr(0)
    for lab, t, z, g, Ph, gp, gD in R:
        if lab == (2, 2): continue
        U = s + (T3S if small(lab) else T3A)
        Rk = t + U + z * kap + g * (1 + kap); P = Ph + U + U2
        pr, pp = Rk <= kap, P <= kap
        nR += pr and not pp; nP += pp and not pr; nboth += pr and pp
        assert pr or pp
        maxK3 = max(maxK3, min(Rk, P) - s)
        if not isinstance(lab[1], int): worst_big = max(worst_big, min(Rk, P))
        # the same row with T3A in place of T3S (does the number need T3S outside the row (2,2)?)
        Ua = s + T3A
        if min(t + Ua + z * kap + g * (1 + kap), Ph + Ua + U2) > kap: fail_T3A.append(lab)
    print(f"s = {sname}, kappa = {float(kap):.12f}: rows other than (2,2): pass by R only {nR}, by P only {nP}, by both {nboth}; largest row with a size above 240: {float(worst_big):.6f}; largest rho - s: {float(maxK3):.9f}; rows failing if T3A is used in every row but (2,2): {fail_T3A}")
