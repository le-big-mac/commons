"""R10104: the random pairs of t_pairs10.py (its generator, its families), analysed by a1010p.analyse_plus: every
assertion of a1010.analyse and those of Lemma A1010+.
usage: t_plus10.py family seed seconds"""
import sys, random, time
import t_pairs10 as T
import a1010p as AP

if __name__ == '__main__':
    family, seed, secs = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
    rng = random.Random(seed); t0 = time.time()
    stat = {}; cnt = 0; withN = 0; best = (0, None)
    while time.time() - t0 < secs:
        n, X, Y = T.gen(family, rng)
        case, P, bound, info = AP.analyse_plus(n, X, Y)
        cnt += 1; withN += (info['nU'] > 0 or info['nV'] > 0)
        key = (case, "N' of the later class not empty" if info['nV'] else "N' of the later class empty")
        s = stat.setdefault(key, [0, -1, 0, None])
        s[0] += 1
        if P > s[1]: s[1], s[2], s[3] = P, bound, (n, X, Y)
        if P > best[0]: best = (P, (n, X, Y))
    print("family %s+, seed %d: %d pairs (X, Y) counted exactly, no assertion failed; %d of them with N' of a class not empty; largest |Pi| met: %d at %s" % (family, seed, cnt, withN, best[0], best[1]))
    print("case | N' | pairs of multisets | largest |Pi| met | the number of its case | where")
    for key in sorted(stat):
        s = stat[key]
        print('%s | %s | %d | %d | %d | %s' % (key[0], key[1], s[0], s[1], s[2], s[3]))
    print('%d s' % (time.time() - t0))
