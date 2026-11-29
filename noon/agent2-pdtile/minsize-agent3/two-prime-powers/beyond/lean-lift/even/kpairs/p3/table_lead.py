"""Role P3, after the referee's report: the referee's lead, checked over all rows with my table (`table_s.py`, its first block,
executed unchanged up to its K_3 part).  For the bound of K_same - 1 the constant U of a row is min(s + T3, U_W), U_W being
Theorem W's constant for that row (E1's U_1* as a fraction for n_1 + n_2 <= 8, W2's 0.0218474 otherwise), because
(K_same(D mod M_0) - 1) + u_3 <= u_A(D); the bounds for K_3 keep t_1 + T3 + ... as in Theorem 6.
usage: table_lead.py S"""
import sys, io, contextlib, math
from fractions import Fraction as Fr
src = open('table_s.py').read().split('# ---------- the form with K_3')[0]
with contextlib.redirect_stdout(io.StringIO()):
    exec(src)
U1S_exact = NO3 + R1S + REST; UW2 = Fr(218474, 10**7)
def UW(k): return U1S_exact if (isinstance(k[1], int) and k[0] + k[1] <= 8) else UW2
def Kb(k, p, kap):       # bound for K_same - 1 in a row other than (2, 2)
    Up = min(p['U'], UW(k))
    return min(p['t'] + Up + p['cc'] * kap + p['g'] * (1 + kap), p['Phi'] + Up + U2, K1B)
def K3b(k, p, kap):      # bound for K_3 in a row other than (2, 2)
    T3 = p['U'] - s
    return min(p['t'] + T3 + p['cc'] * kap + p['g'] * (1 + kap), p['Phi'] + T3 + U2, K1B)
OTH = {k: p for k, p in ROWS.items() if k != (2, 2)}
def b22(kap, k3):        # bound for K_same - 1 in the row (2, 2)
    return min(s + Fr(1, 8) + T3S + k3 / 4, Fr(1, 8) + U1S_exact + k3 / 4, Fr(1, 8) + min(s + T3S, U1S_exact) + kap / 4)
def feasible(kap, k3):
    return (KE2 <= kap and KE2 <= k3 and all(Kb(k, p, kap) <= kap and K3b(k, p, kap) <= k3 for k, p in OTH.items())
            and Fr(1, 8) + T3S + k3 / 4 <= k3 and b22(kap, k3) <= kap)
kap = k3 = Fr(248953, 10**6); assert feasible(kap, k3)
for it in range(300):
    nk3 = max(KE2, Fr(1, 8) + T3S + k3 / 4, max(K3b(k, p, kap) for k, p in OTH.items())); nk3 = min(k3, Fr(int(nk3 * 10**12) + 1, 10**12))
    nkap = max(KE2, b22(kap, nk3), max(Kb(k, p, kap) for k, p in OTH.items())); nkap = min(kap, Fr(int(nkap * 10**12) + 1, 10**12))
    if nkap == kap and nk3 == k3: break
    kap, k3 = nkap, nk3
assert feasible(kap, k3)
kb = max(OTH, key=lambda k: Kb(k, OTH[k], kap)); k3b = max(OTH, key=lambda k: K3b(k, OTH[k], kap))
nmin = sum(1 for k, p in ROWS.items() if UW(k) < p['U'])
print('s = %s = %.6f: rows %d; rows in which Theorem W\'s constant is the smaller: %d;  kappa = %.12f  K_even < %.6f;  kappa_3 = %.9f;  row (2,2): %.9f;  largest other row for K_same - 1: %s at %.12f;  largest bound for K_3 over the other rows: %s at %.9f;  all conditions checked: True'
      % (sys.argv[1], float(s), len(ROWS), nmin, float(kap), math.floor((1 + kap) * 10**6 + 1) / 10**6, float(k3), float(b22(kap, k3)), str(kb).replace("'", ''), float(Kb(kb, OTH[kb], kap)), str(k3b).replace("'", ''), float(K3b(k3b, OTH[k3b], kap))))
p = ROWS[(6, 10)]; fp = (p['t'] + UW2 + p['g']) / (1 - p['cc'] - p['g'])
print('   the fixed point of the row (6, 10) with W2\'s constant 0.0218474: %.12f' % float(fp))
