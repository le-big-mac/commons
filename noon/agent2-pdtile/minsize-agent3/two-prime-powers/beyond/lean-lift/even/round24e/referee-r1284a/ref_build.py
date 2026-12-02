# Referee: built pairs for the cases of (C2) with Y other than (4,2,2), which no count of the author's meets.
import sys
from reflib import *
from ref_named import report

def el(mods, *res):
    return crt(list(res), mods)

# (h1) Y = (4,3,1) on Z_15: C_4 at (0; 1,2,3,4), T at (1; 0,0,0), u at (2; 0); X twelve equal elements
m = [3, 5]
Y = [el(m, 0, 1), el(m, 0, 2), el(m, 0, 3), el(m, 0, 4), el(m, 1, 0), el(m, 1, 0), el(m, 1, 0), el(m, 2, 0)]
report('(h1) Y=(4,3,1)', 15, [0] * 12, Y, True)
# (h2) Y = (6,1,1) on Z_105: K_6 at (0; 0,0,1,2,3,4; 1,...,6), u_1 at (1; 0; 0), u_2 at (2; 0; 0); X twelve equal elements
m = [3, 5, 7]
Y = [el(m, 0, a, b) for a, b in zip([0, 0, 1, 2, 3, 4], [1, 2, 3, 4, 5, 6])] + [el(m, 1, 0, 0), el(m, 2, 0, 0)]
report('(h2) Y=(6,1,1)', 105, [0] * 12, Y, True)
# (h3) Y = (6,2) on Z_3645, N'(X) empty: X = the class (g1) with its residues modulo 81 times 9 (j_X = 3, X_8 at level 5);
#      Y: K_6 = [0,0,3,3,6,6], P = [1,1] modulo 729, all 0 modulo 5
m = [729, 5]
r81 = [0, 0, 0, 0, 18, 18, 9, 9, 2, 2, 1, 1]
r5 = [0, 0, 1, 1, 2, 2, 3, 4, 3, 4, 3, 4]
X = [el(m, 9 * a, c) for a, c in zip(r81, r5)]
Y = [el(m, a, 0) for a in [0, 0, 3, 3, 6, 6, 1, 1]]
report('(h3) Y=(6,2), N\'(X) empty', 3645, X, Y, True)
# (h3') the same Y with the class X of the pair (e) (N'(X) has 8 signings), residues modulo 81 times 9, 0 modulo 7 left out
Xe = [0, 0, 84, 84, 378, 378, 1701, 1701, 1869, 1869, 2457, 2457]
X = [el(m, 9 * (x % 81), x % 5) for x in Xe]
report('(h3\') Y=(6,2), |N\'(X)| = 8', 3645, X, Y, True)
# (h4) Y = (5,3) on Z_27: T = [1,4,7], K_5 = [0,0,0,3,6]; X twelve equal elements
report('(h4) Y=(5,3)', 27, [0] * 12, [0, 0, 0, 3, 6, 1, 4, 7], True)
# (h5) Y = (3,3,2) on Z_45: T = [1,4,7] at 0,1,2 modulo 5; T' = [2,5,8] at 0,1,2; P = [0,0] at 3,4; X twelve equal elements
m = [9, 5]
Y = [el(m, 1, 0), el(m, 4, 1), el(m, 7, 2), el(m, 2, 0), el(m, 5, 1), el(m, 8, 2), el(m, 0, 3), el(m, 0, 4)]
report('(h5) Y=(3,3,2)', 45, [0] * 12, Y, True)
# (h6) case (C3'): the Y of (h5) (levels 1 and 2) with X = ten equal elements and a pair in another class modulo 3 (j_X = 1)
X = [0] * 10 + [el(m, 1, 0)] * 2
report('(h6) (C3\')', 45, X, Y, True)
# (h7) case (C3') again with X of 3-split (6,6) at level 1, each class of six constant
X = [0] * 6 + [el(m, 1, 0)] * 6
report('(h7) (C3\')', 45, X, Y, True)
# (a2) case (C3), X = (8,2,2), sub-case (ii) (the least level of O(X_8) below j_Y) with |II(X) \ F_0| = 114:
#      the X of the pair (a) (j_X = 1, X_8 split at level 3) and Y of 3-split (4,2,2) at level 4, constant modulo 5
Xa = [0, 0, 18, 18, 81, 81, 164, 164, 244, 244, 252, 252]
report('(a2) (8,2,2) (ii)', 405, Xa, [0, 0, 0, 0, 135, 135, 270, 270], True)
# (a3) the same with the class (g1) (N'(X) empty)
Xg = [crt([a, c], [81, 5]) for a, c in zip([0, 0, 0, 0, 18, 18, 9, 9, 2, 2, 1, 1], [0, 0, 1, 1, 2, 2, 3, 4, 3, 4, 3, 4])]
report('(a3) (8,2,2) (ii), N\'(X) empty', 405, Xg, [0, 0, 0, 0, 135, 135, 270, 270], True)
