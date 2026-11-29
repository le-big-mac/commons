# compare my table (mytable.py) with every row of the author's final-B-RP-240-full.out, and a few listed claims
import re, sys
from fractions import Fraction as Fr
import mytable as T
k, out, nR, nrows, big, res = T.solve(X=T.XB, xif=T.xi, Ubig=T.U1)
mine = {}
for z in res:
    lab = "(%s, %s)" % (z[1][0] if z[1][0] != '>N' else '>240', z[1][1] if z[1][1] != '>N' else '>240')
    Rk = z[2]+z[3]+z[4]*k+z[5]*(1+k)
    mine[lab] = [float(v) for v in (z[2], z[3], z[4], z[5], z[6], Rk, z[8], min(Rk, z[8]), z[7])]
n = 0; worst = 0; bad = []
for line in open('/home/agent3/lean/lift-check/even/kwall/w3/final-B-RP-240-full.out'):
    m = re.match(r"\((>?\d+), (>?\d+)\)\s+(.*)", line)
    if not m: continue
    lab = "(%s, %s)" % (m.group(1), m.group(2)); vals = [float(v) for v in m.group(3).split()]
    n += 1
    if lab not in mine: bad.append((lab, 'missing')); continue
    for a, b in zip(vals, mine[lab]):
        worst = max(worst, abs(a - b))
        if abs(a - b) > 1.01e-6: bad.append((lab, a, b))
print("author's rows read:", n, " my rows:", len(mine), " largest difference in any of nine columns: %.2e" % worst, " rows differing by more than 1e-6:", bad[:10])
rs = sorted((z[1] for z in res if (z[2]+z[3]+z[4]*k+z[5]*(1+k)) < z[8]), key=str)
print("rows where R(kappa*) < P:", len(rs), rs)
# Theorem 2 (d): least factor f on the proved x_n, n = 10..18, such that g(f) <= g allowed, for the twelve pairs
kp = Fr(4, 3)*(Fr(1, 8) + T.U1s); U0 = Fr(18322498, 10**9)
def gf(a, b, f):
    xa = T.XB(a)*(f if 10 <= a <= 18 else 1); xb = T.XB(b)*(f if 10 <= b <= 18 else 1)
    return xa*T.c(b) + T.c(a)*xb + xa*xb
for (a, b) in [(4, 14), (6, 10), (6, 14), (6, 16), (6, 18), (8, 14), (8, 16), (10, 10), (10, 12), (10, 14), (10, 16), (12, 14)]:
    gall = (kp*(1 - T.c(a)*T.c(b)) - T.t1(a, b) - U0)/(1 + kp)
    lo, hi = Fr(0), Fr(1)
    for _ in range(40):
        mid = (lo + hi)/2
        if gf(a, b, mid) <= gall: lo = mid
        else: hi = mid
    print("  (%d, %d): factor %.4f" % (a, b, float(lo)))
# pairs up to 60 not passing at kappa_p with U0 = 0.02
k2, out, nR, nrows, big, res2 = T.solve(X=T.XB, xif=T.xi, Ubig=Fr(2, 100))
f2 = sorted((z[1] for z in res2 if isinstance(z[1][1], int) and z[1][1] <= 60 and min(z[2]+z[3]+z[4]*kp+z[5]*(1+kp), z[8]) > kp), key=str)
print("U0 = 0.02: pairs up to 60 not passing at kappa_p:", len(f2), f2)
f3 = sorted((z[1] for z in res2 if min(z[2]+z[3]+z[4]*kp+z[5]*(1+kp), z[8]) > kp), key=str)
print("U0 = 0.02: all rows (N = %d) not passing at kappa_p:" % T.N, len(f3))
