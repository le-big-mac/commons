# Referee: a counter for twenty-four elements given as three parts X (12), Y (8), Z (4) on Z_n: all 16777216 signings
# as triples (eta, kappa, zeta); badness of the WHOLE signing at every divisor from the definition (the linear criterion of
# reflib on the union; no Lemma T).  Held against the count of the multiset known of the row (3186660; III° 65376; N' 27392)
# and against lift_iii of ref_more on one lift.
import sys, time, itertools
import numpy as np
from reflib import *

def count24(name, n, X, Y, Z):
    t0 = time.time()
    B = list(X) + list(Y) + list(Z)
    K = v3(n)
    j0 = None
    for j in range(1, K + 1):
        if len(set(b % 3 ** j for b in B)) > 1:
            j0 = j
            break
    EX, EY, EZ = signmat(12), signmat(8), signmat(4)
    sX, sY, sZ = EX.sum(axis=1), EY.sum(axis=1), EZ.sum(axis=1)
    anybad = np.zeros((4096, 256, 16), dtype=bool)
    iii = np.zeros((4096, 256, 16), dtype=bool)
    nn = np.zeros((4096, 256, 16), dtype=bool)
    for d in divisors(n):
        ps = prime_factors(d)
        shifts = []
        for r in range(len(ps) + 1):
            for S in itertools.combinations(ps, r):
                shifts.append((sum(d // p for p in S) % d, -1 if r % 2 else 1))
        pos = {}
        cols = []
        for b in B:
            c = {}
            for s, sg in shifts:
                q = (b + s) % d
                if q not in pos:
                    pos[q] = len(pos)
                c[pos[q]] = c.get(pos[q], 0) + sg
            cols.append(c)
        M = np.zeros((len(pos), 24), dtype=np.int32)
        for i, c in enumerate(cols):
            for p, vv in c.items():
                M[p, i] += vv
        RX = np.ascontiguousarray(EX @ M[:, :12].T)
        RY = EY @ M[:, 12:20].T
        RZ = EZ @ M[:, 20:].T
        table = {}
        for i in range(4096):
            table.setdefault(RX[i].tobytes(), []).append(i)
        badd = np.zeros((4096, 256, 16), dtype=bool)
        for z in range(16):
            T = np.ascontiguousarray(-(RY + RZ[z][None, :]))
            for k in range(256):
                hit = table.get(T[k].tobytes())
                if hit:
                    badd[hit, k, z] = True
        anybad |= badd
        v = v3(d)
        if j0 is not None and v > j0:
            iii |= badd
        if v == 0:
            nn |= badd
    tot = sX[:, None, None] + sY[None, :, None] + sZ[None, None, :]
    f0 = tot == 0
    nbad = int(anybad.sum())
    n3 = int((iii & ~f0 & ~nn).sum())
    npr = int((nn & ~f0).sum())
    print('%s Z_%d, split level %s: %d bad signings of 16777216 (%d of sum 0, %d outside); |III°| = %d = 6 * %d + %d; |N\'(B)| = %d  [%d s]'
          % (name, n, j0, nbad, int(f0.sum()), nbad - int(f0.sum()), n3, n3 // 6, n3 % 6, npr, time.time() - t0))
    sys.stdout.flush()
    return nbad, n3, npr

if __name__ == '__main__':
    pr = lambda L: [x for x in L for _ in range(2)]
    r = count24('the multiset known of the row', 8505, pr([1242, 2430, 7830, 2919, 4377, 3408]), pr([1216, 3646, 5356, 4636]), pr([731, 5591]))
    assert r == (3186660, 65376, 27392), r
    print('equal to the text\'s 3186660, 65376, 27392')
    # the lift of the pair (a) as ref_more builds it, counted by this counter
    n = 405
    X = [0, 0, 18, 18, 81, 81, 164, 164, 244, 244, 252, 252]
    Y = [0, 0, 0, 0, 165, 165, 330, 330]
    K, m = 4, 5
    lift = lambda x, t: crt([(3 * (x % 3 ** K) + t) % 3 ** (K + 1), x % m], [3 ** (K + 1), m])
    count24('(a) lifted, Z = four equal elements', 3 * n, [lift(x, 0) for x in X], [lift(y, 1) for y in Y], [lift(0, 2)] * 4)
