"""a few more exact values (my evaluator kval.K, all signings): the author's largest in (E0); (EE) and (OO) with 7 added."""
from kval import K, shape, BOUND
from rbound import rbound
from fam import singles
from products import lift
jobs = [
 (315, [16, 25, 45, 57, 153, 159]),
 (945, lift(945, 135, [10, 10, 20, 110, 30, 105, 27, 54, 81, 108]) + singles(945, 7)),
 (135, [10, 10, 20, 110, 30, 105, 27, 54, 81, 108]),
 (1575, [140, 150, 175, 225, 350, 375, 450, 483, 504, 700, 910, 1125, 1190, 1197, 1281, 1350]),
 (225, [6, 20, 20, 22, 139, 180, 183]),
 (15, [1, 2, 4, 5, 5, 13]),
 (405, [122, 251, 298, 325, 344]),
]
for L, els in jobs:
    ks, ko = K(L, els)
    sh, L2, _ = shape(L, els)
    print(f"Z_{L} {sorted(els)} ({len(els)} elements): shape {sh}, K_same = {ks}, K_other = {ko} = {float(ko):.6f}; bound {BOUND[sh]}; the proof gives {float(rbound(sh, L2)):.6f} for Z_{L2}", flush=True)
