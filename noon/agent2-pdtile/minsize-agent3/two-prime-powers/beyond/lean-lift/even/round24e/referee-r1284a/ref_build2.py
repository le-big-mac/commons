# Referee: a built pair for case (C3) with X of 3-split (7,4,1) (a class of one element), where the author's counts met 0.
# X on Z_45: C_7 = seven equal elements (0 modulo 3, 0 modulo 5), C_4 at 1 modulo 3 and 1,2,3,4 modulo 5, u at 2 modulo 3
# and 0 modulo 5; Y of 3-split (4,2,2) at level 2, constant modulo 3 and modulo 5.
from reflib import *
from ref_named import report
m = [9, 5]
X = [0] * 7 + [crt([1, r], m) for r in (1, 2, 3, 4)] + [crt([2, 0], m)]
Y = [crt([a, 0], m) for a in (0, 0, 0, 0, 3, 3, 6, 6)]
report('(h8) (C3) X=(7,4,1)', 45, X, Y, True)
