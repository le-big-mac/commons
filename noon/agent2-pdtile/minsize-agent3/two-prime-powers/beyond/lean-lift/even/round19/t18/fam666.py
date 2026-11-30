"""T18: a family with the first split (6,6,6): nine pairs on Z_2835 = 81*5*7 with the 3-tree of the brief's
multiset (the three classes of six split (2,2,2) at the levels 2, 3, 4: residues of the nine pairs modulo 81:
0, 3, 6; 1, 10, 19; 2, 29, 56), the residues modulo 5 by a given structure (class sizes, in pairs) and modulo 7
by (4,4,2,2,2,2,2), both assigned to the nine pairs at random.  Exact counts (lib18.count).
usage: fam666.py SEED SECONDS s1,s2,s3,s4,s5      (the class sizes modulo 5, each even, sum 18)"""
import sys, time, random
import lib18
seed, secs = int(sys.argv[1]), float(sys.argv[2]); S5 = [int(x) for x in sys.argv[3].split(',')]; assert sum(S5) == 18 and all(x % 2 == 0 for x in S5)
rng = random.Random(seed); n = 2835
R81 = [0, 3, 6, 1, 10, 19, 2, 29, 56]
def crt(r81, r5, r7):
    u81 = 35 * pow(35, -1, 81); u5 = 567 * pow(567, -1, 5); u7 = 405 * pow(405, -1, 7)
    return (u81 * r81 + u5 * r5 + u7 * r7) % n
t0 = time.time(); best = (0, None); hist = {}; k = 0; seen = set()
while time.time() - t0 < secs:
    r5 = [c for c, s in enumerate(S5) for _ in range(s // 2)]; rng.shuffle(r5)
    r7 = [0, 0, 1, 1, 2, 3, 4, 5, 6]; rng.shuffle(r7)
    key = (tuple(r5), tuple(r7))
    if key in seen: continue
    seen.add(key)
    B = [x for i in range(9) for x in [crt(R81[i], r5[i], r7[i])] * 2]
    c = lib18.count(B, n); k += 1; hist[c] = hist.get(c, 0) + 1
    if c > best[0]: best = (c, sorted(B)); print('%.0f s: new best %d: %s' % (time.time() - t0, c, sorted(B)), flush=True)
tot, det = lib18.count(best[1], n, detail=True)
print('seed %d, classes modulo 5 %s: %d multisets counted; counts met (largest first): %s' % (seed, S5, k, sorted(hist.items(), reverse=True)[:8]))
print('BEST: %d bad signings on Z_%d: %s  by the least divisor: %s' % (tot, n, best[1], det))
