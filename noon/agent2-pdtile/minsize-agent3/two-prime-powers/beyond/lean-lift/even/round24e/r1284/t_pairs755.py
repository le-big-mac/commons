"""R1284, after the referees' reports: the finer count of (7,5) on moduli with 5, where a part on X_5 with five equal
signs can be bad (a_N > 0): X of 3-split (7,5) at level 1 on Z_(3^K 5), K = 2, 3, the class of five mostly in five
classes modulo 5, the class of seven by three patterns modulo 5; Y of 3-split (4,2,2) or (6,2), in one class modulo 5
or at random.  Everything is asserted by t_pairs.analyse (with the finer tables of t_pairs75.py) and by
t_pairs75.premise (a_N <= 56, a_N + a_S <= 128, no other part on X_5); t_pairs.py and t_pairs75.py are not changed.
usage: t_pairs755.py seed seconds"""
import sys, random, time
import t_pairs as T
import t_pairs75 as S

seed, secs = int(sys.argv[1]), float(sys.argv[2])
rng = random.Random(seed); t0 = time.time(); cnt = 0; stat = {}; maxN = maxS = maxNS = 0; withN = 0
while time.time() - t0 < secs:
    K = rng.choice([2, 3]); n = 3 ** K * 5
    X3 = T.gen_tree(12, 1, K, rng, top=(7, 5), toplev=1, pstop=0.3)
    Y3 = T.gen_tree(8, 1, K, rng, top=rng.choice([(4, 2, 2)] * 3 + [(6, 2)]), toplev=rng.randint(1, K - 1), pstop=0.1)
    r5 = list(range(5)); rng.shuffle(r5)
    if rng.random() < 0.3: r5 = [rng.randrange(5) for _ in range(5)]
    r7 = rng.choice([[0, 0, 0, 1, 2, 3, 4], [0] * 7, [rng.randrange(5) for _ in range(7)]]); rng.shuffle(r7)
    c = rng.randrange(5)
    ry = [c] * 8 if rng.random() < 0.6 else [rng.randrange(5) for _ in range(8)]
    X = sorted(T.crt(t, 3 ** K, r, 5) for t, r in zip(X3, r7 + r5)); Y = sorted(T.crt(t, 3 ** K, r, 5) for t, r in zip(Y3, ry))
    case, sub, P, bound, nN, oS, oY, nW = T.analyse(n, X, Y)
    pr = S.premise(n, X); assert pr is not None
    cnt += 1; withN += pr[0] > 0; maxN = max(maxN, pr[0]); maxS = max(maxS, pr[1]); maxNS = max(maxNS, sum(pr))
    if case.startswith('C3'):
        s = stat.setdefault(case + sub, [0, -1, 0]); s[0] += 1
        if P > s[1]: s[1], s[2] = P, bound
print('moduli 45 and 135, seed %d: %d pairs (X, Y) with X of 3-split (7,5) counted exactly, no assertion failed; %d of them with a_N > 0; largest a_N met: %d (allowed 56), largest a_S met: %d, largest a_N + a_S met: %d (allowed 128)' % (seed, cnt, withN, maxN, maxS, maxNS))
print('case with the finer numbers | pairs of classes | largest |Pi| met | its number')
for key in sorted(stat): print('%s | %d | %d | %d' % (key, stat[key][0], stat[key][1], stat[key][2]))
print('%d s' % (time.time() - t0))
