# referee: whole multisets of twenty elements near the best ones (the brief's with 4944, the named tree with 4896, my Z_1215 multiset),
# X and Y moved by up to three random moves, Z replaced at random; III outside F_0 and N' from the definition (t20.pieces),
# held against 6 x the case number of Lemma A and A+ (from tp.case), 4944, and the theorem's 219178.
import sys, time, random
import rf, tp, ts, t20
if __name__ == '__main__':
    seed, secs = int(sys.argv[1]), float(sys.argv[2]); rng = random.Random(seed); t0 = time.time(); cnt = 0; mx = (0,); mxbad = (0,); hist = {}
    brief = [571, 571, 656, 656, 777, 777, 822, 822, 1061, 1061, 1111, 1111, 1651, 1651, 1833, 1833, 2109, 2109, 2430, 2430]
    B1 = [0, 0, 81, 81, 162, 162, 27, 27, 54, 54, 1, 1, 4, 4, 7, 7, 2, 2, 2, 2]
    tree816 = [rf.crt(r, 243, x, 5) for r, x in zip(B1, [0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 0, 1, 0, 1, 0, 1, 0, 0, 0, 0])]
    a3 = [0, 0, 27, 27, 54, 54, 9, 9, 18, 18, 1, 1, 82, 82, 163, 163, 2, 2, 2, 2]
    mine = [rf.crt(a, 243, r, 5) for a, r in zip(a3, [0, 0, 1, 1, 2, 2, 3, 3, 4, 4] + [0] * 10)]
    bases = [('brief', brief, 4, 35), ('tree816', tree816, 5, 5), ('mine', mine, 5, 5), ('brief', brief, 4, 35)]
    def classes(B):
        cl = {}
        for b in B: cl.setdefault(b % 3, []).append(b)
        return [c for c in cl.values() if len(c) == 10][0], [c for c in cl.values() if len(c) == 6][0], [c for c in cl.values() if len(c) == 4][0]
    while time.time() - t0 < secs:
        name, B, K, m = rng.choice(bases); n = 3 ** K * m; ds = rf.divisors(n); q3 = 3 ** K
        X, Y, Z = classes(B); zc = Z[0] % 3
        for _ in range(rng.choice([0, 0, 1, 1, 2, 3])): X, Y = ts.mutate(rng, X, Y, K, m)
        zk = rng.choice(['keep', 'same', 'pairs', 'pal', 'rand'])
        if zk == 'same': Z = [rf.crt(zc + 3 * rng.randrange(q3 // 3), q3, rng.randrange(m), m)] * 4
        elif zk == 'pairs': a = rf.crt(zc + 3 * rng.randrange(q3 // 3), q3, rng.randrange(m), m); b = rf.crt(zc + 3 * rng.randrange(q3 // 3), q3, rng.randrange(m), m); Z = [a, a, b, b]
        elif zk == 'pal': pal = [rf.crt(zc + 3 * rng.randrange(q3 // 3), q3, rng.choice(B) % m, m) for _ in range(2)]; Z = [rng.choice(pal) for _ in range(4)]
        elif zk == 'rand': Z = [rf.crt(zc + 3 * rng.randrange(q3 // 3), q3, rng.choice(B) % m if rng.random() < 0.7 else rng.randrange(m), m) for _ in range(4)]
        fx = tp.facts(X, n, ds); fy = tp.facts(Y, n, ds); vY = min(fy['vO']) if fy['nO'] else None
        c, numA, numAp = tp.case(fx, fy, vY)
        BB = list(X) + list(Y) + list(Z); p = t20.pieces(BB, n)
        assert p['sp'] == (10, 6, 4), (BB, n)
        assert p['III0'] <= 6 * numA <= 4968, ('LEMMA A on twenty', c, BB, n, p['III0'], numA)
        assert p['III0'] <= 6 * numAp <= 4944, ('LEMMA A+ on twenty', c, BB, n, p['III0'], numAp)
        assert p['out'] <= 34422 and p['bad'] <= 219178, ('THEOREM / RECORD', BB, n, p['bad'])
        cnt += 1; mx = max(mx, (p['III0'], n, tuple(BB))); mxbad = max(mxbad, (p['bad'], n, tuple(BB)))
        hist[c] = max(hist.get(c, 0), p['III0'])
    print('multisets of twenty elements near the best ones: %d in %d s, all assertions held (seed %d)' % (cnt, time.time() - t0, seed))
    print("largest III outside F_0 and N': %d on Z_%d %s" % (mx[0], mx[1], list(mx[2])))
    print('largest number of bad signings: %d on Z_%d %s' % (mxbad[0], mxbad[1], list(mxbad[2])))
    print('largest III0 by case:', hist)
