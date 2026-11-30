# build552.py -- second look: a multiset under (10,2,2,2,2) built to have |N'| = 420 + 32 + 32 = 484 and
# |S' outside N'| = 66 + 2 = 68 at once, so |S' u N'| = 552 (Remark U's number), on Z_525 = 3 * 25 * 7:
#   modulo 5: the class of ten holds 2 elements of C and all of Y and Z; the other eight elements of C in pairs;
#   modulo 25: the class of ten is five pairs (one full group (2,2,2,2,2) at level 2), each other pair one residue;
#   modulo 7: Y and Z both {0,0,1,1}, C two each of 2, ..., 6 (the classes (4,4,2,2,2,2,2)).
# Counted by rfc.pieces and by the second method of recount2.py.
import sys, itertools, random
sys.path.insert(0, '/home/agent3/lean/lift-check/even/rows18/referee-r10a')
import rfc
import recount2_lib as r2

rnd = random.Random(11)
rows = [0, 0] + [1] * 4 + [2] * 4 + [0] * 8                 # the class of ten first: C, C, Y x 4, Z x 4; then four pairs of C
cls5 = [0] * 10 + [1, 1, 2, 2, 3, 3, 4, 4]
best = None
for attempt in range(80):
    # digits modulo 25 inside the class of ten: five pairs; which elements are paired is tried at random
    order = list(range(10))
    if attempt:
        rnd.shuffle(order)
    dig = [0] * 10
    for pos, i in enumerate(order):
        dig[i] = pos // 2
    res25 = [(5 * dig[i]) % 25 for i in range(10)] + [1, 1, 2, 2, 3, 3, 4, 4]
    cres = [2, 2, 3, 3, 4, 4, 5, 5, 6, 6]
    yres = [0, 0, 1, 1]
    zres = [0, 0, 1, 1]
    if attempt:
        rnd.shuffle(yres)
        rnd.shuffle(zres)
    # the pairs of C keep one residue modulo 7 each; the two elements of C in the class of ten take the fifth value
    cvals = [cres[0], cres[1]] + [cres[2], cres[2], cres[4], cres[4], cres[6], cres[6], cres[8], cres[8]]
    res7 = [cvals[0], cvals[1]] + yres + zres + cvals[2:]
    B = [rfc.crt([rows[i], res25[i], res7[i]], [3, 25, 7]) for i in range(18)]
    r = rfc.pieces(B, 525)
    key = (r['S1uN1'], r['N1'], r['S1'])
    if best is None or key > best[0]:
        best = (key, B)
    if r['S1uN1'] == 552:
        break
print('largest (union, |N\'|, |S\'|) met in %d attempts: %s' % (attempt + 1, best[0]))
r2.show('(10,2,2,2,2), built', 525, best[1])
