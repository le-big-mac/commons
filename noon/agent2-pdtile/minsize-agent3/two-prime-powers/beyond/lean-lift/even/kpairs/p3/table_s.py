"""Role P3.  The table of kwall/combination-wall.md with s := K' - 1 as a parameter (K' any upper bound for K_same on moduli prime to 3).
After agent3's `kwall/mine/combine_all.py` (copied and changed): W3's two routes, W1's bounds x*, h*, y* and its Lemma D, W2's weights.
Changes:  U(n1, n2) = s + T3S (n1 + n2 <= 8) or s + T3A (otherwise), T3 = the weights of the patterns 3m + the whole allowance;
          y*(n) = min(s, x*(n)) for n >= 10 (W1's Lemma B: y <= K_same(B mod M_0) - 1);
          the fixed point is computed exactly: a row passes at kappa iff kappa >= min(kappa_R(row), P(row)), kappa_R = (t + U + g)/(1 - zeta - g).
usage: table_s.py S [J]     S a fraction;  J: for the row (2, 2) take U = s + s/4 (Proposition 4, uncrossed first layers of two pairs ONLY)
Exact fractions.  Uses W3's module layer.py (copied here unchanged)."""
import sys, math
from fractions import Fraction as Fr
from layer import c, t1, xi, X, U2, KE2, K1B, XI_ALL, WP_INF
s = Fr(sys.argv[1]); JOINT = len(sys.argv) > 2 and sys.argv[2] == 'J'

exec(open('parts_values.py').read())       # NO3, R1S, R1A, REST as exact fractions (written by parts.py's output, see mkparts)
T3S = R1S + REST; T3A = R1A + REST
N = 240
XW1 = {10: Fr(17,256), 12: Fr(63,1024), 14: Fr(289,4096), 16: Fr(631,8192), 18: Fr(10659,131072), 20: Fr(24421,262144),
       22: Fr(96611,1048576), 24: Fr(812941,8388608), 26: Fr(3232973,33554432), 28: Fr(12892379,134217728), 30: Fr(53795249,536870912)}
def xs(n):
    if n <= 4: return Fr(0)
    if n in (6, 8): return Fr(1,32)
    return min(XW1[n], X(n,'B')) if n in XW1 else X(n,'B')
def ys(n): return Fr(0) if n <= 8 else min(s, xs(n))
def hs(n):
    if n == 2: return Fr(0)
    return c(n-2)/2 if n <= 46 else c(n)
def g_crude(n1,n2): return xs(n1)*c(n2) + c(n1)*xs(n2) + xs(n1)*xs(n2)
def g_D(n1,n2):
    def one(a,d): return xs(a)*c(d) + xs(a)*xs(d) + hs(a)*xs(d) + (c(a)-hs(a))*ys(d)
    return max(one(n1,n2), one(n2,n1))
def U(n1,n2):
    if JOINT and (n1, n2) == (2, 2): return s + s/4
    return s + (T3S if n1 + n2 <= 8 else T3A)
A6 = Fr(1,6)
def Phi(tt,c1,c2,y1,y2):
    h1,h2 = min(Fr(1,4),c1), min(Fr(1,4),c2)
    return tt + A6*(c1*c2+y1*y2) + (1+A6)*(max(h1*y2+y1*c2, c1*y2+y1*h2) + y1*y2)
def row(n1,n2):
    return dict(t=t1(n1,n2), U=U(n1,n2), cc=c(n1)*c(n2), g=min(g_crude(n1,n2), g_D(n1,n2)), Phi=Phi(t1(n1,n2),c(n1),c(n2),xi(n1),xi(n2)))
cN = c(N); XINF = XI_ALL + WP_INF
def row_inf(n1):
    if n1 is None: c1,x1,y1,tt = cN,XINF,XI_ALL,cN
    else: c1,x1,y1,tt = c(n1),xs(n1),xi(n1),cN*(1-c(n1))
    c2,x2,y2 = cN,XINF,XI_ALL
    return dict(t=tt, U=s + T3A, cc=c1*c2, g=x1*c2+c1*x2+x1*x2, Phi=Phi(tt,c1,c2,y1,y2))
ROWS = {(a,b): row(a,b) for a in range(2,N+1,2) for b in range(a,N+1,2)}
ROWS.update({(a,'>%d'%N): row_inf(a) for a in range(2,N+1,2)}); ROWS[('>%d'%N,'>%d'%N)] = row_inf(None)
def kR(p):
    assert p['cc'] + p['g'] < 1
    return (p['t'] + p['U'] + p['g']) / (1 - p['cc'] - p['g'])
