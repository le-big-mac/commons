"""R886: the census on Z_15 for a first split (x, y, z) of twenty-two elements with three even classes, WITH THE UNION (COUNTS on Z_15 by
formula; they bound nothing).  As census15b.py, and in addition the overlap of S' and N' on Z_15: a signing of S' (differences d_1, d_2
constant over the classes t modulo 5) is bad at 5 exactly if also sigma_X(t) + sigma_Y(t) + sigma_Z(t) is constant, that is, if
sigma_X(t) = s_0 for all t; so |S' n N'| = sum over (d_1, d_2) and s_0 of prod_t p(k_X(t), s_0) p(k_Y(t), s_0 + d_1) p(k_Z(t), s_0 + d_2)
(the common sum 3 s_0 + d_1 + d_2 is not 0 for the pairs counted).  Prints the largest |S' u N'| = |S'| + |N'| - |S' n N'| on Z_15.
Pairs (d_1, d_2) with 3 | d_1 + d_2 are left out when they can occur (then |S'| is counted from below; the program says so).
usage: census15c.py x,y,z [x,y,z ...]"""
import sys, math
import numpy as np
def p(k, s):
    if abs(s) > k or (k + s) % 2: return 0
    return math.comb(k, (k + s) // 2)
def comps(tot, parts):
    if parts == 1: yield (tot,); return
    for a in range(tot + 1):
        for r in comps(tot - a, parts - 1): yield (a,) + r
HEAVY = [(6, 4, 4, 4, 4), (6, 6, 4, 4, 2), (8, 4, 4, 4, 2), (6, 6, 6, 2, 2), (8, 6, 4, 2, 2), (10, 4, 4, 2, 2), (12, 4, 2, 2, 2), (10, 6, 2, 2, 2), (8, 8, 2, 2, 2), (14, 2, 2, 2, 2)]
for arg in sys.argv[1:]:
    x, y, z = [int(v) for v in arg.split(',')]; assert x + y + z == 22
    KX = np.array(list(comps(x, 5)), dtype=np.int64); KY = np.array(list(comps(y, 5)), dtype=np.int64)
    PZ = [c for c in comps(z, 5) if list(c) == sorted(c, reverse=True)]
    DP = []; left = []
    for d1 in range(-8, 9, 2):
        for d2 in range(-8, 9, 2):
            if (d1, d2) == (0, 0): continue
            if 5 * abs(d1) > x + y or 5 * abs(d2) > x + z or 5 * abs(d2 - d1) > y + z: continue
            if (d1 + d2) % 3 == 0: left.append((d1, d2)); continue
            DP.append((d1, d2))
    SR = list(range(-x, x + 1))
    T = np.zeros((len(DP), len(SR), x + 1, y + 1, z + 1), dtype=np.int64)        # the terms p p p by s
    for q, (d1, d2) in enumerate(DP):
        for si, s in enumerate(SR):
            for a in range(x + 1):
                pa = p(a, s)
                if not pa: continue
                for b in range(y + 1):
                    pb = p(b, s + d1)
                    if not pb: continue
                    for c in range(z + 1): T[q, si, a, b, c] = pa * pb * p(c, s + d2)
    F = T.sum(axis=1)
    P = np.array([[p(k, s) for s in range(-22, 23)] for k in range(23)], dtype=np.int64)
    best = {'S': (-1, None), 'S+N': (-1, None), 'union': (-1, None)}; ntr = 0
    bylist = {}
    for kz in PZ:
        shape = (len(KX), len(KY))
        Sp = np.zeros(shape, dtype=np.int64); Ov = np.zeros(shape, dtype=np.int64)
        for q in range(len(DP)):
            v = np.ones(shape, dtype=np.int64)
            for t in range(5): v *= F[q][KX[:, t][:, None], KY[:, t][None, :], kz[t]]
            Sp += v
            for si in range(len(SR)):
                if not T[q, si].any(): continue
                v = np.ones(shape, dtype=np.int64)
                for t in range(5): v *= T[q, si][KX[:, t][:, None], KY[:, t][None, :], kz[t]]
                Ov += v
        size = KX[:, None, :] + KY[None, :, :] + np.array(kz)[None, None, :]
        N5 = np.zeros(shape, dtype=np.int64)
        for s in range(-22, 23):
            if s == 0: continue
            v = np.ones(shape, dtype=np.int64)
            for t in range(5): v *= P[size[:, :, t], s + 22]
            N5 += v
        ntr += Sp.size
        lists = np.sort(size, axis=2)[:, :, ::-1]; U = Sp + N5 - Ov
        for H in HEAVY:
            mask = np.all(lists == np.array(H)[None, None, :], axis=2)
            if mask.any():
                a2 = np.where(mask, U, -1); i, j = np.unravel_index(a2.argmax(), a2.shape)
                if a2[i, j] > bylist.get(H, (-1,))[0]: bylist[H] = (int(a2[i, j]), ([int(v) for v in KX[i]], [int(v) for v in KY[j]], list(kz), int(Sp[i, j]), int(N5[i, j]), int(Ov[i, j])))
        for name, arr in (('S', Sp), ('S+N', Sp + N5), ('union', Sp + N5 - Ov)):
            i, j = np.unravel_index(arr.argmax(), arr.shape)
            if arr[i, j] > best[name][0]: best[name] = (int(arr[i, j]), ([int(v) for v in KX[i]], [int(v) for v in KY[j]], list(kz), int(Sp[i, j]), int(N5[i, j]), int(Ov[i, j])))
    print('first split (%d,%d,%d): %d triples of vectors; pairs (d_1, d_2) counted: %s; left out (3 | d_1 + d_2): %s' % (x, y, z, ntr, DP, left or 'none'))
    print('   largest |S\'| on Z_15: %d at (k_X, k_Y, k_Z, |S\'|, |N\'|, overlap) = %s' % best['S'])
    print('   largest |S\'| + |N\'| on Z_15: %d at %s' % best['S+N'])
    print('   largest |S\' u N\'| on Z_15: %d at %s' % best['union'], flush=True)
    for H in HEAVY:
        if H in bylist: print('      list %s: largest |S\' u N\'| on Z_15: %d at %s' % (H, bylist[H][0], bylist[H][1]), flush=True)
