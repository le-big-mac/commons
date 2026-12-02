# The lift of r1 and the two heavy multisets h1, h2 of referee r10104a, and the text's c1, c5, c7, by my own counter:
# the pieces (rrow.analyse, all its assertions), the list at 5, the smaller set Pi^- from its definition, and,
# signing by signing: every signing of III° has its parts (eta, kappa) in Pi^- (so |III°| <= 6 |Pi^-|).
import numpy as np
from rfb import *
from rrow import analyse, line
C = [
 ('the lift of r1', 25515, [0, 0, 1, 1, 2, 2, 2, 2, 735, 3655, 3655, 8025, 8505, 13125, 15795, 16822, 16822, 17010, 17010, 20415, 21169, 21169, 22618, 22618], (3175012, 23760, 65496, 10956, 10916)),
 ('h1', 3645, [0, 0, 2, 3, 19, 19, 730, 730, 732, 1468, 1468, 1486, 1486, 1701, 1701, 2189, 2189, 2193, 2242, 2242, 2673, 2918, 2922, 3402], (3179764, 28872, 65136, 10888, 10888)),
 ('h2', 3645, [0, 0, 2, 2, 19, 19, 730, 730, 731, 731, 735, 735, 1215, 1215, 1468, 1468, 1486, 1486, 2190, 2190, 2242, 2242, 2430, 2430], (3176476, 25344, 65376, 10916, 10916)),
 ('c1', 1215, [0, 0, 1, 1, 23, 23, 23, 23, 298, 298, 495, 495, 735, 735, 892, 892, 975, 975, 990, 990, 1000, 1000, 1054, 1054], (3174724, 23760, 65208, 10868, None)),
 ('c5', 3645, [0, 0, 1, 1, 10, 10, 23, 23, 23, 23, 735, 735, 748, 748, 1215, 1215, 2190, 2190, 2242, 2242, 2430, 2430, 2944, 2944], (3175012, 23760, 65496, 10916, None)),
 ('c7', 3645, [0, 0, 1, 1, 3, 10, 10, 23, 23, 23, 23, 735, 748, 748, 1215, 2190, 2193, 2242, 2242, 2430, 2430, 2673, 2944, 2944], (3151372, 0, 65616, 10936, None)),
 ('the new multiset on Z_467775', 467775, [x for x in [101090, 103600, 112029, 122526, 141185, 186627, 193428, 207280, 382645, 404605, 411175, 466101] for _ in (0, 1)], (3185244, 27616, 65136, 10856, None)),
]
S10 = sumtab(10)
def pim(X, Y, n):
    ds = divisors(n)
    bX = {d: bad_direct(X, d) for d in ds}; bY = {d: bad_direct(Y, d) for d in ds}
    both = {}
    acc = np.zeros((1024, 1024), dtype=bool)
    for d in ds:
        v, e = v3(d)
        if v == 0: continue
        if e not in both:
            b = np.zeros((1024, 1024), dtype=bool)
            for e2 in divisors(e): b |= np.outer(bX[e2], bY[e2])
            both[e] = b
        acc |= np.outer(bX[d], bY[d]) & ~both[e]
    acc &= (S10[:, None] + S10[None, :]) != 0
    return acc
for name, n, B, exp in C:
    o = analyse(B, n)
    Pm = pim(o['X'], o['Y'], n)
    # III° again, signing by signing against Pi^-: rebuild the set from the pieces of rrow (bits 0-9 X, 10-19 Y, 20-23 Z)
    Bo = o['X'] + o['Y'] + o['Z']
    K = factor(n).get(3, 0)
    NN = 1 << 24
    Nn = np.zeros(NN, dtype=bool); III = np.zeros(NN, dtype=bool)
    for d in divisors(n):
        v, e = v3(d)
        idx = bad_mitm(Bo, d, 12)
        if v == 0: Nn[idx] = True
        elif v > o['j0']: III[idx] = True
    ar = np.arange(NN, dtype=np.int32)
    tot = S10[ar & 1023] + S10[(ar >> 10) & 1023] + sumtab(4)[ar >> 20]
    IIIo = III & (tot != 0) & ~Nn
    i3 = np.nonzero(IIIo)[0]
    assert len(i3) == o['IIIo']
    assert Pm[i3 & 1023, (i3 >> 10) & 1023].all(), 'a signing of III° whose parts are not in Pi^-'
    npm = int(Pm.sum())
    sz5 = sorted([sum(1 for b in B if b % 5 == r) for r in range(5)], reverse=True)
    got = (o['bad'], o['NP'], o['IIIo'], o['Pi'], npm)
    ok = all(e is None or e == g for e, g in zip(exp, got))
    print('%s on Z_%d: %d bad signings, N\' %d, III° %d, |Pi| %d, |Pi^-| %d (6 times it %d); list at 5 %s; against the text\'s numbers: %s'
          % (name, n, got[0], got[1], got[2], got[3], npm, 6 * npm, sz5, 'EQUAL' if ok else 'DIFFERENT %s' % (exp,)), flush=True)
    assert ok and o['IIIo'] <= 6 * npm
