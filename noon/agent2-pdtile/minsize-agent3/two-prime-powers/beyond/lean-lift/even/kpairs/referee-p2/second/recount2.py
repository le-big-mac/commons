# Second look: recount from the definitions (copy B's engine) of the two-cell, all-constant case with the largest ratio
# (0.018520 of W'_alpha(2)), which the first report said was not recounted.
import sys, time
sys.path.insert(0, '/home/agent3/lean/lift-check/even/kpairs/referee-p2/copyB')
sys.path.insert(0, '/home/agent3/lean/lift-check/even/kpairs/referee-p2/main')
from fractions import Fraction
import engB, jeng
D = [7, 21, 35, 35, 35, 35, 56, 70, 70, 70, 105, 105, 105, 117, 117, 119, 140, 140, 140, 140, 154, 168, 175, 175, 175, 175, 203, 210, 210, 210, 210, 217]
t0 = time.time()
res = engB.analyse(D, 245); Nd = res['N'][245]
w, w2 = jeng.bound(5, 7, 2, True)
cells = len(set(b % 7 for b in D + [0]))
print("r =", len(D), "cells of 245:", cells, "NS(5,1) =", engB.NS(D, 245, 5, 1), "| P(N_245) =", Nd, "| W'_alpha(2) =", w2, "ratio %.6f" % float(Nd / w2), "| W_alpha(2) =", w, "ratio %.6f" % float(Nd / w), "| seconds %.0f" % (time.time() - t0))