def Pv(p): return p['Phi'] + p['U'] + U2
def Rv(p,k): return p['t'] + p['U'] + p['cc']*k + p['g']*(1+k)
thr = {k: min(kR(p), Pv(p), K1B) for k, p in ROWS.items()}
kap = max(KE2, max(thr.values()))
assert all(min(Rv(p,kap), Pv(p), K1B) <= kap for p in ROWS.values())          # every row passes at kappa*
top = sorted(thr.items(), key=lambda kv: -kv[1])[:6]
kp = Fr(4,3)*(Fr(1,8) + U(2,2))
print('s = %s = %.6f%s:  kappa*(s) = %.12f   K_even <= 1 + kappa* < %.6f;   rows: %d;  binding row: %s by route %s;  (4/3)(1/8 + U(2,2)) = %.12f, equal to kappa*: %s;  floor 0.176773 binds: %s'
      % (sys.argv[1], float(s), ' [row (2,2) with U = 5s/4: UNCROSSED first layers of two pairs only]' if JOINT else '', float(kap), math.floor((1+kap)*10**6+1)/10**6, len(ROWS),
         str(top[0][0]).replace("'", ''), 'R' if kR(ROWS[top[0][0]]) <= Pv(ROWS[top[0][0]]) else 'P', float(kp), kp == kap, kap == KE2))
print('   U(2,2) = %.7f; U for n1 + n2 <= 8: %.7f; U beyond: %.7f; y*(10) = %.6f' % (float(U(2,2)), float(s + T3S), float(s + T3A), float(ys(10))))
print('   next rows (the least kappa at which each passes; its route; R at kappa*; P):')
for k, v in top:
    p = ROWS[k]
    print('     %-12s %.6f  %s   t1 %.6f U %.7f c1c2 %.6f g %.6f   R(kappa*) %.6f  P %.6f' % (str(k).replace("'", ''), float(v), 'R' if kR(p) <= Pv(p) else 'P', float(p['t']), float(p['U']), float(p['cc']), float(p['g']), float(Rv(p,kap)), float(Pv(p))))

# ---------- the form with K_3 (Theorem 6 of my text): K_3(D) := K_same(D) - K_same(D mod M_0) ----------
# conditions: kappa bounds K_same - 1 and kappa3 bounds K_3, for every decoration:
#   not of shape (1b):            K_3 <= K_same - 1 < 0.176773
#   rows other than (2, 2):       K_same - 1 <= min(R(kappa), P),  K_3 <= min(R(kappa), P) - s
#   row (2, 2):                   K_3 <= 1/8 + T3S + kappa3/4,     K_same - 1 <= s + that  (and <= R(kappa))
def solve_K3(T22):
    def others(kap):
        oK = {k: min(Rv(p, kap), Pv(p), K1B) for k, p in ROWS.items() if k != (2, 2)}            # bounds for K_same - 1
        o3 = {k: min(Rv(p, kap) - s, Pv(p) - s, K1B) for k, p in ROWS.items() if k != (2, 2)}    # bounds for K_3
        return oK, o3
    def feasible(kap, k3):
        oK, o3 = others(kap)
        return (KE2 <= k3 and KE2 <= kap and max(oK.values()) <= kap and max(o3.values()) <= k3 and Fr(1,8) + T22 + k3/4 <= k3
                and min(s + Fr(1,8) + T22 + k3/4, Rv(ROWS[(2,2)], kap)) <= kap)
    kap = Fr(248953, 10**6); k3 = kap
    assert feasible(kap, k3)
    for it in range(300):
        oK, o3 = others(kap)
        nk3 = max(KE2, Fr(1,8) + T22 + k3/4, max(o3.values())); nk3 = min(k3, Fr(int(nk3*10**12)+1, 10**12))
        nkap = max(KE2, min(s + Fr(1,8) + T22 + nk3/4, Rv(ROWS[(2,2)], kap)), max(oK.values())); nkap = min(kap, Fr(int(nkap*10**12)+1, 10**12))
        if nkap == kap and nk3 == k3: break
        kap, k3 = nkap, nk3
    assert feasible(kap, k3)
    oK, o3 = others(kap); kb = max(oK, key=lambda k: oK[k])
    return kap, k3, kb, oK[kb]
for name, T22 in (('T3S (e1 Lemma 3; every first layer of two pairs)', T3S), ('s/4 (Proposition 4; UNCROSSED first layers of two pairs only)', s/4)):
    kap, k3, kb, mo = solve_K3(T22)
    v22 = s + Fr(1,8) + T22 + k3/4
    print('K_3 form, u_3 term of the row (2,2) = %s:  kappa = %.12f  K_even < %.6f;  kappa_3 = %.9f (floor 0.176773 binds: %s);  row (2,2): s + 1/8 + T + kappa_3/4 = %.9f;  largest other row: %s at %.9f;  binding: %s'
          % (name, float(kap), math.floor((1+kap)*10**6+1)/10**6, float(k3), k3 <= KE2 + Fr(1, 10**11), float(v22), str(kb).replace("'", ''), float(mo), '(2, 2)' if v22 >= mo and v22 > KE2 else (str(kb).replace("'", '') if mo > KE2 else 'the floor 0.176773')))
