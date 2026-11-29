# Referee copy F2: the table of Theorem 3 and the conditions of Theorem 6 of p3/result.md,
# written from the texts' formulas (combination-wall.md, W3 result.final.md, W1 result.final.md),
# exact fractions. Not from table_s.py / layer.py / combine_all.py.
import sys
from fractions import Fraction as Fr
from math import comb

N = 240

def c(n):
    return Fr(comb(n, n // 2), 2 ** n)

def Pn(n, w):
    if (n + w) % 2 or abs(w) > n:
        return Fr(0)
    return Fr(comb(n, (n + w) // 2), 2 ** n)

def t1(n1, n2):
    m = min(n1, n2)
    return sum(Pn(n1, w) * Pn(n2, w) for w in range(-m, m + 1) if w != 0)

# xi(n): quarter/one rec3-240.out lines "xi =" (fractions up to 24), 26 from "t_m <=" (W1 quotes 65153/2097152)
XI = {2: Fr(0), 4: Fr(0), 6: Fr(1, 32), 8: Fr(1, 32), 10: Fr(19, 512), 12: Fr(9, 256), 14: Fr(309, 8192),
      16: Fr(297, 8192), 18: Fr(1229, 32768), 20: Fr(4623, 131072), 22: Fr(71395, 2097152),
      24: Fr(33737, 1048576), 26: Fr(65153, 2097152)}
# W'(n), quarter/one table.out
WP = {14: Fr(367, 4096), 16: Fr(119, 1024), 18: Fr(961, 8192), 20: Fr(3869, 32768), 22: Fr(3877, 32768),
      24: Fr(7763, 65536), 26: Fr(248587, 2097152)}
TAILW = Fr(118569, 10 ** 6)

def xi(n):
    if n in XI:
        return XI[n]
    return min(Fr(309, 8192), c(n) / 2)     # W3, "Constants": min(309/8192, c_n/2) beyond 26

def XB(n):                                  # W3's table X_n^B
    if n <= 4: return Fr(0)
    if n in (6, 8): return Fr(1, 32)
    if n == 10: return Fr(5, 64)
    if n == 12: return Fr(153, 2048)
    if n <= 26: return XI[n] + WP[n]
    return xi(n) + TAILW

# W1 Theorem 6
XW1 = {10: Fr(17, 256), 12: Fr(63, 1024), 14: Fr(289, 4096), 16: Fr(631, 8192), 18: Fr(10659, 131072),
       20: Fr(24421, 262144), 22: Fr(96611, 1048576), 24: Fr(812941, 8388608), 26: Fr(3232973, 33554432),
       28: Fr(12892379, 134217728), 30: Fr(53795249, 536870912)}

def xstar(n):
    if n <= 4: return Fr(0)
    if n in (6, 8): return Fr(1, 32)
    if n <= 30: return min(XW1[n], XB(n))
    return XB(n)

def hstar(n):
    if n == 2: return Fr(0)
    if n <= 46: return c(n - 2) / 2
    return c(n)

def ystar(n, sy):
    if n <= 8: return Fr(0)
    return min(sy, xstar(n))

U1S = Fr(39902865327162978427051055863697978602273137, 2177807148294006166165597487563316553318400000)
U1 = Fr(45960276633851601411513239512548026393600631, 1088903574147003083082798743781658276659200000)
U2 = Fr(811091, 10 ** 7) - U1 + Fr(574, 10 ** 7)
FLOOR = Fr(176773, 10 ** 6)

def phi(c1, c2, x1, x2, t):
    h1, h2 = min(Fr(1, 4), c1), min(Fr(1, 4), c2)
    return t + Fr(1, 6) * (c1 * c2 + x1 * x2) + Fr(7, 6) * (max(h1 * x2 + x1 * c2, c1 * x2 + x1 * h2) + x1 * x2)

def rows(sy, useD=True):
    """yield (label, n1, n2, t1, zeta, g, Phi, gprod, gD) for all 7381 rows."""
    cc = {n: c(n) for n in range(2, N + 1, 2)}
    xs = {n: xstar(n) for n in range(2, N + 1, 2)}
    hs = {n: hstar(n) for n in range(2, N + 1, 2)}
    ys = {n: ystar(n, sy) for n in range(2, N + 1, 2)}
    xis = {n: xi(n) for n in range(2, N + 1, 2)}
    out = []
    for n1 in range(2, N + 1, 2):
        for n2 in range(n1, N + 1, 2):
            c1, c2, x1, x2 = cc[n1], cc[n2], xs[n1], xs[n2]
            t = t1(n1, n2)
            gprod = x1 * c2 + c1 * x2 + x1 * x2
            def lemD(a, b):  # a = s, b = e
                return xs[a] * cc[b] + xs[a] * xs[b] + hs[a] * xs[b] + (cc[a] - hs[a]) * ys[b]
            gD = max(lemD(n1, n2), lemD(n2, n1))
            g = min(gprod, gD) if useD else gprod
            out.append(((n1, n2), t, c1 * c2, g, phi(c1, c2, xis[n1], xis[n2], t), gprod, gD))
    # rows with a size above N (W3, proof of Theorem 1 and Proposition T)
    cN = cc[N]
    xbig = Fr(309, 8192) + TAILW
    xibig = Fr(309, 8192)
    for n1 in range(2, N + 1, 2):
        c1, x1 = cc[n1], xs[n1]
        t = cN * (1 - c1)
        gprod = x1 * cN + c1 * xbig + x1 * xbig
        out.append(((n1, '>240'), t, c1 * cN, gprod, phi(c1, cN, xis[n1], xibig, t), gprod, gprod))
    t = cN
    gprod = 2 * xbig * cN + xbig * xbig
    out.append((('>240', '>240'), t, cN * cN, gprod, phi(cN, cN, xibig, xibig, t), gprod, gprod))
    return out

def small(lab):
    n1, n2 = lab
    return isinstance(n2, int) and n1 + n2 <= 8

def analyse(name, sy, Usmall, Ubig, s_for_K3=None, T3S=None, extra=True):
    R = rows(sy)
    assert len(R) == 7381
    res = []
    maxslope = Fr(0)
    for lab, t, z, g, Ph, gp, gD in R:
        U = Usmall if small(lab) else Ubig
        slope = z + g
        maxslope = max(maxslope, slope)
        assert slope < 1
        kR = (t + U + g) / (1 - slope)      # fixed point of route R
        P = Ph + U + U2
        res.append((min(kR, P), lab, 'R' if kR <= P else 'P', kR, P, t, U, z, g, gp, gD))
    res.sort(key=lambda r: -r[0])
    kstar = max(FLOOR, res[0][0])
    print(f"== {name}: y-bound {float(sy):.9f}  U(small) {float(Usmall):.12f}  U(big) {float(Ubig):.12f}")
    print(f"   rows {len(res)}; largest slope zeta+g {float(maxslope):.6f}")
    print(f"   kappa* = {float(kstar):.15f}  binding {res[0][1]} route {res[0][2]}; floor binds {kstar == FLOOR}")
    for r in res[:8]:
        print(f"     {str(r[1]):14s} passes from {float(r[0]):.12f} route {r[2]}  kR {float(r[3]):.9f} P {float(r[4]):.9f}"
              f"  t1 {float(r[5]):.6f} U {float(r[6]):.7f} c1c2 {float(r[7]):.6f} g {float(r[8]):.6f} (prod {float(r[9]):.6f}, D {float(r[10]):.6f})")
    return res, kstar

def Rat(res_row, kappa):
    (_, lab, _, kR, P, t, U, z, g, gp, gD) = res_row
    return t + U + z * kappa + g * (1 + kappa), P

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'W':
        # (a) Theorem W as it stands: U_1* small, 0.0218474 otherwise, y* = min(0.014671, x*)
        res, k = analyse('Theorem W', Fr(14671, 10 ** 6), U1S, Fr(218474, 10 ** 7))
        kp = Fr(4, 3) * (Fr(1, 8) + U1S)
        print(f"   kappa_p = {float(kp):.15f}; kappa* == kappa_p: {k == kp}")
        fails = 0
        with open(sys.argv[2], 'w') as f:
            for r in sorted(res, key=lambda r: r[1].__repr__()):
                Rv, P = Rat(r, kp)
                if min(Rv, P) > kp: fails += 1
                f.write(f"{r[1]} t1 {float(r[5]):.6f} U {float(r[6]):.7f} c1c2 {float(r[7]):.6f} g {float(r[8]):.6f} R {float(Rv):.7f} P {float(P):.7f}\n")
        print("   rows failing at kappa_p:", fails)
        for lab in [(2, 2), (6, 10), (6, 6), (2, 10), (4, 6), (10, 10)]:
            r = [x for x in res if x[1] == lab][0]
            Rv, P = Rat(r, kp)
            print(f"     {lab}: R(kappa_p) {float(Rv):.7f}  P {float(P):.7f}")
