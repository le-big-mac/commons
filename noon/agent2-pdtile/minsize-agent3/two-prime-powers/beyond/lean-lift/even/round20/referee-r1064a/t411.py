# referee: the class of six with 3-split (4,1,1) and O(Y) not empty (the four and one single element are a full group (1^5) at 5,
# the two single elements congruent modulo 5), against classes of ten; Lemma A (case (C2a) with 508, case (C2b)) asserted by tp.check_pair.
import sys, time, random
import rf, tp
if __name__ == '__main__':
    seed, secs = int(sys.argv[1]), float(sys.argv[2]); rng = random.Random(seed); t0 = time.time(); stats = {}; cnt = 0; withO = 0
    while time.time() - t0 < secs:
        K = rng.choice([3, 4, 4, 5]); m = rng.choice([5, 5, 35]); n = 3 ** K * m; ds = rf.divisors(n); q3 = 3 ** K
        X, _ = tp.build(rng, K, m, rng.choice(['target', 'random']))
        if rng.random() < 0.6:      # X congruent modulo m, or five pairs modulo 5: many signings of N(X)
            r = rng.randrange(m); X = [rf.crt(x % q3, q3, r, m) for x in X]
        j = rng.randint(2, K); c = rng.randrange(5); oth = [x for x in range(5) if x != c]; dg = rng.sample(range(3), 3)
        base = 1 + sum(rng.randrange(3) * 0 for _ in range(1))
        def addr(d, deeper): return base + d * 3 ** (j - 1) + deeper
        four = [addr(dg[0], (rng.randrange(3 ** (K - j)) * 3 ** j if (K > j and rng.random() < 0.4) else 0)) for _ in range(4)]
        Y3 = four + [addr(dg[1], 0), addr(dg[2], 0)]; r5 = oth + [c, c]
        if rng.random() < 0.15: r5[rng.randrange(6)] = rng.randrange(5)
        rest = m // 5; rr = rng.randrange(rest) if rest > 1 else 0
        Y = [rf.crt(a, q3, rf.crt(r, 5, rr, rest) if rest > 1 else r, m) for a, r in zip(Y3, r5)]
        res = tp.check_pair(X, Y, n, m, ds, stats); cnt += 1
    print('pairs with Y of 3-split (4,1,1) built: %d in %d s, all assertions held; classes of six with O not empty by 3-split: %s' % (cnt, time.time() - t0, {k: v for k, v in stats.items() if str(k).startswith('K_O')}))
    for k in sorted(stats, key=str):
        v = stats[k]
        if isinstance(v, dict): print('%-18s met %6d, with pairs %6d | P* max %4d (bound there %4d) | P+ max %4d | Pmax %4d | exact with Z=zzzz %4d   at Z_%d X=%s Y=%s' % (k, v['n'], v['nz'], v['t2'][0], v['t2'][1], v['tp'][0], v['t1'][0], v['t0'][0], v['t2'][3], v['t2'][4], v['t2'][5]))
