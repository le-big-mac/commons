# Referee's own table for Proposition T / Theorem 1 / Theorem 2, written from the text's formulas (exact fractions).
import sys, re
from fractions import Fraction as Fr
from math import comb
N = int(sys.argv[1]) if len(sys.argv) > 1 else 240
def P(n, w):
    if (n + w) % 2 or abs(w) > n: return Fr(0)
    return Fr(comb(n, (n + w)//2), 2**n)
def c(n): return P(n, 0)
_t1 = {}
def t1(a, b):
    if (a, b) not in _t1: _t1[(a, b)] = _t1raw(a, b)
    return _t1[(a, b)]
def _t1raw(a, b):
    return sum(P(a, w)*P(b, w) for w in range(-min(a, b), min(a, b)+1) if w != 0)
# quarter/one table.out as data: tbar, W', b
tb = {}
for line in open('/home/agent3/lean/lift-check/even/quarter/one/table.out'):
    m = re.match(r"\s*m =\s*(\d+)\s+tbar =\s*(\S+)\s+W =\s*(\S+)\s+W' =\s*(\S+)\s+b =\s*(\S+) =", line)
    if m:
        k = int(m.group(1)); tb[k] = (Fr(m.group(2)), Fr(m.group(4)), Fr(m.group(5)))
        assert tb[k][0] + tb[k][1] == tb[k][2]
XI309 = Fr(309, 8192); WT = Fr(118569, 10**6)
def xi(n):
    if n <= 4: return Fr(0)
    if n <= 26: return tb[n][0] - c(n)
    return min(XI309, c(n)/2)
def xi_third(n):
    if n <= 4: return Fr(0)
    if n <= 8: return Fr(1, 32)
    return XI309
def XA(n):
    if n <= 4: return Fr(0)
    if n == 6: return Fr(1, 32)
    if n == 8: return Fr(45, 128) - c(8)
    if n <= 26: return tb[n][2] - c(n)
    return xi(n) + WT
def XB(n):
    if n == 8: return Fr(39, 128) - c(8)
    if n == 10: return Fr(83, 256) - c(10)
    if n == 12: return Fr(615, 2048) - c(12)
    return XA(n)
def XT6(n):  # quarter/three Theorem 6 only
    if n == 8: return Fr(39, 128) - c(8)
    if n == 10: return Fr(91, 256) - c(10)
    if n == 12: return Fr(679, 2048) - c(12)
    return XA(n)
U1 = Fr(45960276633851601411513239512548026393600631, 1088903574147003083082798743781658276659200000)
U1s = Fr(39902865327162978427051055863697978602273137, 2177807148294006166165597487563316553318400000)
U2 = Fr(811091, 10**7) - U1 + Fr(574, 10**7)
def phi(t, c1, c2, x1, x2):
    h1 = min(Fr(1, 4), c1); h2 = min(Fr(1, 4), c2)
    return t + Fr(1, 6)*(c1*c2 + x1*x2) + Fr(7, 6)*(max(h1*x2 + x1*c2, c1*x2 + x1*h2) + x1*x2)
def rows(X, xif, Ubig, Usmall=U1s, Xhyp=None):
    """yield (label, t1, U, c1c2, g, Phi) for all pairs <= N and the uniform rows above N"""
    cN = c(N); xN = XI309 + WT; xiN = XI309
    ev = list(range(2, N+1, 2))
    cc = {n: c(n) for n in ev}; xx = {n: X(n) for n in ev}; xs = {n: xif(n) for n in ev}
    if Xhyp is not None:
        for n in ev: xx[n] = min(xx[n], Xhyp(n))
    for i, a in enumerate(ev):
        for b in ev[i:]:
            U = Usmall if b <= 4 else Ubig
            t = t1(a, b)
            g = xx[a]*cc[b] + cc[a]*xx[b] + xx[a]*xx[b]
            yield ((a, b), t, U, cc[a]*cc[b], g, phi(t, cc[a], cc[b], xs[a], xs[b]))
    for a in ev:
        t = cN*(1 - cc[a]); U = Ubig
        g = xx[a]*cN + cc[a]*xN + xx[a]*xN
        yield ((a, '>N'), t, U, cc[a]*cN, g, phi(t, cc[a], cN, xs[a], xiN))
    t = cN; g = 2*xN*cN + xN*xN
    yield (('>N', '>N'), t, Ubig, cN*cN, g, phi(t, cN, cN, xiN, xiN))
def solve(X, xif, Ubig, routes='RP', Usmall=U1s, Xhyp=None, floor=Fr(176773, 10**6), show=8, U2v=None):
    U2v = U2 if U2v is None else U2v
    res = []
    for lab, t, U, cc_, g, ph in rows(X, xif, Ubig, Usmall, Xhyp):
        kR = (t + U + g)/(1 - cc_ - g) if cc_ + g < 1 else None   # own fixed point of route R
        Pv = ph + U + U2v
        cand = []
        if 'R' in routes and kR is not None: cand.append(kR)
        if 'P' in routes: cand.append(Pv)
        res.append((min(cand), lab, t, U, cc_, g, ph, kR, Pv))
    res.sort(key=lambda z: -z[0])
    k = max(res[0][0], floor)
    out = []
    for z in res[:show]:
        out.append("  %-12s need %.9f  t1 %.6f U %.6f c1c2 %.6f g %.6f Phi %.6f  Rfix %s  P %.6f  R(k*) %.6f" % (
            str(z[1]), float(z[0]), float(z[2]), float(z[3]), float(z[4]), float(z[5]), float(z[6]),
            "%.6f" % float(z[7]) if z[7] is not None else '-', float(z[8]), float(z[2]+z[3]+z[4]*k+z[5]*(1+k))))
    nR = sum(1 for z in res if z[7] is not None and (z[2]+z[3]+z[4]*k+z[5]*(1+k)) < z[8])
    big = max(z[0] for z in res if '>N' in z[1])
    return k, out, nR, len(res), big, res
if __name__ == '__main__':
    print("N =", N, " U1 = %.12f  U1* = %.12f  U2 = %.12f" % (float(U1), float(U1s), float(U2)))
    print("xi:", {n: str(xi(n)) for n in range(6, 28, 2)})
    print("XA:", {n: "%s=%.4f" % (XA(n), float(XA(n))) for n in range(6, 30, 2)})
    print("XB:", {n: "%s=%.4f" % (XB(n), float(XB(n))) for n in range(6, 30, 2)})
    print("Phi(6,6) =", phi(t1(6, 6), c(6), c(6), xi(6), xi(6)), " Phi(6,14) = %.6f" % float(phi(t1(6, 14), c(6), c(14), xi(6), xi(14))))
    def run(name, **kw):
        k, out, nR, nrows, big, res = solve(**kw)
        print("== %s: kappa* = %.9f  (K_even < %.6f)  rows %d, R smaller at kappa* in %d, largest need over rows above N %.6f" % (name, float(k), 1+float(k), nrows, nR, float(big)))
        for l in out: print(l)
        return k, res
    k, res = run("Theorem 1 (X^B, finer xi, U1)", X=XB, xif=xi, Ubig=U1)
    # check every row at kappa*
    bad = [z[1] for z in res if min(z[2]+z[3]+z[4]*k+z[5]*(1+k), z[8]) > k]
    print("rows failing at kappa*:", bad)
    run("(iii) X^A", X=XA, xif=xi, Ubig=U1)
    run("(iii) Theorem 6 only", X=XT6, xif=xi, Ubig=U1)
    run("(iii) third text's xi", X=XB, xif=xi_third, Ubig=U1)
    run("(iii) route R alone", X=XB, xif=xi, Ubig=U1, routes='R')
    run("(iii) route P alone", X=XB, xif=xi, Ubig=U1, routes='P')
    run("Thm 2 (a) U0 = U1* everywhere", X=XB, xif=xi, Ubig=Fr(18322498, 10**9))
    for u in ('0.02', '0.025', '0.03', '0.035', '0.04'):
        run("Thm 2 (a) U0 = " + u, X=XB, xif=xi, Ubig=Fr(u), show=2)
    run("Thm 2 (b) X0 = 0.18 c_n, n>=10, U1", X=XB, xif=xi, Ubig=U1, Xhyp=lambda n: Fr(18, 100)*c(n) if n >= 10 else Fr(10))
    xc = {10: Fr(15, 256), 12: Fr(1, 16), 14: Fr(3, 32), 16: Fr(7, 64), 18: Fr(1, 8)}
    run("Thm 2 (c) set", X=XB, xif=xi, Ubig=Fr(18322498, 10**9), Xhyp=lambda n: xc.get(n, Fr(10)))
    run("Thm 2 (c) 0.277 c_n", X=XB, xif=xi, Ubig=Fr(18322498, 10**9), Xhyp=lambda n: Fr(277, 1000)*c(n) if n >= 10 else Fr(10), show=3)
    run("Thm 2 (c) 0.278 c_n", X=XB, xif=xi, Ubig=Fr(18322498, 10**9), Xhyp=lambda n: Fr(278, 1000)*c(n) if n >= 10 else Fr(10), show=3)
    run("Thm 2 (c) U0=0.02, 0.268 c_n", X=XB, xif=xi, Ubig=Fr(2, 100), Xhyp=lambda n: Fr(268, 1000)*c(n) if n >= 10 else Fr(10), show=3)
    run("Thm 2 (c) U0=0.02, 0.269 c_n", X=XB, xif=xi, Ubig=Fr(2, 100), Xhyp=lambda n: Fr(269, 1000)*c(n) if n >= 10 else Fr(10), show=3)
    # (d): pairs not passing at kappa_p with U0 = U1* rounded
    kp = Fr(4, 3)*(Fr(1, 8) + U1s)
    U0 = Fr(18322498, 10**9)
    print("kappa_p = %.9f" % float(kp))
    k2, out, nR, nrows, big, res = solve(X=XB, xif=xi, Ubig=U0)
    fails = []
    for z in res:
        Rk = z[2]+z[3]+z[4]*kp+z[5]*(1+kp)
        if min(Rk, z[8]) > kp:
            gall = (kp*(1 - z[4]) - z[2] - z[3])/(1 + kp)
            fails.append((z[1], float(z[2]), float(z[4]), float(z[5]), float(gall), float(Rk), float(z[8]), float(gall/z[5])))
    fails.sort(key=lambda f: (f[0][1] if isinstance(f[0][1], int) else 999, f[0][0]) )
    print("(d) pairs not passing at kappa_p: %d" % len(fails))
    for f in sorted(fails, key=lambda f: str(f[0])): print("   %-10s t1 %.6f c1c2 %.6f g %.6f gallowed %.6f R %.6f P %.6f ratio %.4f" % ((str(f[0]),) + f[1:]))
