"""Checks made for the changes after the referee's report (exact fractions; the example by all signings)."""
from fractions import Fraction as Fr
import numpy as np
from eng import *
import sums_joint2 as s2      # patches the weights of Lemma J' into sums_joint
import sums_joint as sj
# (1) the example of section 7 (1): pattern 25
D = [5, 10, 15, 20, 1, 6, 11, 16, 21, 2, 2, 3, 3, 4, 4]; L = 25; r = len(D); n = 1 << r
vals = values(D, L); N25 = new_event(vals, 25, r)
ex25, v25 = vals[25]; ex5, v5 = vals[5]; ex1, v1 = vals[1]
eq1 = N25 & (v25 == v1)
M25 = ex25 & ((v25 - r) % 2 == 0) & ~(ex5 & (v5 == v25)) & ~(v1 == v25)
print("(1) example on Z_25, %d elements, all %d signings: P(N_25) = %s; share of signings in N_25 with v_25 = v_1: %s; P(M_25) = %s; K_same = %s; signings with v_5 existing: %d"
      % (r, n, Fr(int(N25.sum()), n), Fr(int(eq1.sum()), n), Fr(int(M25.sum()), n), k_same(D, L, vals)[0], int(ex5.sum())))
# (2) Lemma J', case (beta)
H6 = s2.H6; H7 = s2.H7; ok = True
for k in range(2, 201):
    wb = sj.W_beta(5, 7, k); mid = Fr(9, 16) * H6 * Fr(1, 2**(k - 1)); wa = s2.W_alpha2(5, 7, k)
    assert wb == Fr(1, 2**(k - 1)) / 8192
    ok &= (wb < mid <= wa)
print("(2) W_beta(k) = 2^-(k-1)/8192 < (9/16) H_6 2^-(k-1) <= W'_alpha(k) for k = 2..200:", ok, "; 1/8192 =", Fr(1, 8192), "< (9/16) H_6 =", Fr(9, 16) * H6, "(", float(Fr(1, 8192)), "<", float(Fr(9, 16) * H6), ")")
# (3) monotony for p = 3
for p in (3, 5, 7): print("(3) p = %d: W_alpha(2)/W_alpha(1) = %s (q = 7), %s (q = 11)" % (p, sj.W_alpha.__wrapped__(p, 7, 2) / sj.W_alpha.__wrapped__(p, 7, 1) if hasattr(sj.W_alpha, '__wrapped__') else s2.old_alpha(p, 7, 2) / s2.old_alpha(p, 7, 1), s2.old_alpha(p, 11, 2) / s2.old_alpha(p, 11, 1)))
# (7) constants of W2's Lemma 2 (a) for six and seven sequences against H_6, H_7
for q, H in ((6, H6), (7, H7)):
    Hw = Fr(1, 4**(q - 5)) * Fr(1025, 524288)
    print("(7) %d sequences: W2's constant 4^-(%d-5) * 1025/524288 = %s; here %s; difference %s; W2's is %s" % (q, q, Hw, H, Hw - H, "larger (weaker)" if Hw > H else "not larger"))
print("(7) without the factor 2^-(p-2), p = 5, q = 7, one cell: 4 * 4^-5 =", 4 * Fr(1, 4**5), "; with H_6: 4 * H_6 =", 4 * H6, "=", float(4 * H6), "; 1/512 =", float(Fr(1, 512)))
# offered: the two branches in every group; the patterns {5, 49} and {25, 49}
t, three, rest, detail = sj.run(True)
print("offered: groups (prime power patterns with N <= 33): %d; second branch strictly larger in %d; sum = %.9f" % (len(detail), sum(1 for pj, s, l in detail if l > s), float(t)))
for pat, G in (((( 5, 1), (7, 2)), 7), (((5, 2), (7, 2)), 7), (((5, 2), (7, 1)), 5), (((5, 1), (7, 1)), 1)):
    w = min(sj.om(pat, G), sj.W_J(5, 7, G)); print("   pattern", pat, "G =", G, " omega =", sj.om(pat, G), " min(omega, W'(G)) =", w, float(w))
# (8) the product over the primes 5..61
from math import prod
kap = lambda q: Fr(2, 4**(q - 1)) / (1 - Fr(1, 2**(q - 1)))
P = prod(1 + kap(q) for q in (5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61))
print("(8) product of (1 + kappa_q), primes 5..61: %.13f; below 1.0088355456: %s; kappa of the primes beyond 61 add less than %.1e" % (float(P), P < Fr(10088355456, 10**10), float(4 * Fr(1, 4**66))))
print("(8) Theorem 2: sum at c_5 = 1/120 minus 1/120 =", float(sj.run(True, {5: kap(5)})[0] - kap(5)))
