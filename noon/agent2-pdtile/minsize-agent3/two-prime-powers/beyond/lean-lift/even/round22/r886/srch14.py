"""R886: a small search inside one family: (14,2,2,2,2) at 5 with X the four classes of two and X' u Y the class of fourteen; the class of
fourteen is (4,4,2,2,2) or (6,2,2,2,2) modulo 25; modulo 7 the seven pairs of X' u Y lie in seven classes or not; the 3-tree of build886.
Every multiset is counted exactly with all clauses asserted (lib886.analyse).  usage: srch14.py SEED SECONDS"""
import sys, time, random
import lib886, build886
seed, secs = int(sys.argv[1]), float(sys.argv[2]); rng = random.Random(seed); t0 = time.time()
best = (0, None); seen = {}; k = 0
while time.time() - t0 < secs:
    pat = rng.choice([[0, 0, 5, 5, 10, 15, 20], [0, 0, 0, 5, 10, 15, 20]]); rng.shuffle(pat)
    r25 = [1, 2, 3, 4] + pat
    if rng.random() < 0.7:
        r7b = list(range(7)); rng.shuffle(r7b); r7a = rng.sample(range(7), 4)
    else:
        r7 = [0, 0, 1, 1, 2, 2, 3, 3, 4, 5, 6]; rng.shuffle(r7); r7a, r7b = r7[:4], r7[4:]
    P = []
    for i in range(11):
        b, n = build886.crt([(build886.R81[i], 81), (r25[i], 25), ((r7a + r7b)[i], 7)]); P.append(b)
    B = sorted(P + P); r = lib886.analyse(B, n); k += 1
    key = (r['out'], r['Sp'], r['Np'], r['III']); seen[key] = seen.get(key, 0) + 1
    if r['out'] > best[0]:
        best = (r['out'], B); print('%.0f s: %d bad (%d outside F_0) on Z_%d: %s' % (time.time() - t0, r['bad'], r['out'], n, B)); print('   ' + lib886.line(r), flush=True)
print('seed %d, %.0f s: %d multisets counted exactly, every clause asserted; (outside F_0, S\', N\', III): number of multisets:' % (seed, time.time() - t0, k))
for key in sorted(seen, reverse=True): print('   %s: %d' % (key, seen[key]))
