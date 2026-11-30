"""Role T21.  Theorem 2's count: systems on Z_4849845 with the single structure at each of 3, 5, 7, 11, 13, 17, 19
(level 1), S_3, S_5, S_7 pairwise disjoint, S_3 and S_5 inside the class of eleven of 11 and inside the class of nine
of 13, for every pair (j, h): j = the number of elements of T_13 outside S_3 u S_5 that lie in T_11, h = the number
of elements of T_19 in T_11 outside S_3 u S_5.  Exact count (lib21) against 248462 - j(j+1) - 2h.
usage: kind21.py SEED"""
import sys, random, time
import lib21
rng = random.Random(int(sys.argv[1])); t0 = time.time(); M = 21; n = 3 * 5 * 7 * 11 * 13 * 17 * 19
def system(j, h):
    perm = list(range(M)); rng.shuffle(perm)
    S3 = perm[0:2]; S5 = perm[2:6]; Y = perm[6:11]; rest = perm[11:]
    Z = Y[:j] + rng.sample(rest, 3 - j)
    T = {11: S3 + S5 + Y, 13: S3 + S5 + Z}
    S7 = rng.sample(perm[6:], 6)
    T[17] = rng.sample(perm, 5)
    T[19] = rng.sample(Y, h) + rng.sample(S3 + S5 + rest, 3 - h)
    res = {}
    for p, S in ((3, S3), (5, S5), (7, S7)):
        digs = rng.sample(range(p), p); res[p] = {t: digs[0] for t in range(M)}
        for d, s in zip(digs[1:], S): res[p][s] = d
    for q in (11, 13, 17, 19):
        digs = rng.sample(range(q), q); res[q] = {t: digs[0] for t in T[q]}; k = 1
        for t in range(M):
            if t not in T[q]: res[q][t] = digs[k]; k += 1
    ps = (3, 5, 7, 11, 13, 17, 19)
    return [lib21.crt([res[p][t] for p in ps], ps) for t in range(M)]
ok = 0
for j in range(4):
    for h in range(4):
        B = system(j, h); cnt, byd = lib21.count(B, n, detail=True)
        want = 248462 - j * (j + 1) - 2 * h
        print('j = %d, h = %d: exact count %d, formula %d; by the least divisor: %s' % (j, h, cnt, want, byd))
        assert cnt == want, (B, cnt, want); ok += 1
        if (j, h) in ((0, 0), (0, 1)): print('   the multiset:', B)
print('seed %s: %d systems, one for each (j, h) with 0 <= j, h <= 3: the exact count equals 248462 - j(j+1) - 2h in every one (asserted); seconds %d' % (sys.argv[1], ok, time.time() - t0))
