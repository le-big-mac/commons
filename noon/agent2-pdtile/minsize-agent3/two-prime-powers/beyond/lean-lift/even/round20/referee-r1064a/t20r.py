# referee: whole multisets of twenty elements with first split (10,6,4): III outside F_0 and N' from the definition (t20.pieces),
# held against 6 x the case number of Lemma A, against 4968 and 4944, and against my pair-level counts (tp.pairs).
import sys, time, random
import numpy as np
import rf, tp, t20
def run(seed, secs, kind):
    rng = random.Random(seed); t0 = time.time(); stats = {}; cnt = 0; mx = (0,); mxout = (0,); byc = {}
    MODS = [(3, 1), (4, 1), (3, 5), (4, 5), (3, 7), (3, 35), (4, 35), (4, 7), (5, 1), (5, 5)]
    while time.time() - t0 < secs:
        K, m = rng.choice(MODS); n = 3 ** K * m; ds = rf.divisors(n)
        X, Y = tp.build(rng, K, m, kind)
        fx = tp.facts(X, n, ds); fy = tp.facts(Y, n, ds); vY = min(fy['vO']) if fy['nO'] else None
        Pst, Ppl, Pmx, T0 = tp.pairs(fx, fy, n, ds, m)
        if int(Pst.sum()) == 0 and rng.random() < 0.8: continue
        c, numA, numAp = tp.case(fx, fy, vY)
        zk = rng.choice(['same', 'same', 'pairs', 'pal', 'rand'])
        q3 = 3 ** K
        if zk == 'same': z3 = [2] * 4; zm = [rng.randrange(m)] * 4
        elif zk == 'pairs':
            a, b = 2 + 3 * rng.randrange(q3 // 3), 2 + 3 * rng.randrange(q3 // 3); z3 = [a, a, b, b]; r1, r2 = rng.randrange(m), rng.randrange(m); zm = [r1, r1, r2, r2]
        elif zk == 'pal':
            pal = [2 + 3 * rng.randrange(q3 // 3) for _ in range(2)]; z3 = [rng.choice(pal) for _ in range(4)]; pm = [rng.randrange(m) for _ in range(2)]; zm = [rng.choice(pm) for _ in range(4)]
        else: z3 = [2 + 3 * rng.randrange(q3 // 3) for _ in range(4)]; zm = [rng.randrange(m) for _ in range(4)]
        Z = [rf.crt(a, q3, r, m) for a, r in zip(z3, zm)]
        B = list(X) + list(Y) + Z
        p = t20.pieces(B, n)
        assert p['sp'] == (10, 6, 4) and p['j0'] == 1, (B, n, p['sp'])
        assert p['III0'] <= 6 * numA <= 4968, ('LEMMA A on twenty', c, B, n, p['III0'], numA)
        assert p['III0'] <= 6 * numAp <= 4944, ('LEMMA A+ on twenty', c, B, n, p['III0'], numAp)
        assert p['III0'] <= 6 * int(Pmx.sum()), ('pair level Pmax', B, n)
        if len(set(Z)) == 1: assert p['III0'] == 6 * int(T0.sum()), ('pair level exact', B, n, p['III0'], int(T0.sum()))
        assert p['out'] <= 34422 and p['bad'] <= 219178, ('THEOREM / RECORD', B, n, p['bad'])
        cnt += 1; mx = max(mx, (p['III0'], n, tuple(B))); mxout = max(mxout, (p['bad'], n, tuple(B)))
        v = byc.setdefault(c, [0, 0, 0, None]); v[0] += 1
        if p['III0'] > v[1] or v[3] is None: v[1] = p['III0']; v[2] = 6 * numA; v[3] = (n, B)
    print('multisets of twenty elements with first split (10,6,4) checked, all assertions held: %d in %d s; seed %d kind %s' % (cnt, time.time() - t0, seed, kind))
    print('largest III outside F_0 and N\': %d on Z_%d %s' % (mx[0], mx[1], list(mx[2])))
    print('largest number of bad signings: %d on Z_%d %s' % (mxout[0], mxout[1], list(mxout[2])))
    for c in sorted(byc): print('  %-18s multisets %5d  largest III0 %5d  (6 x case number at it: %5d)  Z_%d %s' % (c, byc[c][0], byc[c][1], byc[c][2], byc[c][3][0], byc[c][3][1]))
if __name__ == '__main__': run(int(sys.argv[1]), float(sys.argv[2]), sys.argv[3])
