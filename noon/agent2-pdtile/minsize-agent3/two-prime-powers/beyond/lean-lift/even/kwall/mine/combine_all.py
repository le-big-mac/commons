"""agent3, 28 November 2026, late evening.  The three wall texts put together, by me, as returned and UNREFEREED:
W3's two routes (its Theorem R with a bound g for P(G); its Theorem P), W1's bounds for x_n (its Theorems 5, 6) and
its Lemma D for P(G), W2's constant for u_A.  Exact fractions.  Read by nobody.  Uses W3's module layer.py as it is.
usage: combine_all.py [crude|D] [U2w2 as a fraction | none] [full]   (full: every row, at kappa_p)"""
import sys
sys.path.insert(0, '/home/agent3/lean/lift-check/even/kwall/w3')
from fractions import Fraction as Fr
from layer import c, t1, xi, X, U1, U1S, U2, KE2, K1B, XI_ALL, WP_INF
mode = sys.argv[1] if len(sys.argv) > 1 else 'D'
UW2 = None if len(sys.argv) < 3 or sys.argv[2] == 'none' else Fr(sys.argv[2])
N = 240
XW1 = {10: Fr(17,256), 12: Fr(63,1024), 14: Fr(289,4096), 16: Fr(631,8192), 18: Fr(10659,131072), 20: Fr(24421,262144),
       22: Fr(96611,1048576), 24: Fr(812941,8388608), 26: Fr(3232973,33554432), 28: Fr(12892379,134217728), 30: Fr(53795249,536870912)}   # 26 to 30: the exact fractions of W1's referee (the text as returned had decimals rounded to nearest)
def xs(n):
    if n <= 4: return Fr(0)
    if n in (6, 8): return Fr(1,32)
    return min(XW1[n], X(n,'B')) if n in XW1 else X(n,'B')
def ys(n): return Fr(0) if n <= 8 else min(Fr(14671,10**6), xs(n))
def hs(n):
    if n == 2: return Fr(0)
    return c(n-2)/2 if n <= 46 else c(n)      # W1's Lemma C to 46; beyond, the trivial h <= c_n
def g_crude(n1,n2): return xs(n1)*c(n2) + c(n1)*xs(n2) + xs(n1)*xs(n2)
def g_D(n1,n2):
    def one(s,d): return xs(s)*c(d) + xs(s)*xs(d) + hs(s)*xs(d) + (c(s)-hs(s))*ys(d)
    return max(one(n1,n2), one(n2,n1))
def U(n1,n2):
    if UW2 is None: return U1S if max(n1,n2) <= 4 else U1
    return U1S if n1 + n2 <= 8 else UW2
A6 = Fr(1,6)
def Phi(tt,c1,c2,y1,y2):
    h1,h2 = min(Fr(1,4),c1), min(Fr(1,4),c2)
    return tt + A6*(c1*c2+y1*y2) + (1+A6)*(max(h1*y2+y1*c2, c1*y2+y1*h2) + y1*y2)
def row(n1,n2):
    g = g_crude(n1,n2); 
    if mode == 'D': g = min(g, g_D(n1,n2))
    return dict(t=t1(n1,n2), U=U(n1,n2), cc=c(n1)*c(n2), g=g, Phi=Phi(t1(n1,n2),c(n1),c(n2),xi(n1),xi(n2)))
cN = c(N); XINF = XI_ALL + WP_INF
def row_inf(n1):
    if n1 is None: c1,x1,y1,tt = cN,XINF,XI_ALL,cN
    else: c1,x1,y1,tt = c(n1),xs(n1),xi(n1),cN*(1-c(n1))
    c2,x2,y2 = cN,XINF,XI_ALL
    return dict(t=tt, U=(U1 if UW2 is None else UW2), cc=c1*c2, g=x1*c2+c1*x2+x1*x2, Phi=Phi(tt,c1,c2,y1,y2))
ROWS = {(a,b): row(a,b) for a in range(2,N+1,2) for b in range(a,N+1,2)}
ROWS.update({(a,'>%d'%N): row_inf(a) for a in range(2,N+1,2)}); ROWS[('>%d'%N,'>%d'%N)] = row_inf(None)
def Rv(p,k): return p['t'] + p['U'] + p['cc']*k + p['g']*(1+k)
def Pv(p): return p['Phi'] + p['U'] + U2
def rho(p,k): return min(Rv(p,k), Pv(p), K1B)
kap = Fr(248953,10**6)
for it in range(1000):
    r = max(rho(p,kap) for p in ROWS.values())
    new = max(KE2, r); new = Fr(int(new*10**12)+1, 10**12)
    if new >= kap: break
    kap = new
chk = max(rho(p,kap) for p in ROWS.values()); assert chk <= kap and kap >= KE2
print('mode', mode, '; U for larger layers:', 'first text U_1 = %.7f' % float(U1) if UW2 is None else "W2's %.7f" % float(UW2))
import math
print('kappa* <= %s (exact, rounded up at the twelfth place)   K_even < %.6f   (max over all %d rows of min(R, P) at kappa* = %.12f)' % (str(kap), math.floor((1+kap)*10**6+1)/10**6, len(ROWS), float(chk)))
kp = Fr(4,3)*(Fr(1,8)+U1S)
worst = max(rho(p,kp) for p in ROWS.values()); nfail = sum(1 for p in ROWS.values() if rho(p,kp) > kp)
print('fixed point of pairs kappa_p = (4/3)(1/8 + U_1*) = %.15f (exact fraction used); at kappa_p itself: rows that do not pass: %d of %d; largest min(R, P) - kappa_p = %.3e; rows with equality: %s'
      % (float(kp), nfail, len(ROWS), float(worst-kp), [str(k) for k,p in ROWS.items() if rho(p,kp) == kp]))
print('largest slope zeta + g over all rows: %.6f' % max(float(p['cc']+p['g']) for p in ROWS.values()))
FULL = len(sys.argv) > 3 and sys.argv[3] == 'full'
if FULL: print('ALL ROWS at kappa_p (pair; t1; U; zeta = c1c2; g; Phi; R(kappa_p); P), sorted by min(R, P):')
KSHOW = kp if FULL else kap
for k,p in sorted(ROWS.items(), key=lambda kv: -rho(kv[1],KSHOW))[:(len(ROWS) if FULL else 8)]:
    print('  %-14s t1 %.6f U %.7f c1c2 %.6f g %.6f Phi %.6f  R %.7f  P %.7f' % (str(k).replace("'",''), float(p['t']), float(p['U']), float(p['cc']), float(p['g']), float(p['Phi']), float(Rv(p,KSHOW)), float(Pv(p))))
