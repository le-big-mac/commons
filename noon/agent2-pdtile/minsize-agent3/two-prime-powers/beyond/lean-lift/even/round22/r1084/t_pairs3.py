"""R1084: the test t_pairs.analyse (unchanged; all its assertions) on a family made for the largest |Pi| with N'(X) not
empty, case (C2): X = five pairs, 3-split (6,2,2) at level 3 with its six (2,2,2) at level 4, each pair in its own class
modulo 5 (so the two signings with ten equal signs are bad at 5); Y of 3-split (4,2,2) at level 2, its four and its pairs
each constant modulo 81; the residues of the eight elements of Y modulo q (q = 5, 25 or 35) at random from a small pool.
On Z_(81 q).  usage: t_pairs3.py seed seconds"""
import sys, random, time
import t_pairs as T

seed, secs = int(sys.argv[1]), float(sys.argv[2])
rng = random.Random(seed); t0 = time.time(); cnt = 0; hist = {}; best = (0, None); maxW = 0; withN = 0
X3 = [0, 0, 27, 27, 54, 54, 9, 9, 18, 18]
Y3 = [1, 1, 1, 1, 4, 4, 7, 7]
while time.time() - t0 < secs:
    q = rng.choice([5, 5, 5, 25, 35])
    n = 81 * q
    if q == 35:
        rx = [T.crt(i // 2, 5, rng.choice([0, 0, i // 2]), 7) for i in range(10)]
    elif q == 25:
        rx = [i // 2 + 5 * rng.choice([0, 0, 1]) for i in range(10)]
    else:
        rx = [i // 2 for i in range(10)]
    pool = [rng.randrange(q) for _ in range(rng.choice([1, 2, 2, 3, 3, 4]))]
    ry = [rng.choice(pool) for _ in range(8)]
    X = sorted(T.crt(t, 81, a, q) for t, a in zip(X3, rx)); Y = sorted(T.crt(u, 81, a, q) for u, a in zip(Y3, ry))
    case, P, bound, nN, oS, oY, nW = T.analyse(n, X, Y)
    cnt += 1; maxW = max(maxW, nW); withN += nN > 0
    hist[P] = hist.get(P, 0) + 1
    if P > best[0]: best = (P, (n, X, Y), case, nN, nW)
print('family b1, seed %d: %d pairs (X, Y) counted exactly, no assertion failed; %d of them with N\'(X) not empty; largest |W(Y)| met: %d; largest |Pi| met: %d at %s, case %s, |N\'(X)| = %d, |W(Y)| = %d' % (seed, cnt, withN, maxW, best[0], best[1], best[2], best[3], best[4]))
print('the values of |Pi| above 2928 that were met: ' + ', '.join('%d (%d times)' % kv for kv in sorted(hist.items()) if kv[0] > 2928))
print('%d s' % (time.time() - t0))
