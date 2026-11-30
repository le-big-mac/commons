# referee: search for a pair of classes (ten, six) with more pairs than 824 (828), by climbing on my pair-level counts.
# objective 't0': the exact number of pairs when Z is four equal elements (III0 = 6 x it); 't1': Pmax, an upper bound for every Z.
import sys, time, random
import numpy as np
import rf, tp
def score(X, Y, n, m, ds, stats):
    t0, t1, tpp, t2, c = tp.check_pair(X, Y, n, m, ds, stats)     # asserts Lemma A, A+, the facts
    return t0, t1, tpp, t2, c
def mutate(rng, X, Y, K, m):
    X, Y = list(X), list(Y); q3 = 3 ** K
    C = X if rng.random() < 0.6 else Y
    i = rng.randrange(len(C)); old = C[i]
    twins = [t for t in range(len(C)) if C[t] == old]
    a, r = old % q3, old % m
    kind = rng.random()
    if kind < 0.5:
        l = rng.randint(2, K); dg = (a // 3 ** (l - 1)) % 3; nd = rng.choice([x for x in range(3) if x != dg]); a += (nd - dg) * 3 ** (l - 1)
    elif kind < 0.8 and m > 1:
        r = rng.choice(C) % m if rng.random() < 0.6 else rng.randrange(m)
    else:
        o = rng.choice(C); a, r = o % q3, (o % m if rng.random() < 0.5 else r)
    new = rf.crt(a, q3, r, m)
    if rng.random() < 0.6:
        for t in twins[:2]: C[t] = new
    else: C[i] = new
    return X, Y
if __name__ == '__main__':
    seed, secs, obj = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
    rng = random.Random(seed); tstart = time.time(); stats = {}; best = (-1,); nev = 0; starts = 0
    brief = [571, 571, 656, 656, 777, 777, 822, 822, 1061, 1061, 1111, 1111, 1651, 1651, 1833, 1833, 2109, 2109, 2430, 2430]
    B1 = [0, 0, 81, 81, 162, 162, 27, 27, 54, 54, 1, 1, 4, 4, 7, 7]
    tree816 = [rf.crt(r, 243, x, 5) for r, x in zip(B1, [0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 0, 1, 0, 1, 0, 1])]
    def norm(B, n, K, m, K2, m2):
        # move a multiset from Z_(3^K m) to Z_(3^K2 m2) (m | m2), classes: ten -> 0 mod 3, six -> 1 mod 3
        cl = {}
        for b in B: cl.setdefault(b % 3, []).append(b)
        X = [b for c in cl.values() if len(c) == 10 for b in c]; Y = [b for c in cl.values() if len(c) == 6 for b in c]
        def mv(b, first):
            a = b % 3 ** K; a = a - a % 3 + first
            return rf.crt(a, 3 ** K2, b % m, m2)
        return [mv(b, 0) for b in X], [mv(b, 1) for b in Y]
    seeds = [('brief', norm(brief, 2835, 4, 35, 4, 35), 4, 35), ('brief5', norm(brief, 2835, 4, 35, 5, 35), 5, 35), ('tree816', norm(tree816, 1215, 5, 5, 5, 5), 5, 5), ('tree816-35', norm(tree816, 1215, 5, 5, 5, 35), 5, 35)]
    log = []
    while time.time() - tstart < secs:
        starts += 1; pick = rng.random()
        if pick < 0.6:
            name, (X, Y), K, m = rng.choice(seeds)
        else:
            K, m = rng.choice([(4, 1), (5, 1), (4, 5), (5, 5), (4, 35), (4, 7)]); name = 'random target'
            X, Y = tp.build(rng, K, m, 'target')
        n = 3 ** K * m; ds = rf.divisors(n)
        cur = score(X, Y, n, m, ds, stats); nev += 1
        key = (lambda s: (s[0], s[1])) if obj == 't0' else (lambda s: (s[1], s[0]))
        # a few random kicks first, then climb
        for _ in range(rng.choice([0, 1, 2, 4])): X, Y = mutate(rng, X, Y, K, m)
        cur = score(X, Y, n, m, ds, stats); nev += 1; stall = 0
        while stall < 60 and time.time() - tstart < secs:
            X2, Y2 = mutate(rng, X, Y, K, m)
            s2 = score(X2, Y2, n, m, ds, stats); nev += 1
            if key(s2) >= key(cur):
                if key(s2) > key(cur): stall = 0
                else: stall += 1
                X, Y, cur = X2, Y2, s2
            else: stall += 1
        if (cur[0], cur[1]) > best[:2]: best = (cur[0], cur[1], cur[4], n, sorted(X), sorted(Y), name)
        log.append((cur[0], cur[1], cur[4], name, n))
    print('search for pairs: objective %s, seed %d, %d s: starts %d, pairs of classes counted %d (Lemma A and A+ asserted on every one)' % (obj, seed, time.time() - tstart, starts, nev))
    print('largest exact number of pairs with Z four equal elements (t0): %d; with it Pmax %d; case %s; Z_%d X=%s Y=%s (start: %s)' % best)
    print('largest Pmax at the end of a climb:', max(l[1] for l in log), '; ends of climbs with t0 = 824:', sum(1 for l in log if l[0] == 824), '; with t0 > 824:', sum(1 for l in log if l[0] > 824), '; with Pmax > 824:', sum(1 for l in log if l[1] > 824))
    by = {}
    for l in log: by[l[3]] = max(by.get(l[3], (0, 0)), (l[0], l[1]))
    print('best (t0, Pmax) by kind of start:', by)
    for k in sorted(stats, key=str):
        v = stats[k]
        if isinstance(v, dict): print('%-18s met %6d | P* max %4d (bound there %4d) | P+ max %4d | Pmax %4d | exact %4d' % (k, v['n'], v['t2'][0], v['t2'][1], v['tp'][0], v['t1'][0], v['t0'][0]))
