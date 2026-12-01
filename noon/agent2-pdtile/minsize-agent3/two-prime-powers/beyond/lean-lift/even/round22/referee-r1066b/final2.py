# Referee: one more built multiset, for the clause on S_Y u D: k_X = (0,1,1,1,7), k_Y = k_Z = (2,1,1,1,1) at 5 (FY = 140)
import sys, time
import numpy as np
from rowlib import *
def crt(mods, res):
    n = 1
    for q in mods: n *= q
    x = 0
    for r, q in zip(res, mods):
        mm = n // q
        x = (x + r * mm * pow(mm, -1, q)) % n
    return x
pos = [33129, 106602, 165678, 226776, 291305, 308225, 312910, 398770, 410515, 423425, 463704]
B0 = [b for b in pos for _ in range(2)]; n = 467775
j0, cls = split3(B0, n); order = cls[0] + cls[1] + cls[2]
R243 = [B0[i] % 243 for i in order]
for name, r25 in (("k_X = (0,1,1,1,7), k_Y = k_Z = (2,1,1,1,1)", [1, 2, 3, 4, 4, 4, 4, 4, 4, 4] + [0, 0, 1, 2, 3, 4] + [0, 0, 1, 2, 3, 4]),
                  ("k_X = (0,1,1,1,7), k_Y = (2,1,1,1,1), k_Z = (2,1,1,1,1), the elements of X in the class of seven in other pairs", [4, 1, 4, 2, 4, 3, 4, 4, 4, 4] + [0, 0, 1, 2, 3, 4] + [0, 0, 1, 2, 3, 4])):
    B = [crt([243, 25, 7, 11], [R243[t], r25[t], 0, 0]) for t in range(22)]
    o = pieces(B, n)
    print("%s on Z_%d: bad %d; outside %d = E %d, S' %d (S_X %d, S_Y %d, S_Z %d, D %d), III° %d, N' %d; n_XY %d, n_XZ %d, n_YZ %d; large %s %s; FF %s; 4*n_XY = %d, 4*n_XZ = %d" % (
        name, n, o['bad'], o['outside'], o['E'], o['Sp'], o['SX'], o['SY'], o['SZ'], o['D'], o['IIIo'], o['Np'], o['nXY'], o['nXZ'], o['nYZ'], o['lXY'], o['lXZ'], o.get('FF'), 4 * o['nXY'], 4 * o['nXZ']))
