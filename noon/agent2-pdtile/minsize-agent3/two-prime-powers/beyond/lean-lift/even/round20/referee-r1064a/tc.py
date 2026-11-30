# referee: for every 3-split of the class of ten in turn (and the 3-splits (2,2,2), (3,3), (4,1,1) of the class of six), build a pair,
# then climb on the number of pairs P* (the set of the proof of Lemma A) while the two 3-splits are kept. Lemma A, A+ and the facts
# are asserted on every pair counted (tp.check_pair). Records the largest numbers by case.
import sys, time, random
import rf, tp, ts
if __name__ == '__main__':
    seed, secs = int(sys.argv[1]), float(sys.argv[2]); rng = random.Random(seed); tstart = time.time(); stats = {}; nev = 0; climbs = 0
    SPX = [s for s in tp.O10 if s != (10,)]; turn = 0
    MODS = [(4, 1), (5, 1), (4, 5), (3, 5), (4, 7), (3, 35), (4, 35), (3, 1)]
    while time.time() - tstart < secs:
        spx = SPX[turn % len(SPX)]; turn += 1
        K, m = rng.choice(MODS); n = 3 ** K * m; ds = rf.divisors(n)
        for _ in range(200):
            X, Y = tp.build(rng, K, m, 'target')
            if rf.split3(X, n)[2] == spx and rf.split3(Y, n)[2] in ((2,2,2), (3,3), (4,1,1)): break
        else: continue
        spy = rf.split3(Y, n)[2]
        cur = tp.check_pair(X, Y, n, m, ds, stats); nev += 1; stall = 0; climbs += 1
        while stall < 40 and time.time() - tstart < secs:
            X2, Y2 = ts.mutate(rng, X, Y, K, m)
            if rf.split3(X2, n)[2] != spx or rf.split3(Y2, n)[2] != spy: stall += 0.2; continue
            s2 = tp.check_pair(X2, Y2, n, m, ds, stats); nev += 1
            if (s2[3], s2[0]) >= (cur[3], cur[0]):
                stall = 0 if (s2[3], s2[0]) > (cur[3], cur[0]) else stall + 1
                X, Y, cur = X2, Y2, s2
            else: stall += 1
    print('climbs by 3-split: %d climbs, %d pairs of classes counted in %d s (seed %d); Lemma A, A+, Facts K, II10, O10+, U10 asserted on every one' % (climbs, nev, time.time() - tstart, seed))
    for k in sorted(stats, key=str):
        v = stats[k]
        if isinstance(v, dict):
            print('%-18s met %6d, with pairs %6d | P* max %4d (bound there %4d) | P+ max %4d | Pmax %4d | exact with Z=zzzz %4d' % (k, v['n'], v['nz'], v['t2'][0], v['t2'][1], v['tp'][0], v['t1'][0], v['t0'][0]))
            print('      P* max at Z_%d X=%s Y=%s' % (v['t2'][3], v['t2'][4], v['t2'][5]))
        else: print('%-18s %s' % (k, v))
