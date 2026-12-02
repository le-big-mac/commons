# Referee: (1) the formula of s5max.py for the part of S' at 3^(j_0) 5^i against the exact counter, on random
# placements of heavy lists on Z_15 (there S' is that part);  (2) Remark B: the twelve pairs with 11, a sample of the
# choices of the two pairs that share a class of 11.
import sys, time, random, itertools
import numpy as np
import refcore as rc
import rowtest as rt
import placeref as pr
p = pr.p
def s5(kX, kY, kZ):
    tot = 0
    for a in range(-5, 6):
        for b in range(-4, 5):
            if a == 0 and b == 0: continue
            dist = {0: 1}
            for x, y, z in zip(kX, kY, kZ):
                nd = {}
                for zc in range(-z, z + 1):
                    w = p(z, zc) * p(x, zc + 2 * a) * p(y, zc + 2 * b)
                    if w:
                        for s, c in dist.items(): nd[s + zc] = nd.get(s + zc, 0) + c * w
                dist = nd
                if not dist: break
            for s, c in dist.items():
                if 3 * s + 10 * a + 10 * b != 0: tot += c
    return tot
def total(B, n):
    bad = np.zeros((4096, 4096), dtype=bool)
    for d in rc.divisors(n): bad |= rc.badat(B, d, 12)
    return int(bad.sum())
EX = {'XZ full': 0, 'YZ full': 0, 'both full': 0}
def exact(r, kX, kY, kZ):
    # on Z_15 the set N' of a union is its N_5 (no other prime): the formulas of Lemma S1086 (c) must be EXACT
    vXZ = tuple(x + z for x, z in zip(kX, kZ)); vYZ = tuple(y + z for y, z in zip(kY, kZ))
    a = pr.kind(vXZ); b = pr.kind(vYZ)
    if a == 'full':
        assert r['nXZ'] == pr.n5(vXZ) and r['wX'] == pr.wsum(kX, kZ, 8), ('XZ', kX, kZ, r['nXZ'], r['wX']); EX['XZ full'] += 1
    else:
        assert r['nXZ'] == 0, ('XZ not full', kX, kZ, r['nXZ'])
    if b == 'full':
        assert r['nYZ'] == pr.n5(vYZ) and r['wY'] == pr.wsum(kY, kZ, 10), ('YZ', kY, kZ, r['nYZ'], r['wY']); EX['YZ full'] += 1
    else:
        assert r['nYZ'] == 0, ('YZ not full', kY, kZ, r['nYZ'])
    if a == 'full' and b == 'full':
        assert r['pairs'] == pr.p55(kX, kY, kZ), ('P55', kX, kY, kZ, r['pairs']); EX['both full'] += 1
if __name__ == '__main__':
    rnd = random.Random(int(sys.argv[1])); tl = float(sys.argv[2]); t0 = time.time()
    P = rt.placements(); cnt = 0; nz = 0; top = 0
    while time.time() - t0 < tl:
        kp = rnd.choice(sorted(P.keys())); L, kX, kY, kZ = rnd.choice(P[kp])
        if rnd.random() < 0.5:
            # a placement with a large formula value: X u Z or Y u Z in one class
            cand = [q for q in P[kp][:4000] if max(q[2]) == 8 or max(q[3]) == 6]
            if cand: L, kX, kY, kZ = rnd.choice(cand)
        X = [3 * 5 * 0 + rt.crt((0, c), (3, 5)) for c, k in enumerate(kX) for _ in range(k)]
        Y = [rt.crt((1, c), (3, 5)) for c, k in enumerate(kY) for _ in range(k)]
        Z = [rt.crt((2, c), (3, 5)) for c, k in enumerate(kZ) for _ in range(k)]
        r = rc.analyse(X, Y, Z, 15)
        f = s5(kX, kY, kZ)
        assert r['Sp'] == f, (kX, kY, kZ, r['Sp'], f)
        exact(r, kX, kY, kZ)
        cnt += 1; nz += (f > 0); top = max(top, f)
    print('on Z_15 the formulas of (c) are exact (asserted): n_XZ = |N_5| and the weighted sum for X u Z full, the like for Y u Z, P55 for both full; cases:', EX)
    print('s5 formula against the exact count on Z_15: %d placements, %d of them with S\' not empty, the largest %d; equal in every case (asserted); %.0f s' % (cnt, nz, top, time.time() - t0))
    # (2)
    B25 = [1701, 1704, 3430, 6815, 8020, 8525, 11502, 15801, 21303, 26975, 29405, 38935]
    t1 = time.time(); res = {}
    pairs = list(itertools.combinations(range(12), 2)); rnd.shuffle(pairs)
    for (i, j) in pairs[:int(sys.argv[3])]:
        lab = {}; nxt = 1
        for t in range(12):
            if t == i or t == j: lab[t] = 0
            else: lab[t] = nxt; nxt += 1
        B = []
        for t, b in enumerate(B25):
            x = rt.crt((b, lab[t]), (42525, 11)); B += [x, x]
        v = total(B, 467775); res[v] = res.get(v, 0) + 1
    print('the twelve pairs of Z_42525 with 11, %s choices of the two pairs in one class of 11: totals %s; %.0f s' % (sys.argv[3], res, time.time() - t1))
