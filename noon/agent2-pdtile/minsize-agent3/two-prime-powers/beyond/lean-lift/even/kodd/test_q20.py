"""Lemma Q, Case 1 with P(J != empty) > 0: the smallest such decorations for p = 5 have twenty elements (four top
classes of five elements each, each full at level 2).  One of them on Z_25, all 2^20 signings, with the inner part
empty; K_other must be at most 1/8."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as Fr
from kodd_lib import values, K_pair
import numpy as np
W = [t + 5 * j for t in range(1, 5) for j in range(5)]
for extra in ([],):
    D = W + extra
    vals = values(25, D)
    ks, ko = K_pair(25, D, vals)
    ex5, v5 = vals[5]; ex25, v25 = vals[25]; v1 = vals[1][1]
    print(f"Z_25, {len(D)} elements {D}: K_same = {ks} = {float(ks):.8f}, K_other = {ko} = {float(ko):.8f} <= 1/8: {ko <= Fr(1, 8)}")
    print(f"   P(v_5 exists) = {Fr(int(ex5.sum()), len(ex5))}, P(v_25 exists) = {Fr(int(ex25.sum()), len(ex25))}, "
          f"P(v_25 exists and differs from v_1 and v_5) = {Fr(int((ex25 & (v25 != v1) & ~(ex5 & (v5 == v25))).sum()), len(ex25))}")
