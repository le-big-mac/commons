# Referee's second set of runs: the special 3-splits of Lemma P by trees with palettes and climbs,
# named pairs for (C1) and (C2a), and the finer number 11696 for (8,4,2) (the model's sub-case (iii)).
import sys, time, random
import refpairs as R
import refgen as G

FINE = []


def look(X, Y, n):
    res = R.analyse(X, Y, n)
    R.record(res, X, Y, n)
    if res[1].startswith('C2b (8, 4, 2)') and res[0] > 11696:
        FINE.append((res[0], n, X, Y))
        print('ABOVE 11696 in (8,4,2): %d on Z_%d X=%s Y=%s' % (res[0], n, X, Y), flush=True)
    return res


def run(mode, seed, seconds):
    rng = random.Random(seed)
    t0 = time.time()
    starts = 0
    best = -1
    while time.time() - t0 < seconds:
        if mode == 'special':
            n = rng.choice((81 * 5, 243 * 5, 81 * 35, 243, 729, 81 * 25, 243 * 7))
            P = G.Pair(n)
            split = rng.choice(((8, 4, 2), (8, 4, 2), (6, 4, 4), (6, 4, 4), (6, 6, 2), (6, 6, 2), (9, 5), (5, 5, 4), (7, 4, 3)))
            G.make_X_split(rng, P, split, 0)
            G.make_Y(rng, P, rng.choice(('222', '222', '222', '33', None)))
            steps = 30
        elif mode == 'near644':
            # near the named pair with 11896: X_6 three pairs in three classes modulo 5, the fours in the two others
            n = rng.choice((27 * 5, 81 * 5, 243 * 5, 81 * 25, 81 * 35, 27 * 25))
            P = G.Pair(n)
            K = P.K
            m = P.m
            l6 = rng.randrange(1, K)
            perm = list(range(5))
            rng.shuffle(perm)
            X = []
            f = R.factor(m)

            def resid(c5):
                x = 0
                cur = 1
                for p, k in f.items():
                    q = p ** k
                    r = (c5 + 5 * (rng.randrange(q // 5) if rng.random() < 0.3 else 0)) if p == 5 else (rng.randrange(q) if rng.random() < 0.3 else 0)
                    while x % q != r % q:
                        x += cur
                    cur *= q
                return x
            for u in range(3):
                ds = [0] * K
                ds[l6] = u
                rm = resid(perm[u])
                X += [[G.digits_to_int(ds), rm]] * 2
            X = [e[:] for e in X]
            for c in (1, 2):
                for t in (3, 4):
                    ds = [c] + [rng.randrange(3) if rng.random() < 0.1 else 0 for _ in range(1, K)]
                    rm = resid(perm[t])
                    X += [[G.digits_to_int(ds), rm], [G.digits_to_int(ds), rm]]
            P.X = X
            P.fixX = 1
            G.make_Y(rng, P, rng.choice(('222', '222', '222', None)))
            steps = 40
        else:
            raise ValueError(mode)
        starts += 1
        X = P.ints(P.X)
        Y = P.ints(P.Y)
        cur = look(X, Y, P.n)[0]
        for st in range(steps):
            if time.time() - t0 > seconds:
                break
            Q = P.copy()
            Q.move(rng)
            X = Q.ints(Q.X)
            Y = Q.ints(Q.Y)
            c = look(X, Y, Q.n)[0]
            if c >= cur and (c > cur or rng.random() < 0.6):
                P = Q
                cur = c
        best = max(best, cur)
    print('mode %s seed %d: %d starts, largest |PP| at the end of a climb %d, %.0f s; pairs of (8,4,2) above 11696: %d'
          % (mode, seed, starts, best, time.time() - t0, len(FINE)))
    R.report()


if __name__ == '__main__':
    if sys.argv[1] == 'named':
        T = [97, 97, 127, 127, 298, 298, 469, 469, 481, 481, 500, 500, 870, 870]   # T14's multiset on Z_945
        X3 = [3 * b for b in T]                                                      # on Z_2835, split level 2
        named = [
            ('(C2a): 3 * (T14\'s multiset) on Z_2835, Y three pairs split at level 1, in one class modulo 35', X3, [0, 0, 70, 70, 140, 140], 2835),
            ('(C2a): the same X, each pair of Y two elements that differ by 81', X3, [0, 81, 70, 151, 140, 221], 2835),
            ('(C2a): the same X, each pair of Y two elements that differ by 405', X3, [0, 405, 70, 475, 140, 545], 2835),
            ('(C2a): the same X, each pair of Y two elements that differ by 567', X3, [0, 567, 70, 637, 140, 707], 2835),
            ('(C2a): T14\'s multiset on Z_945 itself (split level 1), Y three pairs split at level 1, one class modulo 35', T, [0, 0, 70, 70, 140, 140], 945),
            ('(C2a): 9 * (T14\'s multiset) on Z_8505, Y split at level 2', [9 * b for b in T], [0, 0, 3 * 70, 3 * 70, 3 * 140, 3 * 140], 8505),
            ('(C2a): 3 * (T14\'s multiset), Y of 3-split (3,3) at level 1, classes of three split at level 2', X3, [0, 945, 1890, 1 + 314 * 3, 1 + 314 * 3 + 945, 1 + 314 * 3 + 1890], 2835),
            ('(C1): 3 * (T14\'s multiset), Y six equal elements', X3, [0] * 6, 2835),
            ('(C1): T14\'s multiset, Y of 3-split (5,1)', T, [0, 0, 0, 0, 0, 1], 945),
            ('(8,4,2) tree, levels of O(X_8) below j_Y: Z_243', [0, 0, 9, 9, 18, 18, 18, 18, 1, 1, 1, 1, 2, 2], [0, 0, 81, 81, 162, 162], 243),
            ('(8,4,2) tree, X_8 = (4,2,2) at level 2, Y at level 3', [0, 0, 0, 0, 3, 3, 6, 6, 1, 1, 1, 1, 2, 2], [0, 0, 9, 9, 18, 18], 243),
            ('(8,4,2) tree, X_8 = (4,2,2) at level 3, Y at level 2', [0, 0, 0, 0, 9, 9, 18, 18, 1, 1, 1, 1, 2, 2], [0, 0, 3, 3, 6, 6], 243),
            ('(8,4,2) tree, X_8 = (4,2,2) with its four split again', [0, 0, 27, 27, 3, 3, 6, 6, 1, 1, 1, 1, 2, 2], [0, 0, 9, 9, 18, 18], 243),
            ('(9,5) tree: X_9 = (3,3,3), X_5 = (3,2)', [0, 9, 18, 3, 12, 21, 6, 15, 24, 1, 10, 19, 4, 4], [0, 0, 27, 27, 54, 54], 243),
        ]
        t0 = time.time()
        for name, X, Y, n in named:
            res = look(X, Y, n)
            print('%s: |PP| = %d, case %s, number of the case %d, frame %d, %s' % (name, res[0], res[1], res[2], res[3], res[4]))
        R.report()
        print('%.0f s' % (time.time() - t0))
    else:
        run(sys.argv[1], int(sys.argv[2]), float(sys.argv[3]))
