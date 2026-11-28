# Referee: a few overlays chosen by hand on Z_(3^6 * 5^2 * 7) and smaller moduli (see explore.py for the roles).
import sys
from fractions import Fraction as Fr
from explore import show, PROD_ALL
cfgs = {
 "C0": (6, 1, 0, [4,4,1,1,3,3,2,2,0,0,0,0], [0]*12),
 "C1": (6, 1, 1, [4,4,1,1,3,3,2,2,0,0,0,0], [1,1,2,3,4,5,6,0,0,0,0,0]),
 "C2": (6, 2, 1, [4,4,1,2,3,5,10,15,20,0,0,0], [1,1,2,3,4,5,6,0,0,0,0,0]),
 "C3": (6, 1, 1, [4,4,1,2,3,0,0,0,0,0,0,0], [1,1,2,3,4,5,6,0,0,0,0,0]),
 "C4": (6, 2, 1, [4,4,1,2,3,0,0,5,10,15,20,0], [1,1,2,3,4,5,6,0,0,0,0,0]),
 "C5": (6, 2, 1, [4,4,1,1,3,3,2,2,5,10,15,20], [1,1,2,3,4,5,6,0,0,0,0,0]),
 "C6": (6, 2, 1, [4,4,1,2,3,0,0,5,10,15,20,0], [1,1,0,0,0,2,3,4,5,6,0,0]),
 "C7": (6, 2, 1, [4,4,1,2,3,5,5,10,15,20,0,0], [1,1,2,3,4,5,6,0,0,0,0,0]),
 "C8": (6, 2, 0, [4,4,1,2,3,5,10,15,20,0,0,0], [0]*12),
 "C9": (6, 2, 0, [4,4,1,2,3,5,5,10,15,20,0,0], [0]*12),
}
best = None
for name in (sys.argv[1].split(",") if len(sys.argv) > 1 else cfgs):
    a, b, c, r5, r7 = cfgs[name]
    ks = show(name, a, b, c, r5, r7)
    if best is None or ks > best[0]:
        best = (ks, name)
print("best:", best[1], best[0], float(best[0]), "; prod over all odd primes of (1+kappa_p) =", PROD_ALL, "; other text: 9876481/8388608 =", 9876481/8388608)
