# Remark 6a at s = 0.014671, from the refereed rows of Theorem W (six-place inputs) and exact top rows.
import re, sys
from fractions import Fraction as Fr
s = Fr(14671, 10**6)
T3S = Fr(8080433602703012981967847938654442643360637, 2177807148294006166165597487563316553318400000)
T3A = Fr(7878445741144746490332284148576579975744381, 1088903574147003083082798743781658276659200000)
U1 = Fr(39902865327162978427051055863697978602273137, 2177807148294006166165597487563316553318400000)
UW2 = Fr(218474, 10**7); k3 = Fr(176773, 10**6)
t1 = Fr(3915, 32768); z = Fr(315, 4096); g = Fr(111, 4096)
kap = (t1 + UW2 + g) / (1 - z - g)
print("kappa = fixed point of (6,10) with W2's constant: %.12f  (< 0.187974: %s)" % (float(kap), kap < Fr(187974, 10**6)))
print("min(s+T3, U_W): s+T3S > U_1*: %s ; s+T3A > 0.0218474: %s" % (s + T3S > U1, s + T3A > UW2))
print("row (2,2): 1/8 + U_1* + k3/4 = %.12f <= kappa: %s ; K_3 bound 1/8 + T3S + k3/4 = %.12f <= k3: %s" % (float(Fr(1,8)+U1+k3/4), Fr(1,8)+U1+k3/4 <= kap, float(Fr(1,8)+T3S+k3/4), Fr(1,8)+T3S+k3/4 <= k3))
print("row (6,10): K_3 bound R(kappa) - s with U = s + T3A: %.9f" % float(t1 + T3A + z*kap + g*(1+kap)))
pat = re.compile(r"^\s*\((.+?)\)\s+t1 (\S+) U (\S+) c1c2 (\S+) g (\S+) Phi (\S+)\s+R (\S+)\s+P (\S+)")
n = 0; fail = []; near = []; mx = ("", 0); mk3 = ("", 0); pad = 2e-6; K = float(kap)
for line in open(sys.argv[1]):
    m = pat.match(line)
    if not m: continue
    n += 1; name = m.group(1).strip()
    t, U, zz, gg, Phi, R, P = [float(x) for x in m.groups()[1:]]
    if name == "2, 2": continue
    small = abs(U - 0.0183225) < 1e-9
    UWr = float(U1) if small else float(UW2); T3 = float(T3S) if small else float(T3A)
    Rw = t + UWr + zz * K + gg * (1 + K); Pw = P - U + UWr          # bounds for K_same - 1 (U = U_W, the smaller at this s)
    rho = min(Rw, Pw)
    R3 = t + T3 + zz * K + gg * (1 + K); P3 = P - U + T3             # bounds for K_3 (U = s + T3, minus s)
    b3 = min(R3, P3)
    if rho > K + pad: fail.append((name, rho))
    elif rho > K - pad: near.append((name, round(rho, 9)))
    if rho > mx[1]: mx = (name, rho)
    if b3 > mk3[1]: mk3 = (name, b3)
print("rows read:", n, "; rows other than (2,2) above kappa + 2e-6:", len(fail), fail[:4], "; within 2e-6:", near)
print("largest bound for K_same - 1 over the other rows: %s %.7f ; largest bound for K_3: %s %.7f (floor 0.176773)" % (mx[0], mx[1], mk3[0], mk3[1]))
