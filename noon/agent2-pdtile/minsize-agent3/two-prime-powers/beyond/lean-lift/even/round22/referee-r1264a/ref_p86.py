"""Referee: the two earlier statements that give the special cases of Lemma A22 in three lines, held against counts:
T16's Remark P86' (a class of eight and a class of six: at most 208 pairs of bad signings, bad at one common divisor,
not both of sum 0) and T14's Remark 66 (b') (two classes of six: at most 56; at most 40 if one has no bad signing outside F_0)."""
import sys, time, random
from collections import Counter
import ref_lib as L
import ref_pairs as RP


def pairs_common(A, Bm, M):
    ma, mb = L.masks(A, M), L.masks(Bm, M)
    sa, sb = L.sums(len(A)), L.sums(len(Bm))
    ha = Counter(zip(ma.tolist(), sa.tolist()))
    hb = Counter(zip(mb.tolist(), sb.tolist()))
    tot = 0
    for (a, s), c in ha.items():
        for (b, t), c2 in hb.items():
            if (a & b) and not (s == 0 and t == 0):
                tot += c * c2
    oa = sum(c for (a, s), c in ha.items() if a and s != 0)
    ob = sum(c for (b, t), c in hb.items() if b and t != 0)
    return tot, oa, ob


def main():
    secs = float(sys.argv[1])
    rng = random.Random(86)
    M9 = L.Mod(9)
    print('T16\'s pair on Z_9:', pairs_common([0, 0, 0, 0, 1, 1, 2, 2], [0, 0, 3, 3, 6, 6], M9)[0])
    t0 = time.time()
    best86 = best66 = best66e = 0
    n86 = n66 = 0
    bad = 0
    mods = {}
    while time.time() - t0 < secs:
        K, m = rng.choice([(2, 1), (3, 1), (4, 1), (2, 5), (3, 5), (4, 5), (3, 7), (2, 35), (3, 35)])
        n = 3 ** K * m
        M = mods.get(n) or mods.setdefault(n, L.Mod(n))
        q = 3 ** K
        def cls(size):
            offs = RP.tree(size, 0, K, rng, rng.choice([0.05, 0.2, 0.4]), rng.choice([0.0, 0.2, 0.5]), rng.random() < 0.7)
            res = RP.residues(offs, m, rng)
            return [RP.crt(o, q, a, m) for o, a in zip(offs, res)]
        C8, K6, K6b = cls(8), cls(6), cls(6)
        c, o8, o6 = pairs_common(C8, K6, M)
        n86 += 1
        best86 = max(best86, c)
        if c > 208 or (c > 160 and (o8 == 0 or o6 == 0)):
            bad += 1
            print('FAILURE P86\':', n, C8, K6, c)
        c, oa, ob = pairs_common(K6, K6b, M)
        n66 += 1
        best66 = max(best66, c)
        if oa == 0 or ob == 0:
            best66e = max(best66e, c)
        if c > 56 or (c > 40 and (oa == 0 or ob == 0)):
            bad += 1
            print('FAILURE Remark 66:', n, K6, K6b, c)
    print('pairs (eight, six): %d, largest %d (208); pairs (six, six): %d, largest %d (56), with one O empty %d (40); failures %d; %.0f s'
          % (n86, best86, n66, best66, best66e, bad, time.time() - t0))


if __name__ == '__main__':
    main()
