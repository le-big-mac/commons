# Referee, second look: the two triples of referee r1086a by my own counter: |T| with its parts A, B, C, and the triples of
# T_C with a witness below j_X by the two cases of the proof of Lemma F86 (kappa not bad at e; lambda not bad at e).
import sys
import numpy as np
import refcore as rc
from once86 import flat
def parts(X, Y, Z, n):
    divs = rc.divisors(n); lev = {d: rc.v3(d) for d in divs}
    bX = {d: flat(X, d) for d in divs}; bY = {d: flat(Y, d) for d in divs}; bZ = {d: flat(Z, d) for d in divs}
    sX = rc.signs(10).sum(axis=1); sY = rc.signs(8).sum(axis=1); sZ = rc.signs(6).sum(axis=1)
    jX = rc.splitlevel(X, n, 3); jY = rc.splitlevel(Y, n, 3)
    def outer(a, b, c): return a[:, None, None] & b[None, :, None] & c[None, None, :]
    Thi = np.zeros((1024, 256, 64), dtype=bool); Tlo = Thi.copy(); cL = Thi.copy(); cK = Thi.copy()
    for d in divs:
        v = lev[d]
        if v == 0: continue
        e = d // 3 ** v
        A = outer(bX[d], bY[d], bZ[d])
        if not A.any(): continue
        Wd = A & ~outer(bX[e], bY[e], bZ[e])
        if v >= jX: Thi |= Wd
        else:
            Tlo |= Wd; cL |= A & ~bZ[e][None, None, :]; cK |= A & ~bY[e][None, :, None]
    zero3 = outer(sX == 0, sY == 0, sZ == 0)
    T = (Thi | Tlo) & ~zero3
    OY = np.zeros(256, dtype=bool); OZ = np.zeros(64, dtype=bool)
    for d in divs: OY |= bY[d]; OZ |= bZ[d]
    OY &= (sY != 0); OZ &= (sZ != 0)
    TA = T & OY[None, :, None]; TB = T & (sY == 0)[None, :, None] & OZ[None, None, :]
    TC = T & (sY == 0)[None, :, None] & (sZ == 0)[None, None, :]
    lo = Tlo & ~zero3
    levO = lambda b, O: sorted({lev[d] for d in divs if (b[d] & O).any()})
    NX = np.zeros(1024, dtype=bool)
    for d in divs:
        if lev[d] == 0 and d > 1: NX |= bX[d]
    NX &= (sX != 0)
    print('Z_%d X %s Y %s Z %s' % (n, X, Y, Z))
    print('  j_X %s j_Y %s levels of O(Y) %s of O(Z) %s; n\' = %d' % (jX, jY, levO(bY, OY), levO(bZ, OZ), int(NX.sum())))
    print('  |T| = %d = %d + %d + %d (A, B, C)' % (int(T.sum()), int(TA.sum()), int(TB.sum()), int(TC.sum())))
    print('  with a witness below j_X and none from j_X on: A %d, B %d, C %d; of T_C below j_X: %d, kappa not bad at e: %d, lambda not bad at e: %d, both: %d' % (
        int((TA & lo & ~Thi).sum()), int((TB & lo & ~Thi).sum()), int((TC & lo & ~Thi).sum()), int((TC & lo).sum()), int((TC & lo & cK).sum()), int((TC & lo & cL).sum()), int((TC & lo & cK & cL).sum())))
parts([0, 0, 756, 756, 297, 297, 3, 3, 249, 249], [0, 486, 0, 0, 730, 1, 245, 731], [0, 0, 810, 810, 405, 405], 1215)
parts([0, 0, 756, 756, 1512, 1512, 1218, 1218, 7539, 7539], [0, 2430, 0, 0, 4375, 6805, 245, 2675], [0, 0, 5670, 5670, 2835, 2835], 8505)
# the same Y in one class of 5 (the author's family): 60416
parts([0, 0, 756, 756, 297, 297, 3, 3, 249, 249], [0, 0, 0, 0, 730, 730, 245, 245], [0, 0, 810, 810, 405, 405], 1215)
