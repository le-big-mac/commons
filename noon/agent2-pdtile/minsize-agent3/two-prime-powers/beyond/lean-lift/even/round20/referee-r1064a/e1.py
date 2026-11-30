# referee: tests of what I add (E1): (1) on moduli 27*m (81 not dividing n, first split at level 1) the pairs number at most 784
# (asserted inside tp.check_pair for every such pair; here only such moduli are used, with a climb on P*);
# (2) whenever a pair has 824 pairs (P* or exact), the necessary conditions (a) or (b) of my report hold (asserted).
import sys, time, random
import rf, tp, ts, todd
def cond824(X, Y, n, ds):
    fx = tp.facts(X, n, ds); fy = tp.facts(Y, n, ds)
    if fx['sp'] != (6, 2, 2) or fy['nO'] == 0: return False
    X6 = [X[i] for i in fx['parts'][0]]; f6 = tp.facts(X6, n, ds)
    jx, jy, j6 = fx['j'], fy['j'], f6['j']; vy = min(fy['vO'])
    a = fy['sp'] == (2, 2, 2) and f6['nO'] > 0 and jx < jy == vy < j6
    b = f6['sp'] == (2, 2, 2) and fy['nO'] > 0 and jx < j6 < jy and min(f6['vO']) == j6
    return a or b
if __name__ == '__main__':
    seed, secs = int(sys.argv[1]), float(sys.argv[2]); rng = random.Random(seed); stats = {}
    # part 1
    t0 = time.time(); cnt = 0; mx = 0
    while time.time() - t0 < secs / 2:
        K = 3; m = rng.choice([1, 1, 5, 5, 7, 35]); n = 27 * m; ds = rf.divisors(n)
        if m == 5 and rng.random() < 0.3: X, Y, _ = todd.mk(rng, K, m)
        else: X, Y = tp.build(rng, K, m, rng.choice(['target', 'random']))
        cur = tp.check_pair(X, Y, n, m, ds, stats); cnt += 1; stall = 0; mx = max(mx, cur[3])
        while stall < 25 and time.time() - t0 < secs / 2:
            X2, Y2 = ts.mutate(rng, X, Y, K, m); s2 = tp.check_pair(X2, Y2, n, m, ds, stats); cnt += 1; mx = max(mx, s2[3])
            if s2[3] >= cur[3]: stall = 0 if s2[3] > cur[3] else stall + 1; X, Y, cur = X2, Y2, s2
            else: stall += 1
    print('E1 (1): pairs of classes on moduli 27*m counted: %d in %d s, "at most 784" asserted on every one and held; largest P* met: %d' % (cnt, time.time() - t0, mx))
    # part 2
    brief = [571, 571, 656, 656, 777, 777, 822, 822, 1061, 1061, 1111, 1111, 1651, 1651, 1833, 1833, 2109, 2109, 2430, 2430]
    trees = [([0, 0, 9, 9, 18, 18, 3, 3, 6, 6], [1, 1, 28, 28, 55, 55], 5, 1), ([0, 0, 27, 27, 54, 54, 3, 3, 6, 6], [1, 1, 10, 10, 19, 19], 5, 1)]
    cl = {}
    for b in brief: cl.setdefault(b % 3, []).append(b)
    Xb = [b - b % 3 for c in cl.values() if len(c) == 10 for b in c]; Yb = [b - b % 3 + 1 for c in cl.values() if len(c) == 6 for b in c]
    Xb = [rf.crt(x % 81, 81, b % 35, 35) for x, b in zip(Xb, [b for c in cl.values() if len(c) == 10 for b in c])]
    Yb = [rf.crt(y % 81, 81, b % 35, 35) for y, b in zip(Yb, [b for c in cl.values() if len(c) == 6 for b in c])]
    trees.append((Xb, Yb, 4, 35))
    t0 = time.time(); c2 = 0; hits = 0
    while time.time() - t0 < secs / 2:
        X, Y, K, m = rng.choice(trees); n = 3 ** K * m; ds = rf.divisors(n)
        for _ in range(rng.choice([0, 1, 1, 2, 3])): X, Y = ts.mutate(rng, X, Y, K, m)
        s = tp.check_pair(X, Y, n, m, ds, stats); c2 += 1
        if s[3] == 824 or s[0] == 824:
            hits += 1
            assert cond824(X, Y, n, ds), ('824 without (a) or (b)', X, Y, n)
    print('E1 (2): pairs near the trees with 824 counted: %d in %d s; with 824 pairs: %d; the conditions (a) or (b) asserted on each of them and held' % (c2, time.time() - t0, hits))
