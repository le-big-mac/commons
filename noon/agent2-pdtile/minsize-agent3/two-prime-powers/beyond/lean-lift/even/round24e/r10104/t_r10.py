"""R10104, after the referees' reports: random pairs of classes of ten analysed by a1010r.analyse_r (all assertions
of Lemma A1010, of Lemma A1010+ and of referee r10104a's Argument R, step by step).
families: forced5, tree5, forced7, tree35, forced, tree, small: those of t_pairs10.py;
          top: that of t_top10.py (both classes (6,2,2), Z_1215);
          topp: both classes (6,2,2) at random levels on Z_(243*5*7*11), the residues modulo 5 as in t_top10.py, and
                modulo 7 and modulo 11 either all equal or the pattern (0,0,0,0,0,1), (0,1), (0,1) of the referee's
                pairs with the 1 at a random element (so that a signing of N'(Y) has partners at several divisors).
usage: t_r10.py family seed seconds"""
import sys, random, time
import r10lib as L
import fast10
import a1010r as AR
import t_pairs10 as T
import t_top10 as TT


def resp(rng, q):
    if rng.random() < 0.35: return [0] * 10
    six = [0, 0, 0, 0, 0, 1]; rng.shuffle(six)
    r = six + (rng.choice([[0, 1], [1, 0]])) + (rng.choice([[0, 1], [1, 0]]))
    c = rng.randrange(q)
    return [(x + c) % q for x in r]


def gen(family, rng):
    if family == 'top':
        mods = [243, 5]
        return 1215, [L.crt([a, b], mods) for a, b in zip(TT.tree622(rng), TT.res5(rng))], [L.crt([a, b], mods) for a, b in zip(TT.tree622(rng), TT.res5(rng))]
    if family == 'topp':
        mods = [243, 5, 7, 11]; out = []
        for _ in (0, 1):
            t = TT.tree622(rng); r5 = TT.res5(rng); r7 = resp(rng, 7); r11 = resp(rng, 11)
            out.append([L.crt([t[i], r5[i], r7[i], r11[i]], mods) for i in range(10)])
        return 93555, out[0], out[1]
    return T.gen(family, rng)


if __name__ == '__main__':
    family, seed, secs = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
    fast10.use()
    rng = random.Random(seed); t0 = time.time()
    stat = {}; cnt = 0; withN = 0; best = (0, None); mostp = 0
    while time.time() - t0 < secs:
        n, X, Y = gen(family, rng)
        case, P, bound, info = AR.analyse_r(n, X, Y)
        cnt += 1; withN += (info['nU'] > 0 or info['nV'] > 0); mostp = max([mostp] + info['partners'])
        key = (case, "N' of the later class not empty" if info['nV'] else "N' of the later class empty")
        s = stat.setdefault(key, [0, -1, 0, None])
        s[0] += 1
        if P > s[1]: s[1], s[2], s[3] = P, bound, (n, X, Y)
        if P > best[0]: best = (P, (n, X, Y))
    print("family %sR, seed %d: %d pairs (X, Y) counted exactly, no assertion failed; %d of them with N' of a class not empty; largest |Pi| met: %d at %s" % (family, seed, cnt, withN, best[0], best[1]))
    print("case | N' | pairs of multisets | largest |Pi| met | the number of its case | where")
    for key in sorted(stat):
        s = stat[key]
        print('%s | %s | %d | %d | %d | %s' % (key[0], key[1], s[0], s[1], s[2], s[3]))
    print('most partners of one signing of N\'(Y) in step (b): %d' % mostp)
    print('%d s' % (time.time() - t0))
