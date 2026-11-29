"""Checks made for the changes after the referee's report (exact)."""
import sys, io, contextlib
from fractions import Fraction as Fr
import numpy as np
from core import K_of, kappa, signs
# 1. the referee's counterexample to the wider equality clause of Theorem 2: t and t + p in each class over p*{1..p-1}
for p in (5,):
    D = [x for t in range(1, p) for x in (t, t + p)] + [p * t for t in range(1, p)]
    Ks, Ko = K_of(D, p, 2)
    print("t and t+p in each class over p*{1..p-1}, p=%d: D=%s  K_same-1=%s K_other=%s Psi=%s" % (p, sorted(D), Ks - 1, Ko, (Ks - 1) / kappa(p) + Ko * 2 ** (p - 2)))
    D = [t for t in range(1, p) for _ in range(2)] + [p * t for t in range(1, p)]
    Ks, Ko = K_of(D, p, 2)
    print("two copies of t in each class over p*{1..p-1}, p=%d: K_same-1=%s K_other=%s Psi=%s" % (p, Ks - 1, Ko, (Ks - 1) / kappa(p) + Ko * 2 ** (p - 2)))
# 2. Corollary 3 (i) and the reading of "new at d": the referee's decoration on Z_25, Q empty
sys.argv = [sys.argv[0], "none"]
with contextlib.redirect_stdout(io.StringIO()):
    import test_cor as tc
D = [1, 6, 11, 16, 21, 5, 10, 15, 20]; L = 25; r = len(D); S = signs(r)
vals = tc.all_values(S, D, L); same, _ = tc.count_same(vals, [1, 5, 25], r)
N = len(same)
par = lambda d: ((vals[d][1] - r) % 2 == 0)
new_conv = {d: tc.new_at(vals, d) & par(d) for d in (5, 25)}                      # a v_(d/p) that does not exist counts as different
new_other = {5: vals[5][0] & vals[1][0] & (vals[1][1] != vals[5][1]) & par(5),
             25: vals[25][0] & vals[5][0] & (vals[5][1] != vals[25][1]) & par(25)}  # the other reading: v_(d/p) must exist and differ
rhs_conv = 1 + new_conv[5].astype(int) + new_conv[25].astype(int)
rhs_other = 1 + new_other[5].astype(int) + new_other[25].astype(int)
print("{1,6,11,16,21,5,10,15,20} on Z_25, Q empty: signings %d; with v_25 existing %d, with v_5 existing %d; #V_same = 2 in %d signings;"
      % (N, int(vals[25][0].sum()), int(vals[5][0].sum()), int((same == 2).sum())))
print("   with the convention (a v_(d/p) that does not exist counts as different): signings with #V_same > right side: %d" % int((same > rhs_conv).sum()))
print("   with the other reading (v_(d/p) must exist and differ): signings with #V_same > right side: %d" % int((same > rhs_other).sum()))
# 3. the digits of Corollary 3 (ii), truncated (not rounded), from the exact fractions
with contextlib.redirect_stdout(io.StringIO()):
    import sums_p1 as sp
def trunc(x, k):
    x = Fr(x); return "%d.%0*d" % (x.numerator * 10 ** k // x.denominator // 10 ** k, k, x.numerator * 10 ** k // x.denominator % 10 ** k)
print("delta = %s...  (truncated)" % trunc(sp.delta, 13))
print("the 24 listed prime-power weights = %s...;  of 5 alone %s..." % (trunc(sp.tot_old, 13), trunc(sum(sp.w_small(p, G) for p, G in sp.pp if p[0][0] == 5), 12)))
print("sum of kappa_q, q = 5..31 = %s..." % trunc(sp.tot_new, 13))
print("listed patterns without 3 with two primes or more = %s..." % trunc(sp.comp, 13))
print("rest = %s..." % trunc(sp.rest, 13))
print("bound by program (comp + kappas + rest) = %s...;  E1's copy of the whole sum without 3 (list + rest) = %s..." % (trunc(sp.Kp, 13), trunc(sp.S_no3 + sp.rest, 12)))
print("0.014671 - delta = %s...;  U_1* = %s...;  U_1** = %s...;  kappa** = %s..." % (trunc(Fr(14671, 10**6) - sp.delta, 12), trunc(sp.U, 13), trunc(sp.U2, 13), trunc(sp.k2, 13)))
# 4. the row (6, 10) of the wall table at the wall text's fixed point kappa_W = (4/3)(1/8 + U_1*): R = t1 + U + zeta*kappa + g*(1 + kappa)
from math import comb
P = lambda n, w: Fr(comb(n, (n + w) // 2), 2 ** n) if (n + w) % 2 == 0 and abs(w) <= n else Fr(0)
kW = Fr(4, 3) * (Fr(1, 8) + sp.U)
t1 = sum(P(6, w) * P(10, w) for w in range(-6, 7) if w != 0); zeta = P(6, 0) * P(10, 0)
x6, x10, h6, h10, y6, y10, c6, c10 = Fr(1, 32), Fr(17, 256), Fr(3, 16), Fr(35, 256), Fr(0), Fr(14671, 10**6), P(6, 0), P(10, 0)
g = max(x6 * c10 + x6 * x10 + h6 * x10 + (c6 - h6) * y10, x10 * c6 + x10 * x6 + h10 * x6 + (c10 - h10) * y6)   # W1's Lemma D with the bounds listed in the combination text, section 3
U0 = Fr(218474, 10**7)
R = t1 + U0 + zeta * kW + g * (1 + kW)
print("row (6, 10): t1 = %s = %s, zeta = %s, g = %s = %s, kappa_W = %s...;  R(kappa_W) = %s...  (the table prints t1 0.119476, c1c2 0.076904, g 0.027100, R 0.1882981)"
      % (t1, trunc(t1, 6), trunc(zeta, 6), g, trunc(g, 6), trunc(kW, 13), trunc(R, 13)))
print("   R(kappa_W) < 0.1882982: %s;  R(kappa_W) <= 0.1882981: %s;  R at kappa** = %s... " % (R < Fr(1882982, 10**7), R <= Fr(1882981, 10**7), trunc(t1 + U0 + zeta * sp.k2 + g * (1 + sp.k2), 13)))
print("37/6144 = %s alpha; 23/3840 = %s alpha" % (trunc(Fr(37, 6144) * 120, 5), trunc(Fr(23, 3840) * 120, 5)))
