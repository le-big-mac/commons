"""Referee: a climb on the number of pairs of the proof's set in case (C2b), X of a chosen 3-split at level 1 (classes of
odd size above all), Y three pairs (or two classes of three) with v_Y > 1; every assertion of ref_pairs.check on each pair."""
import sys, time, random
import ref_lib as L
import ref_pairs as RP
import ref_x12 as RX

SPLITS = [(7, 5), (7, 5), (7, 5), (5, 4, 3), (5, 4, 3), (9, 3), (9, 3), (7, 3, 2), (5, 5, 2), (6, 3, 3), (10, 2), (6, 6), (8, 4), (4, 4, 4),
          (10, 1, 1), (6, 5, 1), (8, 3, 1), (7, 4, 1)]


def make_y(rng, K, m, q):
    lv = rng.randrange(1, K)                 # split at level lv + 1 >= 2
    base = sum(rng.randrange(3) * 3 ** i for i in range(lv))
    if rng.random() < 0.8 or lv + 1 >= K:
        oy = []
        for t in range(3):
            oy += [base + t * 3 ** lv] * 2
    else:
        l2 = rng.randrange(lv + 1, K)
        oy = []
        for t in rng.sample(range(3), 2):
            oy += [base + t * 3 ** lv + u * 3 ** l2 for u in range(3)]
    ry = RP.residues(oy, m, rng) if rng.random() < 0.5 else [rng.randrange(m)] * 6
    return [RP.crt(o, q, a, m) for o, a in zip(oy, ry)]


def main():
    seed, secs = int(sys.argv[1]), float(sys.argv[2])
    rng = random.Random(seed)
    t0 = time.time()
    mods = {}
    choices = [(3, 5), (4, 5), (3, 1), (4, 1), (3, 7), (3, 35), (5, 1), (5, 5)]
    while time.time() - t0 < secs:
        sp = rng.choice(SPLITS)
        K, m = rng.choice(choices)
        n = 3 ** K * m
        q = 3 ** K
        M = mods.get(n) or mods.setdefault(n, L.Mod(n))
        offs, res = RX.build(rng, sp, K, m)
        Y = make_y(rng, K, m, q)
        cur, case, _ = RP.check([RP.crt(o, q, a, m) for o, a in zip(offs, res)], Y, n, M)
        for _ in range(50):
            if rng.random() < 0.2:
                Y2 = make_y(rng, K, m, q)
                o2, r2 = offs, res
            else:
                Y2 = Y
                o2, r2 = RX.mutate(rng, sp, K, m, offs, res)
            new, case2, _ = RP.check([RP.crt(o, q, a, m) for o, a in zip(o2, r2)], Y2, n, M)
            if new >= cur:
                offs, res, Y, cur = o2, r2, Y2, new
            if time.time() - t0 > secs:
                break
    print('climb seed %d: %.0f seconds' % (seed, time.time() - t0))
    RP.report()


if __name__ == '__main__':
    main()
