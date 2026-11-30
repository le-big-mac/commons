"""T18: a family with the first split (14,2,2): nine pairs on Z_2835 = 81*5*7 with the 3-tree
(14,2,2) -> (10,2,2) -> (6,2,2) -> (2,2,2) (residues of the nine pairs modulo 81: 1, 2 for the two pairs P, P';
3, 6, 9, 18, 0, 27, 54 for the seven pairs of the class of fourteen), and the residues modulo 5 and 7 drawn at
random: in MODE 'target' the seven pairs of the class of fourteen lie two, two, two, one in four classes modulo 5
and two, one, one, one, one, one in six classes modulo 7, and P, P' both in the remaining class (modulo 5 and
modulo 7); in MODE 'free' the residues of the nine pairs modulo 5 and 7 are random.  Exact counts (lib18.count).
usage: fam1422.py SEED SECONDS MODE"""
import sys, time, random
import lib18
seed, secs, mode = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3]; rng = random.Random(seed); n = 2835
R81 = [1, 2, 3, 6, 9, 18, 0, 27, 54]
def crt(r81, r5, r7):
    u81 = 35 * pow(35, -1, 81); u5 = 567 * pow(567, -1, 5); u7 = 405 * pow(405, -1, 7)
    return (u81 * r81 + u5 * r5 + u7 * r7) % n
t0 = time.time(); best = (0, None); hist = {}; k = 0
while time.time() - t0 < secs:
    if mode == 'target':
        c5 = [0, 0, 1, 1, 2, 2, 3]; rng.shuffle(c5); r5 = [4, 4] + c5
        c7 = [0, 0, 1, 2, 3, 4, 5]; rng.shuffle(c7); r7 = [6, 6] + c7
    else:
        r5 = [rng.randrange(5) for _ in range(9)]; r7 = [rng.randrange(7) for _ in range(9)]
    B = [x for i in range(9) for x in [crt(R81[i], r5[i], r7[i])] * 2]
    c = lib18.count(B, n); k += 1; hist[c] = hist.get(c, 0) + 1
    if c > best[0]: best = (c, sorted(B)); print('%.0f s: new best %d: %s' % (time.time() - t0, c, sorted(B)), flush=True)
tot, det = lib18.count(best[1], n, detail=True)
print('seed %d mode %s: %d multisets counted; counts met (largest first): %s' % (seed, mode, k, sorted(hist.items(), reverse=True)[:10]))
print('BEST: %d bad signings on Z_%d: %s  by the least divisor: %s  classes modulo 3, 9, 27, 81, 5, 7: %s' % (tot, n, best[1], det, [lib18.classes(best[1], q) for q in (3, 9, 27, 81, 5, 7)]))
