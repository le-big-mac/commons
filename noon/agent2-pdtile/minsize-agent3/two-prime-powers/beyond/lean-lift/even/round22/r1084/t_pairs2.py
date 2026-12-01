"""R1084: the test t_pairs.analyse (unchanged; all its assertions) on a further family, made to meet the 3-splits of Y with
classes of odd size, which need a structure of 5 at their level: Y has a forced 3-split from (3,3,2), (4,3,1), (6,1,1),
(5,3), (6,2), (4,2,2) with residues modulo 5 chosen element by element; X is a random 3-tree (half of the time with the
3-split (6,2,2)), all in one class modulo 5 or five pairs in the five classes.
usage: t_pairs2.py seed seconds"""
import sys, random, time
import t_pairs as T

seed, secs = int(sys.argv[1]), float(sys.argv[2])
rng = random.Random(seed); t0 = time.time()
stat = {}; cnt = 0; withN = 0; maxW = 0; best = (0, None); ysplit = {}
while time.time() - t0 < secs:
    K = rng.choice([3, 4, 5]); n = 3 ** K * 5
    ty = rng.choice([(3, 3, 2)] * 4 + [(4, 3, 1)] * 2 + [(6, 1, 1)] * 2 + [(5, 3)] * 2 + [(6, 2), (4, 2, 2)])
    tx = (6, 2, 2) if rng.random() < 0.5 else rng.choice(list(T.O10))
    X3 = sorted(T.gen_tree(10, 1, K, rng, top=tx, toplev=rng.randint(1, K - 1)))
    Y3 = sorted(T.gen_tree(8, 1, K, rng, pstop=0.2, top=ty, toplev=rng.randint(1, K - 1)))
    if rng.random() < 0.5:
        rx = [i // 2 for i in range(10)]
    else:
        rx = [0] * 10
    r = rng.random()
    if r < 0.5:
        ry = [rng.randrange(5) for _ in range(8)]
    elif r < 0.8:
        perm = list(range(5)); rng.shuffle(perm); ry = [perm[i % 5] for i in range(8)]; rng.shuffle(ry)
    else:
        pool = [rng.randrange(5) for _ in range(3)]; ry = [rng.choice(pool) for _ in range(8)]
    X = sorted(T.crt(t, 3 ** K, a, 5) for t, a in zip(X3, rx)); Y = sorted(T.crt(u, 3 ** K, a, 5) for u, a in zip(Y3, ry))
    case, P, bound, nN, oS, oY, nW = T.analyse(n, X, Y)
    cnt += 1; withN += nN > 0; maxW = max(maxW, nW)
    key = (case, 'N\'(X) not empty' if nN else 'N\'(X) empty')
    s = stat.setdefault(key, [0, -1, 0, None]); s[0] += 1
    if P > s[1]: s[1], s[2], s[3] = P, bound, (n, X, Y)
    if P > best[0]: best = (P, (n, X, Y))
print('family oddy5, seed %d: %d pairs (X, Y) counted exactly, no assertion failed; %d of them with N\'(X) not empty; largest |W(Y)| met: %d; largest |Pi| met: %d at %s' % (seed, cnt, withN, maxW, best[0], best[1]))
print('case | N\'(X) | multisets | largest |Pi| met | its bound | met exactly?')
for key in sorted(stat):
    s = stat[key]
    print('%s | %s | %d | %d | %d | %s | %s' % (key[0], key[1], s[0], s[1], s[2], 'MET' if s[1] == s[2] else 'below', s[3]))
print('%d s' % (time.time() - t0))
