r"""R1064, after the reports: tests of what the first referee drew.
kind e1 : (E1 (1)) pairs of classes (ten, six) on moduli 9*m (two levels of 3; the classes are taken with j_0 = 0 as in
          t_pairs.py): ASSERTED: the set that Lemma A's proof counts has at most 784 pairs, and the bounds of t_pairs.py.
kind e824: (E1 (2)) pairs on moduli 81*m and 243*m near the trees with 824: ASSERTED for every pair whose set P+ has 824
          pairs: X has 3-split (6,2,2) and (a) Y is (2,2,2), O(X_6) not empty, j_X < j_Y < j_6, or (b) X_6 is (2,2,2),
          O(Y) not empty, j_X < j_6 < j_Y; and no pair has more than 824 in P+.
kind e4 : (E4) EIGHTEEN elements with 3-split (10,6,2): the 3-trees of t_iii.py with two elements of the class of four
          taken away: ASSERTED: |E| = 6300, the cover, |III \ (F_0 u N')| <= 2*(the number of the case of Lemma A)
          <= 1656, and <= 2*(the number of Lemma A+) <= 1648.
usage: t_e.py SEED SECONDS KIND"""
import sys, time, random
import numpy as np
import lib20, an, t_iii, t_pairs
def x6_facts(X, n, fx):
    q = 3 ** fx['j']; cl = {}
    for b in X: cl.setdefault(b % q, []).append(b)
    six = [c for c in cl.values() if len(c) == 6][0]
    return t_iii.class_facts(six, n)
