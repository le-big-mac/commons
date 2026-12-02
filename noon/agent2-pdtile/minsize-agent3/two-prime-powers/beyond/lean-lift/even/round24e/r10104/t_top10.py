"""R10104: random pairs of classes of ten NEAR THE TOP of Lemma A1010: both classes have 3-split (6,2,2) (the class of
six parting into three pairs at a later level, or six equal elements), at random levels on Z_(243*5), with residues
modulo 5 by structure: all equal; the five pairs in five classes (N' not empty); the residues (a,a,a,a,a,b), (a,b),
(a,b) of t_np.py in a random order inside the class of six; pairs at random; single elements at random.
Every pair is analysed exactly by a1010p.analyse_plus (all assertions of a1010.analyse: the facts used, every inequality of the proof
with the exact sets, the number of the pair's own case, 11780; and those of Lemma A1010+: 80 partners in (iii) for (6,2,2), 11476).
usage: t_top10.py seed seconds"""
import sys, random, time
import r10lib as L
import a1010p as AP


def tree622(rng, K=5):
    j = rng.randint(1, 3); dg = rng.sample([0, 1, 2], 3)
    j6 = rng.choice([None] + list(range(j + 1, K + 1)) * 2)
    six = [dg[0] * 3 ** (j - 1) + (t * 3 ** (j6 - 1) if j6 else 0) for t in (0, 0, 1, 1, 2, 2)]
    off = rng.randrange(3 ** (j - 1)) if j > 1 else 0
    return [off + x for x in six + [dg[1] * 3 ** (j - 1)] * 2 + [dg[2] * 3 ** (j - 1)] * 2]


def res5(rng):
    kind = rng.choice(['const', 'pairs5', 'pairs5', 'ab', 'ab', 'randpairs', 'random'])
    perm = list(range(5)); rng.shuffle(perm)
    if kind == 'const': r = [0] * 10
    elif kind == 'pairs5': r = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4]
    elif kind == 'ab':
        six = [0, 0, 0, 0, 0, 1]; rng.shuffle(six); r = six + [0, 1, 0, 1]
    elif kind == 'randpairs':
        r = [x for _ in range(5) for x in [rng.randrange(5)] * 2]
    else: r = [rng.randrange(5) for _ in range(10)]
    return [perm[x] for x in r]


if __name__ == '__main__':
    seed, secs = int(sys.argv[1]), float(sys.argv[2]); rng = random.Random(seed); t0 = time.time()
    n = 1215; mods = [243, 5]; stat = {}; cnt = 0; withN = 0; best = (0, None)
    while time.time() - t0 < secs:
        X = [L.crt([a, b], mods) for a, b in zip(tree622(rng), res5(rng))]
        Y = [L.crt([a, b], mods) for a, b in zip(tree622(rng), res5(rng))]
        case, P, bound, info = AP.analyse_plus(n, X, Y); cnt += 1; withN += (info['nU'] > 0 or info['nV'] > 0)
        key =(case, "N' of the later class not empty" if info['nV'] else "N' of the later class empty")
        s = stat.setdefault(key, [0, -1, 0, None]); s[0] += 1
        if P > s[1]: s[1], s[2], s[3] = P, bound, (n, X, Y)
        if P > best[0]: best = (P, (n, X, Y))
    print("family top+, seed %d: %d pairs (X, Y) counted exactly, no assertion failed; %d of them with N' of a class not empty; largest |Pi| met: %d at %s" % (seed, cnt, withN, best[0], best[1]))
    print("case | N' | pairs of multisets | largest |Pi| met | the number of its case | where")
    for key in sorted(stat):
        s = stat[key]
        print('%s | %s | %d | %d | %d | %s' % (key[0], key[1], s[0], s[1], s[2], s[3]))
    print('%d s' % (time.time() - t0))
