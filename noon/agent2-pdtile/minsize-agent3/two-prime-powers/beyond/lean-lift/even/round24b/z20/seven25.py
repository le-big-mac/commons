"""Z20: the planner's class of twenty with 31848 on Z_2025, with residues modulo 7 added (Z_14175):
the class of eight as four pairs of classes modulo 7, each class of six as the three other classes, twice.
Expected before the run (written in my notes before it): 31850 = 31848 + 2, the two new signings being
+ on the class of eight and - on both classes of six, with witness (1, 7)."""
import sys, time
import zcnt
C = [78, 78, 235, 272, 382, 640, 672, 920, 1312, 1320, 1428, 1428, 1450, 1604, 1604, 1717, 1829, 1829, 1855, 2002]
K = {r: sorted(x for x in C if x % 3 == r) for r in range(3)}
K8 = [K[r] for r in range(3) if len(K[r]) == 8][0]
K6 = [K[r] for r in range(3) if len(K[r]) == 6]
S = zcnt.Signings(20)
def run(name, r7of):
    t0 = time.time()
    B = []
    for kk, lst in (('8', K8), ('6', K6[0]), ("6'", K6[1])):
        for pos, x in enumerate(lst):
            B.append(zcnt.crt([x, r7of(kk, pos, x)], [2025, 7]))
    res = zcnt.analyse(B, 14175, S)
    print(name, sorted(B)); print('   ', res, 'seconds %.1f' % (time.time() - t0), flush=True)
run('A: K8 = (0,0,1,1,2,2,3,3), K6 = K6\' = (4,4,5,5,6,6) modulo 7', lambda kk, pos, x: pos // 2 if kk == '8' else 4 + pos // 2)
run('control: all 0 modulo 7', lambda kk, pos, x: 0)
