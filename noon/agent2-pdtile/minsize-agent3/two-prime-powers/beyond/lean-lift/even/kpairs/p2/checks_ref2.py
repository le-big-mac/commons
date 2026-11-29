"""The referee's nearest case with cells not constant (its report, section 4), counted again here from the definitions (all signings)."""
from fractions import Fraction as Fr
from eng import *
from test_J import NS, cells_class, W_beta
D = [1, 15, 35, 49, 70, 85, 98, 99, 105, 120, 140, 147, 148, 155, 175, 190, 196, 197, 210, 225]; L = 245; r = len(D); n = 1 << r
vals = values(D, L); new = int(new_event(vals, 245, r).sum()); k, kind = cells_class(D, L, 5, 1, 7, 2)
print("the referee's 20 elements on Z_245: NS(5, 1) =", NS(D, L, 5, 1), "; cells of 245:", k, "; kind:", kind, "; P(N_245) =", Fr(new, n), "; W_beta(5, 7, %d) =" % k, W_beta(5, 7, k), "; ratio", Fr(new, n) / W_beta(5, 7, k), "; K_same =", k_same(D, L, vals)[0])
