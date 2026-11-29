# Referee copy F2: the row (6,10) by hand, the crossing s, and one remark (U of Theorem W kept for the bound of K_same - 1).
from fractions import Fraction as Fr
from mytable import c, t1, xstar, hstar, ystar, U2, FLOOR, U1S, rows, small
from p3check import NO3, R1S, R1A, REST
T3S, T3A = R1S + REST, R1A + REST
s = Fr(14671, 10**6)
t = t1(6, 10); z = c(6) * c(10)
def lemD(a, b, sy):
    return xstar(a) * c(b) + xstar(a) * xstar(b) + hstar(a) * xstar(b) + (c(a) - hstar(a)) * ystar(b, sy)
print("row (6,10): t1 =", t, float(t), "; zeta = c6*c10 =", z, float(z))
print("  x*(6), x*(10) =", xstar(6), xstar(10), "; h*(6), h*(10) =", hstar(6), hstar(10), "; c6, c10 =", c(6), c(10))
print("  Lemma D, s=10,e=6:", lemD(10, 6, s), float(lemD(10, 6, s)), "; s=6,e=10 (with y*(10) = s):", float(lemD(6, 10, s)), "; product:", float(xstar(6)*c(10)+c(6)*xstar(10)+xstar(6)*xstar(10)))
g = min(max(lemD(10, 6, s), lemD(6, 10, s)), xstar(6)*c(10)+c(6)*xstar(10)+xstar(6)*xstar(10))
print("  g =", g, float(g), "; independent of y*(10) while y*(10) <=", float((lemD(10, 6, s) - (lemD(6, 10, Fr(0)))) / (c(6) - hstar(6))))
for nm, U in (("Theorem W: W2's 0.0218474", Fr(218474, 10**7)), ("s = NO3: NO3 + T3A", NO3 + T3A), ("s = 0.014671: s + T3A", s + T3A)):
    kR = (t + U + g) / (1 - z - g)
    print(f"  fixed point of route R with U = {nm} = {float(U):.10f}: {float(kR):.12f}")
print("  slope of the fixed point in s: 1/(1 - zeta - g) =", float(1 / (1 - z - g)))
# crossing: theta(s) (row (6,10)) = s + 1/8 + T3S + FLOOR/4
a = (t + T3A + g) / (1 - z - g); b = 1 / (1 - z - g)        # theta = a + b s (row (6,10) only)
rhs0 = Fr(1, 8) + T3S + FLOOR / 4
scross = (rhs0 - a) / (b - 1)
print("crossing of the (6,10) fixed point with s + 1/8 + T3S + 0.176773/4: s =", float(scross), "; 1/8 + T3S + 0.176773/4 =", float(rhs0))
# remark: for the bound of K_same - 1 keep also Theorem W's U (u_A < U_1* or 0.0218474); for K_3 the new U - s
R = rows(s)
best = Fr(0); who = None
for lab, tt, zz, gg, Ph, gp, gD in R:
    if lab == (2, 2): continue
    Un = s + (T3S if small(lab) else T3A)
    Uw = U1S if small(lab) else Fr(218474, 10**7)
    U = min(Un, Uw)
    need = min((tt + U + gg) / (1 - zz - gg), Ph + U + U2)
    if need > best: best, who = need, lab
kap = max(best, s + rhs0, FLOOR)
print("remark: theta with U = min(Theorem W's U, s + T3) for the bound of K_same - 1:", float(best), who, "; kappa =", float(kap))
bad = 0
for lab, tt, zz, gg, Ph, gp, gD in R:
    if lab == (2, 2): continue
    Un = s + (T3S if small(lab) else T3A)
    rho3 = min(tt + Un + zz * kap + gg * (1 + kap), Ph + Un + U2) - s
    if rho3 > FLOOR: bad += 1
print("   rows where the K_3 bound (new U, at this kappa) exceeds 0.176773:", bad)
