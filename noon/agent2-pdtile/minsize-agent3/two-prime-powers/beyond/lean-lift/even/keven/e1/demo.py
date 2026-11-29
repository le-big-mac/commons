"""Theorem A on the third text's decoration on Z_405 (16 elements) and on smaller relatives: every term, exactly."""
import numpy as np
from fractions import Fraction as Fr
from tools import *
U = Fr(18323, 10**6)   # U_1* rounded up (sums_small.out)
def terms(name, L, D):
    r = len(D); S = signs(r); idx = list(range(r)); c = {t: [i for i in idx if D[i] % 3 == t] for t in (0, 1, 2)}
    D0 = [D[i] // 3 for i in c[0]]; Lp = L // 3
    V = allvalues(S, D, L); Vp = {d: value(S, D0, c[0], d) for d in divisors(Lp)}
    par = lambda v: (v - r) % 2 == 0
    cntD = count_distinct([(ex & par(v), v) for ex, v in V.values()])
    cntA = count_distinct([(ex & par(v), v) for d, (ex, v) in V.items() if d % 9])
    cnt13 = count_distinct([(ex & par(v), v) for d, (ex, v) in V.items() if d in (1, 3)])
    cntP = count_distinct([(ex & par(v), v) for ex, v in Vp.values()])
    n = 1 << r; K = Fr(int(cntD.sum()), n); Kp = Fr(int(cntP.sum()), n); t1 = Fr(int(cnt13.sum()), n) - 1; uA = Fr(int(cntA.sum()), n) - 1 - t1
    n1, n2 = len(c[1]), len(c[2]); cc = {2: Fr(1, 2), 4: Fr(3, 8)}; rho = cc[n1] * cc[n2]
    print(f"{name}: Z_{L}, {r} elements, layers ({n1},{n2}): K_same(D) = {K} = {float(K):.6f}; t_1 = {t1}; values met at 9 not| d, not at 1, 3: {uA} = {float(uA):.6f} (U_1* = 0.018323);"
          f" K_same(D') = {Kp} = {float(Kp):.6f}; t_1 + this + {rho} (K_same(D') - 1) = {float(t1 + uA + rho * (Kp - 1)):.6f}; 1 + t_1 + U_1* + {rho} (K_same(D') - 1) = {float(1 + t1 + U + rho * (Kp - 1)):.6f}; with Theorem K for D': {float(1 + t1 + U + rho * Fr(248953, 10**6)):.6f}")
    assert K - 1 <= t1 + uA + rho * (Kp - 1) and uA <= U
terms("third text, first row of its table", 405, [x for x in (6, 18, 27, 164, 244, 246, 297, 333) for _ in range(2)])
terms("its inner decoration", 135, [x for x in (2, 6, 9, 82, 99, 111) for _ in range(2)])
terms("chain of pairs of depth 4", 81, [x for x in (1, 2, 3, 6, 9, 18, 27, 54) for _ in range(2)])
terms("Proposition O, q = 5", 15, [1, 1, 11, 11, 12, 12, 3, 3, 9, 9])
terms("fours at 1, 2 over the chain of depth 2", 27, [1] * 4 + [2] * 4 + [3, 3, 6, 6, 9, 9, 18, 18])
terms("pairs over the type OO example of Z_15", 45, [1, 1, 2, 2] + [3 * x for x in (3, 5, 6, 9, 10, 12)])
