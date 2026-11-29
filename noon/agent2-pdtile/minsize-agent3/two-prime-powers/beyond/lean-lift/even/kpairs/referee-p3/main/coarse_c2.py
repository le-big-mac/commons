# Coarse check of (C1)-(C3) of Theorem 6 at s = 0.014671 from the REFEREED table of rows of Theorem W
# (kwall/mine/combine_all.rows.out: t1, U, c1c2, g, P printed with 6-7 places), with U replaced by s + T3.
# At s = 0.014671 y*(10..) = min(s, x*) is as in Theorem W, so t1, c1c2, g, Phi are the same rows.
import re, sys
from fractions import Fraction as Fr
rows_file = sys.argv[1]
s = Fr(14671, 1000000)
T3S = Fr(8080433602703012981967847938654442643360637, 2177807148294006166165597487563316553318400000)
T3A = Fr(7878445741144746490332284148576579975744381, 1088903574147003083082798743781658276659200000)
kap = Fr(188038919640, 10**12); kap3 = Fr(176773, 10**6)
pat = re.compile(r"^\s*\((.+?)\)\s+t1 (\S+) U (\S+) c1c2 (\S+) g (\S+) Phi (\S+)\s+R (\S+)\s+P (\S+)")
n = 0; fail = []; near = []; worst = None; maxK3 = 0; byroute = {"R": 0, "P": 0}; kindU = {}
pad = 2e-6
for line in open(rows_file):
    m = pat.match(line)
    if not m: continue
    n += 1
    name = m.group(1); t1, U, z, g, Phi, R, P = [float(x) for x in m.groups()[1:]]
    kindU[m.group(3)] = kindU.get(m.group(3), 0) + 1
    Unew = float(s + (T3S if abs(U - 0.0183225) < 1e-9 else T3A))
    if name.strip() == "2, 2":
        r22 = float(s) + 0.125 + float(T3S) + float(kap3) / 4
        R22 = t1 + Unew + z * float(kap) + g * (1 + float(kap))
        print("row (2,2): s+1/8+T3S+k3/4 = %.9f ; R_(2,2)(kappa) = %.9f ; 1/8+T3S+k3/4 = %.9f <= k3 %s" % (r22, R22, r22 - float(s), r22 - float(s) <= float(kap3)))
        continue
    Rn = t1 + Unew + z * float(kap) + g * (1 + float(kap)); Pn = P - U + Unew
    rho = min(Rn, Pn); byroute["R" if Rn <= Pn else "P"] += 1
    if rho > float(kap) + pad: fail.append((name, rho))
    elif rho > float(kap) - pad: near.append((name, rho))
    if worst is None or rho > worst[1]: worst = (name, rho)
    maxK3 = max(maxK3, rho - float(s))
print("rows read:", n, " kinds of U in the file:", kindU)
print("rows other than (2,2) with rho > kappa + 2e-6 (fail):", len(fail), fail[:5])
print("rows within 2e-6 of kappa (not decided at this precision):", near)
print("largest rho: %s %.7f ; largest rho - s: %.7f (kappa_3 = 0.176773)" % (worst[0], worst[1], maxK3))
print("smaller route: R in %d rows, P in %d rows" % (byroute["R"], byroute["P"]))
# the row (6,10) exactly, from the combination text's inputs (W1's Lemma D: 111/4096)
t1 = Fr(3915, 32768); z = Fr(315, 4096); g = Fr(111, 4096)
for nameU, U in (("s + T3A", s + T3A), ("W2's 0.0218474", Fr(218474, 10**7))):
    fp = (t1 + U + g) / (1 - z - g)
    print("row (6,10) fixed point with U = %s: %.12f" % (nameU, float(fp)))
print("C3: 1/8 + T3S + k3/4 = %.12f <= k3: %s ; s + that = %.12f <= kappa: %s" % (float(Fr(1,8)+T3S+kap3/4), Fr(1,8)+T3S+kap3/4 <= kap3, float(s+Fr(1,8)+T3S+kap3/4), s+Fr(1,8)+T3S+kap3/4 <= kap))
print("(6,10) exact: R(kappa) <= kappa:", t1 + s + T3A + z*kap + g*(1+kap) <= kap, " margin %.3e" % float(kap - (t1 + s + T3A + z*kap + g*(1+kap))))
