"""R1084, after the reports: test of Statement R (the first referee's) by exact counts with programs of mine.
Pi^-(X, Y) = the pairs of Pi(X, Y) with a common d = 3^v e such that eta, kappa are not both bad at any divisor of e.
Families: 'b1' (X five pairs with 3-split (6,2,2) at level 3, its six (2,2,2) at level 4, each pair in its own class
modulo 5, so N'(X) is not empty; Y of 3-split (4,2,2) at level 2 or 3, residues modulo q from a small pool, sometimes
three elements of the four equal: q among 5, 25, 35, 55, 385, 5005); 'gen' (the random families tree5 and forced5 of
t_pairs.py).  ASSERTED for every pair: |Pi^-| <= |Pi|; |Pi^-| <= 2952; |Pi^-| <= 2932 unless N'(X) is not empty, Y has
3-split (4,2,2) and j_Y <= j_X; |Pi^-| <= 2944 if moreover j_Y = j_X; and in the case j_Y < j_X, for every eta of N'(X)
outside O*(X): B(eta) <= 6 (its partners of sum 0 in Pi^-), and A(eta) <= 6 if B(eta) > 0 (its partners outside sum 0).
usage: t_minus.py family seed seconds"""
import sys, random, time
import numpy as np
import r1084lib as L, r1084s as S, t_pairs as T

family, seed, secs = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
rng = random.Random(seed); t0 = time.time(); cnt = 0; hist = {}; best = (0, None); mB = 0; mAB = 0; special = 0; withN = 0; mP = 0
sy = L.sums(8)
while time.time() - t0 < secs:
    if family == 'b1':
        q = rng.choice([5, 5, 25, 35, 35, 55, 385, 5005])
        jY = rng.choice([2, 2, 2, 3]); c = 3 ** (jY - 1)
        X3 = [0, 0, 27, 27, 54, 54, 9, 9, 18, 18]; Y3 = [1, 1, 1, 1, 1 + c, 1 + c, 1 + 2 * c, 1 + 2 * c]
        rx = [T.crt(i // 2, 5, rng.choice([0, 0, i // 2]) % (q // 5), q // 5) if q > 5 and q != 25 else (i // 2 + (5 * rng.choice([0, 0, 1]) if q == 25 else 0)) for i in range(10)]
        pool = [rng.randrange(q) for _ in range(rng.choice([1, 2, 2, 3, 3, 4]))]
        ry = [rng.choice(pool) for _ in range(8)]
        if rng.random() < 0.5:
            a, b = rng.randrange(q), rng.randrange(q); f = rng.choice([a, b, rng.randrange(q)])
            ry = [a, b, f, f] + [a, b] + ([a, b] if rng.random() < 0.7 else [b, a])
            if rng.random() < 0.3: ry[rng.randrange(8)] = rng.randrange(q)
        n = 81 * q
        X = sorted(T.crt(t, 81, r, q) for t, r in zip(X3, rx)); Y = sorted(T.crt(u, 81, r, q) for u, r in zip(Y3, ry))
    else:
        n, X, Y = T.gen(rng.choice(['tree5', 'forced5']), rng)
    tx = S.table(X, n); ty = S.table(Y, n); P, Pm = S.both(X, Y, n, tx, ty)
    npr, ost, jX, spX = S.sets_of(X, n, tx); jY2, clY = L.split(Y, n); spY = tuple(len(c) for c in clY)
    p, pm = int(P.sum()), int(Pm.sum()); cnt += 1; nN = int(npr.sum()); withN += nN > 0; mP = max(mP, p)
    assert not (Pm & ~P).any() and pm <= 2952, ('R', n, X, Y, p, pm)
    sp = nN > 0 and spY == (4, 2, 2) and jY2 is not None and (jX is None or jY2 <= jX)
    assert sp or pm <= 2932, ('R outside the special case', n, X, Y, pm)
    if sp:
        special += 1
        if jX is not None and jY2 == jX: assert pm <= 2944, ('R (2)', n, X, Y, pm)
        else:
            for i in np.flatnonzero(npr & ~ost):
                Bn = int(Pm[i][sy == 0].sum()); An = int(Pm[i][sy != 0].sum())
                assert Bn <= 6 and (Bn == 0 or An <= 6), ('R (4), (5)', n, X, Y, int(i), An, Bn)
                mB = max(mB, Bn); mAB = max(mAB, An + Bn)
    hist[pm] = hist.get(pm, 0) + 1
    if pm > best[0]: best = (pm, (n, X, Y))
print('family %s, seed %d: %d pairs (X, Y) counted exactly, no assertion failed; %d with N\'(X) not empty; %d in the special case (N\'(X) not empty, Y of 3-split (4,2,2), j_Y <= j_X); largest |Pi| met %d; largest |Pi^-| met %d at %s; largest B(eta) met %d; largest A(eta) + B(eta) met %d' % (family, seed, cnt, withN, special, mP, best[0], best[1], mB, mAB))
print('the values of |Pi^-| above 2932 that were met: ' + ', '.join('%d (%d times)' % kv for kv in sorted(hist.items()) if kv[0] > 2932))
print('%d s' % (time.time() - t0))
