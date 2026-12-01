"""R886: the census on Z_15 for ANY first split (x, y, z) of twenty-two elements with three even classes (COUNTS on Z_15 by the
formula of census15.py; they bound nothing).  For every triple of vectors (k_X, k_Y, k_Z) of the numbers of elements of the three classes
in the five classes modulo 5: |S'| = sum over the pairs (d_1, d_2) of even numbers, not both 0, of prod_t f(k_X(t), k_Y(t), k_Z(t); d_1, d_2),
f = the number of signings of a class modulo 5 with sigma_Y - sigma_X = d_1 and sigma_Z - sigma_X = d_2; pairs with 3 | d_1 + d_2 can hold
signings of sum 0 and are LEFT OUT when they can occur (then the count of S' is from below; the program says so);
|N'| = the signings with five equal sums other than 0.  k_Z runs over the partitions of z into at most five parts, k_X and k_Y over all
vectors.  Prints the largest |S'| and the largest |S'| + |N'| with their vectors.
usage: census15b.py x,y,z [x,y,z ...]"""
import sys, math, itertools
import numpy as np
def p(k, s):
    if abs(s) > k or (k + s) % 2: return 0
    return math.comb(k, (k + s) // 2)
def comps(tot, parts):
    if parts == 1: yield (tot,); return
    for a in range(tot + 1):
        for r in comps(tot - a, parts - 1): yield (a,) + r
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
    F = np.zeros((len(DP), x + 1, y + 1, z + 1), dtype=np.int64)
    for q, (d1, d2) in enumerate(DP):
        for a in range(x + 1):
            for b in range(y + 1):
                for c in range(z + 1):
                    F[q, a, b, c] = sum(p(a, s) * p(b, s + d1) * p(c, s + d2) for s in range(-x, x + 1))
    P = np.array([[p(k, s) for s in range(-22, 23)] for k in range(23)], dtype=np.int64)
    best = {'S': (-1, None), 'S+N': (-1, None)}; ntr = 0
    for kz in PZ:
        Sp = np.zeros((len(KX), len(KY)), dtype=np.int64)
        for q in range(len(DP)):
            v = np.ones((len(KX), len(KY)), dtype=np.int64)
            for t in range(5): v *= F[q][KX[:, t][:, None], KY[:, t][None, :], kz[t]]
            Sp += v
        size = KX[:, None, :] + KY[None, :, :] + np.array(kz)[None, None, :]
        N5 = np.zeros((len(KX), len(KY)), dtype=np.int64)
        for s in range(-22, 23):
            if s == 0: continue
            v = np.ones((len(KX), len(KY)), dtype=np.int64)
            for t in range(5): v *= P[size[:, :, t], s + 22]
            N5 += v
        ntr += Sp.size
        for name, arr in (('S', Sp), ('S+N', Sp + N5)):
            i, j = np.unravel_index(arr.argmax(), arr.shape)
            if arr[i, j] > best[name][0]: best[name] = (int(arr[i, j]), ([int(v) for v in KX[i]], [int(v) for v in KY[j]], list(kz), int(Sp[i, j]), int(N5[i, j])))
    print('first split (%d,%d,%d): %d triples of vectors; pairs (d_1, d_2) counted: %s; left out (3 | d_1 + d_2): %s' % (x, y, z, ntr, DP, left or 'none'))
    print('   largest |S\'| on Z_15: %d at (k_X, k_Y, k_Z, |S\'|, |N\'|) = %s' % best['S'])
    print('   largest |S\'| + |N\'| on Z_15: %d at %s' % best['S+N'], flush=True)
