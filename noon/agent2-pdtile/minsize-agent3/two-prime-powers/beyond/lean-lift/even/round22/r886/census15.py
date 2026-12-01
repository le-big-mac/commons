"""R886: the census on Z_15 (COUNTS on Z_15 by a formula, not bounds for the row).  B = twenty-two elements of Z_15 with classes X, X' (eight
elements each) and Y (six) modulo 3; k_X, k_X', k_Y = their numbers of elements in the five classes modulo 5.  By (F1) (p = 5, level 1, x of
order 3) a signing is bad at 15 exactly if d_1 = sigma_X'(t) - sigma_X(t) and d_2 = sigma_Y(t) - sigma_X(t) do not depend on the class t
modulo 5; S' is the set of those with (d_1, d_2) one of +-(2,0), +-(0,2), +-(2,2) (other values cannot occur, and the sum is never 0: the
text, part 3).  So |S'| = sum over the six pairs of prod_t f(k_X(t), k_X'(t), k_Y(t); d_1, d_2), and |N'| = sum_(s != 0) prod_t p(size_t, s).
k_Y runs over the 10 partitions of 6 into at most five parts (the order of the classes modulo 5 does not matter), k_X and k_X' over all
495 vectors each."""
import itertools, math
import numpy as np
from collections import defaultdict
def p(k, s):
    if abs(s) > k or (k + s) % 2: return 0
    return math.comb(k, (k + s) // 2)
DP = [(2, 0), (-2, 0), (0, 2), (0, -2), (2, 2), (-2, -2)]
F = np.zeros((6, 9, 9, 7), dtype=np.int64)
for q, (d1, d2) in enumerate(DP):
    for a in range(9):
        for b in range(9):
            for c in range(7):
                F[q, a, b, c] = sum(p(a, s) * p(b, s + d1) * p(c, s + d2) for s in range(-8, 9))
def comps(tot, parts):
    if parts == 1: yield (tot,); return
    for x in range(tot + 1):
        for r in comps(tot - x, parts - 1): yield (x,) + r
KX = np.array(list(comps(8, 5)), dtype=np.int64); assert len(KX) == 495
PY = [c for c in comps(6, 5) if list(c) == sorted(c, reverse=True)]; assert len(PY) == 10
P = np.array([[p(k, s) for s in range(-22, 23)] for k in range(23)], dtype=np.int64)
best = defaultdict(lambda: (-1, None)); bylist = defaultdict(lambda: (-1, None)); bylistsum = defaultdict(lambda: (-1, None)); ntr = 0
HEAVY = [(6, 4, 4, 4, 4), (6, 6, 4, 4, 2), (8, 4, 4, 4, 2), (6, 6, 6, 2, 2), (8, 6, 4, 2, 2), (10, 4, 4, 2, 2), (12, 4, 2, 2, 2), (10, 6, 2, 2, 2), (8, 8, 2, 2, 2), (14, 2, 2, 2, 2)]
for ky in PY:
    Sp = np.zeros((495, 495), dtype=np.int64)
    for q in range(6):
        v = np.ones((495, 495), dtype=np.int64)
        for t in range(5): v *= F[q][KX[:, t][:, None], KX[:, t][None, :], ky[t]]
        Sp += v
    size = KX[:, None, :] + KX[None, :, :] + np.array(ky)[None, None, :]
    N5 = np.zeros((495, 495), dtype=np.int64)
    for s in range(-22, 23):
        if s == 0: continue
        v = np.ones((495, 495), dtype=np.int64)
        for t in range(5): v *= P[size[:, :, t], s + 22]
        N5 += v
    ntr += Sp.size
    for name, arr in (('S', Sp), ('S+N', Sp + N5)):
        i, j = np.unravel_index(arr.argmax(), arr.shape)
        if arr[i, j] > best[name][0]: best[name] = (int(arr[i, j]), (tuple(KX[i]), tuple(KX[j]), ky, int(Sp[i, j]), int(N5[i, j])))
    lists = np.sort(size, axis=2)[:, :, ::-1]
    for H in HEAVY:
        mask = np.all(lists == np.array(H)[None, None, :], axis=2)
        if mask.any():
            for name, arr, store in (('S', Sp, bylist), ('S+N', Sp + N5, bylistsum)):
                a2 = np.where(mask, arr, -1); i, j = np.unravel_index(a2.argmax(), a2.shape)
                if a2[i, j] > store[H][0]: store[H] = (int(a2[i, j]), (tuple(KX[i]), tuple(KX[j]), ky, int(Sp[i, j]), int(N5[i, j])))
    # not heavy
    hv = np.zeros((495, 495), dtype=bool)
    for H in HEAVY: hv |= np.all(lists == np.array(H)[None, None, :], axis=2)
    for name, arr, store in (('S', Sp, bylist), ('S+N', Sp + N5, bylistsum)):
        a2 = np.where(~hv, arr, -1); i, j = np.unravel_index(a2.argmax(), a2.shape)
        if a2[i, j] > store['not heavy'][0]: store['not heavy'] = (int(a2[i, j]), (tuple(KX[i]), tuple(KX[j]), ky, int(Sp[i, j]), int(N5[i, j])))
print('%d triples (k_X, k_X\', k_Y) with k_Y a partition (10 partitions of 6, 495 vectors each for k_X, k_X\')' % ntr)
print('largest |S\'| on Z_15: %d at (k_X, k_X\', k_Y, |S\'|, |N\'|) = %s' % best['S'])
print('largest |S\'| + |N\'| on Z_15: %d at %s' % best['S+N'])
print('by the list of the class sizes modulo 5 (the ten heavy lists; the rest):')
for H in HEAVY + ['not heavy']:
    print('   %s: largest |S\'| %d at %s; largest |S\'| + |N\'| %d at %s' % (H, bylist[H][0], bylist[H][1], bylistsum[H][0], bylistsum[H][1]))