def mutate(rng, X, Y, n, K, m):
    X2, Y2 = X[:], Y[:]; T = X2 if rng.random() < 0.65 else Y2; i = rng.randrange(len(T)); r = rng.random()
    if r < 0.45: T[i] = (T[i] + (n // 3 ** rng.randint(1, K)) * rng.choice([1, 2])) % n
    elif r < 0.7: T[i] = T[rng.randrange(len(T))]
    elif r < 0.85 and m > 1: T[i] = (T[i] + 3 ** K * rng.randrange(1, m)) % n
    else:
        j = rng.randrange(len(T)); T[i] = (T[j] + (n // 3 ** rng.randint(1, K)) * rng.choice([1, 2])) % n
    return X2, Y2
seed, secs, kind = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3]; rng = random.Random(seed); t0 = time.time(); stats = {}
if kind == 'e1':
    best = 0; cnt = 0; bycase = {}
    while time.time() - t0 < secs:
        K = 2; m = rng.choice([1, 1, 5, 7, 35, 5]); n = 9 * m
        if rng.random() < 0.3:      # the tree with 784: X = (4,4,2) at level 1 with its classes of four (2,2) at level 2, Y three pairs at level 2
            X = t_pairs.lift(rng, [0, 0, 3, 3, 1, 1, 4, 4, 2, 2], K, m); Y = t_pairs.lift(rng, [0, 0, 3, 3, 6, 6], K, m)
        else:
            X = t_pairs.lift(rng, t_pairs.digits(rng, 10, K, rng.random() < 0.7), K, m); Y = t_pairs.lift(rng, t_pairs.digits(rng, 6, K, rng.random() < 0.7), K, m)
        c, case = t_pairs.check(X, Y, n, stats); cnt += 1
        assert c <= 784, (X, Y, n, c, case)
        if c > bycase.get(case, -1): bycase[case] = c
        for step in range(25):
            if time.time() - t0 > secs: break
            X2, Y2 = mutate(rng, X, Y, n, K, m); c2, case2 = t_pairs.check(X2, Y2, n, stats); cnt += 1
            assert c2 <= 784, (X2, Y2, n, c2, case2)
            if c2 > bycase.get(case2, -1): bycase[case2] = c2
            if c2 >= c: X, Y, c = X2, Y2, c2
    print('E1 (1): pairs of classes on moduli 9*m checked (all assertions held): %d in %.0f s; the largest number of pairs met: %d (asserted: at most 784)' % (cnt, time.time() - t0, max(bycase.values())))
    print('  by case: ' + '; '.join('%s: %d' % kv for kv in sorted(bycase.items())))
elif kind == 'e824':
    seeds = [([0, 0, 9, 9, 18, 18, 3, 3, 6, 6], [1, 1, 28, 28, 55, 55]), ([0, 0, 27, 27, 54, 54, 3, 3, 6, 6], [1, 1, 10, 10, 19, 19]),
             ([0, 0, 27, 27, 54, 54, 9, 9, 18, 18], [1, 1, 82, 82, 163, 163])]
    cnt = 0; n824 = 0; na = 0; nb = 0; top = 0
    def look(X, Y, n):
        global cnt, n824, na, nb, top
        fx = t_iii.class_facts(X, n); fy = t_iii.class_facts(Y, n); c, cp = t_pairs.pairs(X, Y, n); cnt += 1
        assert cp <= 824, (X, Y, n, cp); top = max(top, cp)
        if cp == 824:
            n824 += 1
            assert fx['sp'] == (6, 2, 2), (X, Y, n)
            f6 = x6_facts(X, n, fx)
            a = fy['sp'] == (2, 2, 2) and f6['O'] > 0 and fx['j'] < fy['j'] < f6['j']
            b = f6['sp'] == (2, 2, 2) and fy['O'] > 0 and fx['j'] < f6['j'] < fy['j']
            assert a or b, (X, Y, n, fx, fy, f6)
            na += a; nb += b
        return cp
    while time.time() - t0 < secs:
        K, m = rng.choice([(4, 1), (5, 1), (4, 5), (4, 7), (5, 5)]); n = 3 ** K * m
        X0, Y0 = rng.choice(seeds)
        if K == 4 and max(X0 + Y0) >= 81: X0, Y0 = seeds[rng.randrange(2)]
        X = t_pairs.lift(rng, X0, K, m); Y = t_pairs.lift(rng, Y0, K, m); c = look(X, Y, n)
        for step in range(20):
            if time.time() - t0 > secs: break
            X2, Y2 = mutate(rng, X, Y, n, K, m); c2 = look(X2, Y2, n)
            if c2 >= c: X, Y, c = X2, Y2, c2
    print('E1 (2): pairs checked: %d in %.0f s; with 824 pairs in the set P+: %d, of them (a): %d, (b): %d (asserted: one of the two for each); the largest P+ met: %d (asserted: at most 824)' % (cnt, time.time() - t0, n824, na, nb, top))
else:
    named = [([571, 571, 656, 656, 777, 777, 822, 822, 1061, 1061, 1111, 1111, 1651, 1651, 1833, 1833, 2109, 2109, 2430, 2430], 2835),
             ([0, 0, 81, 81, 162, 162, 27, 27, 54, 54, 1, 1, 4, 4, 7, 7, 2, 2, 2, 2], 243), ([0, 0, 9, 9, 18, 18, 3, 3, 6, 6, 1, 1, 28, 28, 55, 55, 2, 2, 2, 2], 243),
             ([0, 0, 27, 27, 54, 54, 3, 3, 6, 6, 1, 1, 10, 10, 19, 19, 2, 2, 2, 2], 243), ([0, 0, 1, 54, 54, 81, 81, 162, 162, 245, 245, 245, 245, 250, 490, 513, 513, 730, 736, 976], 1215)]
    cnt = 0; top = (0,); bycase = {}
    def look18(B, n):
        global cnt, top
        j0, cls = an.split(B, n)
        if tuple(len(c) for c in cls) != (10, 6, 4): return
        drop = set(cls[2][:2]); B18 = [b for i, b in enumerate(B) if i not in drop]
        p = an.pieces(B18, n, want_sets=True); s = p['sets']
        assert p['sizes'] == (10, 6, 2) and p['E'] == 6300 and p['EinII'] and p['out'] == 2 * int((s['E'] | s['Sp'] | s['III0'] | s['Np']).sum())
        X = [B18[i] for i in s['cls'][0]]; Y = [B18[i] for i in s['cls'][1]]
        fx = t_iii.class_facts(X, n); fy = t_iii.class_facts(Y, n); case, num = t_iii.case_bound(fx, fy)
        numplus = num if not case.startswith('C2a') else 2 * (252 + fx['Np']) + fy['Zge'] * fx['Ostar'] + min(2, fy['Zge']) * fx['Np']
        assert p['III0'] <= 2 * num <= 1656 and p['III0'] <= 2 * numplus <= 1648, (B18, n, p['III0'], case)
        cnt += 1; top = max(top, (p['III0'], n, tuple(sorted(B18))))
        if p['III0'] > bycase.get(case, (-1,))[0]: bycase[case] = (p['III0'], 2 * num)
    for B, n in named: look18(B, n)
    nn = cnt
    while time.time() - t0 < secs:
        K, m = rng.choice([(5, 1), (5, 1), (6, 1), (4, 5), (5, 5), (4, 7), (4, 35), (4, 1)]); B = t_iii.build(rng, K, m); n = 3 ** K * m
        if lib20.classes(B, 3) != (10, 6, 4): continue
        look18(B, n)
    print('E4: multisets of EIGHTEEN elements with 3-split (10,6,2) checked (all assertions held): %d (%d named, the rest random 3-trees) in %.0f s' % (cnt, nn, time.time() - t0))
    print('  the largest |III \\ (F_0 u N\')| met: %d on Z_%d %s (asserted: at most 1656, and at most 1648 by Lemma A+)' % (top[0], top[1], list(top[2])))
    print('  by case (largest met, 2 * the number of Lemma A): ' + '; '.join('%s: %d of %d' % (k, v[0], v[1]) for k, v in sorted(bycase.items())))
