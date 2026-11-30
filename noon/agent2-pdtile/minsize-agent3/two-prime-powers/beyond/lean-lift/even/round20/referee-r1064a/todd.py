# referee: pairs built so that the 3-splits of ten with classes of odd size have many pairs: the class of ten carries a structure of 5
# at its split level (the part prime to 3 is 5), the class of six is three pairs (or (3,3), (4,1,1) by tp.build) splitting later or earlier.
# Lemma A, A+ and the facts are asserted by tp.check_pair; then a short climb on P* with the two 3-splits kept.
import sys, time, random
import rf, tp, ts
def mk(rng, K, m):
    q3 = 3 ** K; jx = rng.randint(2, K - 1); r = rng.sample(range(5), 5); d = rng.sample(range(3), 3)
    kind = rng.choice(['541', '811', '631', '73', '55', '433', '532', '541', '811', '631'])
    def at(dg, deeper=0): return dg * 3 ** (jx - 1) + deeper * 3 ** jx
    if kind == '541':      # C_5 congruent to u modulo 5, C_4 the four other residues
        X3 = [at(d[0])] * 5 + [at(d[1])] * 4 + [at(d[2])]; r5 = [r[4]] * 5 + r[:4] + [r[4]]
    elif kind == '811':    # C_8 = five on one residue and three single residues, the two single elements on the fifth residue
        X3 = [at(d[0])] * 8 + [at(d[1]), at(d[2])]; r5 = [r[0]] * 5 + r[1:4] + [r[4], r[4]]
    elif kind == '631':    # C_6 = three on one residue and three single residues; C_3 and u on the fifth
        X3 = [at(d[0])] * 6 + [at(d[1])] * 3 + [at(d[2])]; r5 = [r[0]] * 3 + r[1:4] + [r[4]] * 3 + [r[4]]
    elif kind == '73':     # X_3 = (1,1,1) at a deeper level, X_7 = (5,1,1) or (3,3,1) at the same level
        l = rng.randint(jx + 1, K); sh = rng.choice([(5, 1, 1), (3, 3, 1)])
        X3 = [at(d[0], t * 3 ** (l - jx - 1)) for t, c in enumerate(sh) for _ in range(c)] + [at(d[1], t * 3 ** (l - jx - 1)) for t in range(3)]; r5 = [r[0]] * 10
    elif kind == '55':     # two classes of five: (3,1,1) at a deeper level each, or five residues
        l = rng.randint(jx + 1, K)
        X3 = [at(d[0], t * 3 ** (l - jx - 1)) for t, c in enumerate((3, 1, 1)) for _ in range(c)] + [at(d[1], t * 3 ** (l - jx - 1)) for t, c in enumerate((3, 1, 1)) for _ in range(c)]; r5 = [r[0]] * 10
        if rng.random() < 0.4: X3 = [at(d[0])] * 5 + [at(d[1])] * 5; r5 = r + r
    elif kind == '433':    # C_4 four equal; the classes of three (1,1,1) at a deeper level
        l = rng.randint(jx + 1, K)
        X3 = [at(d[0])] * 4 + [at(d[1], t * 3 ** (l - jx - 1)) for t in range(3)] + [at(d[2], t * 3 ** (l - jx - 1)) for t in range(3)]; r5 = [r[0]] * 10
    else:                  # (5,3,2): C_3 and C_2 the five residues, C_5 three on the residues of C_3 and a pair
        X3 = [at(d[0])] * 5 + [at(d[1])] * 3 + [at(d[2])] * 2; r5 = r[:3] + [r[0], r[0]] + r[:3] + r[3:]
    X = [rf.crt(a % q3, q3, x, m) for a, x in zip(X3, r5)]
    # Y: three pairs at a level above or below, congruent modulo 5 (so that all 20 signings of sum 0 are bad below its split level)
    jy = rng.randint(2, K); c5 = rng.randrange(5); dy = rng.sample(range(3), 3)
    Y3 = [1 + dy[t] * 3 ** (jy - 1) for t in range(3) for _ in range(2)]
    if rng.random() < 0.25: Y3 = [1 + dy[t % 2] * 3 ** (jy - 1) + (t // 2) * 3 ** (K - 1) * (1 if jy < K else 0) for t in range(6)]
    Y = [rf.crt(a % q3, q3, c5, m) for a in Y3]
    return X, Y, kind
if __name__ == '__main__':
    seed, secs = int(sys.argv[1]), float(sys.argv[2]); rng = random.Random(seed); t0 = time.time(); stats = {}; cnt = 0
    while time.time() - t0 < secs:
        K = rng.choice([3, 4, 4, 5]); m = 5; n = 3 ** K * m; ds = rf.divisors(n)
        X, Y, kind = mk(rng, K, m)
        if len(X) != 10: continue
        spx = rf.split3(X, n)[2]; spy = rf.split3(Y, n)[2]
        cur = tp.check_pair(X, Y, n, m, ds, stats); cnt += 1; stall = 0
        while stall < 15 and time.time() - t0 < secs:
            X2, Y2 = ts.mutate(rng, X, Y, K, m)
            if rf.split3(X2, n)[2] != spx or rf.split3(Y2, n)[2] != spy: stall += 0.3; continue
            s2 = tp.check_pair(X2, Y2, n, m, ds, stats); cnt += 1
            if s2[3] >= cur[3]:
                stall = 0 if s2[3] > cur[3] else stall + 1
                X, Y, cur = X2, Y2, s2
            else: stall += 1
    print('pairs built for the 3-splits of ten with classes of odd size: %d counted in %d s (seed %d), all assertions held' % (cnt, time.time() - t0, seed))
    for k in sorted(stats, key=str):
        v = stats[k]
        if isinstance(v, dict):
            print('%-18s met %6d, with pairs %6d | P* max %4d (bound there %4d) | P+ max %4d | Pmax %4d | exact with Z=zzzz %4d' % (k, v['n'], v['nz'], v['t2'][0], v['t2'][1], v['tp'][0], v['t1'][0], v['t0'][0]))
            print('      P* max at Z_%d X=%s Y=%s' % (v['t2'][3], v['t2'][4], v['t2'][5]))
        else: print('%-18s %s' % (k, v))
