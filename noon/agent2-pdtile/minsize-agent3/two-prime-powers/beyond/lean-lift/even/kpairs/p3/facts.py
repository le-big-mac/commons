"""Role P3: single decorations, term by term (exact fractions, all signings; ev3.py)."""
from math import gcd
from fractions import Fraction as Fr
from ev3 import *
def part0(L):
    while L % 3 == 0: L //= 3
    return L
def terms(name, L, D1, D2, D0):
    D = D1 + D2 + D0; r = len(D); S = signings(r); den = 2**r; ALL = list(range(r)); M0 = part0(L)
    I1 = [0, 1]; I2 = [2, 3]; I0 = list(range(4, r))
    def par(v): return (v != NONE) & ((v - r) % 2 == 0)
    ds = divisors(L); val = {d: value(S, ALL, D, d) for d in ds}
    P0 = [d for d in ds if d % 3]; P1 = [d for d in ds if d % 3 == 0 and d % 9]; P2 = [d for d in ds if d % 9 == 0]
    st = lambda lst: np.stack([val[d] for d in lst], axis=1) if lst else np.zeros((den, 0), dtype=np.int64)
    VA, V1, V2, Vall = st(P0), st(P1), st(P2), st(ds)
    K = Fr(int(count_distinct(Vall, par(Vall)).sum()), den); Kbar = Fr(int(count_distinct(VA, par(VA)).sum()), den)
    M1 = par(V1) & ~np.stack([isin_rows(V1[:, j], VA, par(VA)) for j in range(V1.shape[1])], axis=1)
    ET = Fr(int(count_distinct(V1, M1).sum()), den)
    new = {}
    for d in P1:
        if d == 3: continue
        nw = par(val[d])
        for p in prime_factors(d): nw &= (val[d // p] != val[d])
        new[d] = Fr(int(nw.sum()), den)
    a, a2 = D1; b, b2 = D2
    g1 = gcd(M0, gcd(b - a, b2 - a2)); g2 = gcd(M0, gcd(b - a2, b2 - a)); g = gcd(g1, g2); f = gcd(L, gcd(a2 - a, b2 - b))
    St = S.copy(); St[:, I1] *= -1; IF = I0 + I1; DF = D0 + D1
    vF = {m: value(St, IF, DF, m) for m in P0}
    def KF(gg):
        VV = np.stack([vF[m] for m in P0 if gg % m == 0], axis=1); return Fr(int(count_distinct(VV, par(VV)).sum()), den)
    Dp = [x // 3 for x in D0]; dsp = divisors(L // 3); valp = {d: value(S, I0, Dp, d) for d in dsp}
    Vp = np.stack([valp[d] for d in dsp], axis=1); Kp = Fr(int(count_distinct(Vp, par(Vp)).sum()), den)
    K3pp = Fr(0)
    if f % 9 == 0:
        f0 = part0(f); lst = [d for d in dsp if (f // 3) % d == 0]; lst0 = [d for d in lst if f0 % d == 0]
        Vl = np.stack([valp[d] for d in lst], axis=1); Vl0 = np.stack([valp[d] for d in lst0], axis=1)
        K3pp = Fr(int((count_distinct(Vl, par(Vl)) - count_distinct(Vl0, par(Vl0))).sum()), den)
    print('%s: Z_%d, %d elements, D_1 = %s, D_2 = %s, D_0 = %s' % (name, L, r, D1, D2, D0))
    print('   K_same(D) = %s = %.6f;  K_same(D mod M_0) = %s;  K_3(D) = %s;  E#T = %s = 1/8 + %s;  new at 3m: %s' % (K, float(K), Kbar, K - Kbar, ET, ET - Fr(1, 8), {d: str(v) for d, v in new.items() if v}))
    print('   g_1 = %d, g_2 = %d, g = %d (%s);  K_same(F mod g_1) - 1 = %s, K_same(F mod g_2) - 1 = %s, K_same(F mod lcm) - 1 = %s;  1/8 + the last/4 = %s' % (g1, g2, g, 'crossed' if g1 != g and g2 != g else 'uncrossed', KF(g1) - 1, KF(g2) - 1, KF(g1 * g2 // g) - 1, Fr(1, 8) + (KF(g1 * g2 // g) - 1) / 4))
    print('   f = %d;  K_same(D\') = %s;  K_3(D\'\') = %s;  old: K_same(D mod M_0) + E#T + (K_same(D\') - 1)/4 = %s;  new: K_same(D mod M_0) + E#T + K_3(D\'\')/4 = %s;  equal to K_same(D): old %s, new %s'
          % (f, Kp, K3pp, Kbar + ET + (Kp - 1) / 4, Kbar + ET + K3pp / 4, K == Kbar + ET + (Kp - 1) / 4, K == Kbar + ET + K3pp / 4))
terms('Proposition O of the third text, q = 5', 15, [1, 1], [11, 11], [12, 12, 3, 3, 9, 9])
terms('two pairs over pairs for 5 (inner decoration with values prime to 3 only)', 45, [1, 1], [2, 2], [9, 9, 18, 18, 27, 27, 36, 36])
terms('the third text\'s 16 elements? no: chain of pairs of depth 3 over pairs for 5 in the class 0', 135, [1, 1], [2, 2], [3, 3, 6, 6, 27, 27, 54, 54, 81, 81, 108, 108])
terms('crossed for 5 and 7, planted (15 elements)', 105, [88, 70], [98, 95], [3, 51, 36, 27, 27, 9, 24, 15, 75, 75, 60])
