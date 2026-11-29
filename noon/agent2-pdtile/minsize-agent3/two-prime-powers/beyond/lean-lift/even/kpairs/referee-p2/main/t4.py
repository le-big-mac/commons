# Definitional recount (copy B's engine: all signings through the sums at the distinct residues, reduction modulo Phi_d)
# of the cases with the largest ratios, for one, two and three cells.
import sys
sys.path.insert(0, '/home/agent3/lean/lift-check/even/kpairs/referee-p2/copyB')
from fractions import Fraction
import jeng, engB
H6 = Fraction(4097, 8388608)
cases = [
 ("one cell, search best", 35, 5, 1, 7, 1, [2, 3, 5, 5, 5, 5, 9, 10, 10, 10, 15, 15, 15, 15, 16, 17, 20, 20, 20, 20, 23, 24, 25, 25, 25, 25, 30, 30, 30, 31], 1, True),
 ("two cells constant: A1 and a pair, Z_245", 245, 5, 1, 7, 2, [7 * e for e in [1, 1, 6, 6, 7, 7, 11, 11, 14, 14, 16, 16, 26, 26, 28, 28, 31, 31]] + [1, 1], 2, True),
 ("two cells constant: A1 and a pair, Z_175", 175, 5, 2, 7, 1, [5 * e for e in [1, 1, 6, 6, 7, 7, 11, 11, 14, 14, 16, 16, 26, 26, 28, 28, 31, 31]] + [1, 1], 2, True),
 ("three cells constant: A1 and two pairs, Z_245", 245, 5, 1, 7, 2, [7 * e for e in [1, 1, 6, 6, 7, 7, 11, 11, 14, 14, 16, 16, 26, 26, 28, 28, 31, 31]] + [1, 1, 2, 2], 3, True),
 ("three cells not constant: C1 and a pair, Z_245", 245, 5, 1, 7, 2, [1, 2, 2, 15, 35, 49, 70, 85, 98, 99, 105, 120, 140, 147, 148, 155, 175, 190, 196, 197, 210, 225], 3, False),
]
for name, d, p, a, q, b, D, k, ac in cases:
    res = engB.analyse(D, d); Nd = res['N'][d]; ns = engB.NS(D, d, p, a)
    w, w2 = jeng.bound(p, q, k, ac)
    print(name, "| r =", len(D), "NS =", ns, "| P(N_d) =", Nd, "| bound of Lemma J:", w, "ratio %.6f" % float(Nd / w),
          ("| W' of Lemma J': %s ratio %.6f" % (w2, float(Nd / w2))) if w2 else "", "| REFUTATION" if (Nd > w or (w2 and Nd > w2)) else "", flush=True)
    print("   D =", sorted(D), flush=True)
