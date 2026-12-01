"""Referee: pairs (X, Y) with X of 3-split (8,2,2), the class of eight on a random 3-tree (every 3-split of eight), and,
mostly, the residues modulo 5 that give T12's 114 (X_8 in four classes of two, both pairs in the fifth); Y three pairs
at a random level, or (3,3), (4,1,1), or random.  Every assertion of ref_pairs.check on each pair (the sub-cases (i), (ii),
(iii) of the proof, Lemma L8 and Lemma S8 for X_8, the fine bound 20 |II out| + (80 or 40 for each signing of O(X_8)) + 8 M_0)."""
import sys, time, random
import ref_lib as L
import ref_pairs as RP


def gen822(rng, K, m5, m7):
    q = 3 ** K
    a = rng.randrange(0, K - 1)
    base = sum(rng.randrange(3) * 3 ** i for i in range(a))
    even = rng.random() < 0.6
    sub = RP.tree(8, 0, K - a - 1, rng, rng.choice([0.05, 0.2, 0.4]), rng.choice([0.0, 0.2, 0.5]), even)
    d8, dp, dq = rng.sample(range(3), 3)
    ox = [base + d8 * 3 ** a + 3 ** (a + 1) * x for x in sub]
    for dd in (dp, dq):
        hi = rng.randrange(3 ** (K - a - 1))
        if rng.random() < 0.85:
            ox += [base + dd * 3 ** a + 3 ** (a + 1) * hi] * 2
        else:
            ox += [base + dd * 3 ** a + 3 ** (a + 1) * hi, base + dd * 3 ** a + 3 ** (a + 1) * rng.randrange(3 ** (K - a - 1))]
    if m5 == 1:
        r5 = [0] * 12
    elif rng.random() < 0.7:
        perm = list(range(8))
        if rng.random() < 0.7:
            perm.sort(key=lambda i: (ox[i], rng.random()))
        else:
            rng.shuffle(perm)
        cl = rng.sample(range(5), 5)
        r5 = [0] * 12
        for i, idx in enumerate(perm):
            r5[idx] = cl[i // 2]
        r5[8:12] = [cl[4]] * 4
    else:
        r5 = RP.residues(ox, 5, rng)
    r7 = [0] * 12 if (m7 == 1 or rng.random() < 0.7) else RP.residues(ox, 7, rng)
    # Y
    r = rng.random()
    if r < 0.7:
        lv = rng.randrange(K)
        by = sum(rng.randrange(3) * 3 ** i for i in range(lv))
        oy = []
        for t in range(3):
            hi = sum(rng.randrange(3) * 3 ** i for i in range(lv + 1, K)) if rng.random() < 0.3 else 0
            oy += [by + t * 3 ** lv + hi] * 2
    elif r < 0.85 and K >= 2:
        lv = rng.randrange(K - 1)
        l2 = rng.randrange(lv + 1, K)
        oy = []
        for t in rng.sample(range(3), 2):
            oy += [t * 3 ** lv + u * 3 ** l2 for u in range(3)]
    elif r < 0.92:
        lv = rng.randrange(K)
        oy = [0] * 4 + [3 ** lv, 2 * 3 ** lv]
    else:
        oy = RP.tree(6, 0, K, rng, 0.2, 0.3, rng.random() < 0.5)
    y5 = [rng.randrange(5)] * 6 if (m5 == 1 or rng.random() < 0.6) else RP.residues(oy, 5, rng)
    y7 = [0] * 6 if (m7 == 1 or rng.random() < 0.6) else RP.residues(oy, 7, rng)
    m = m5 * m7
    def el(o, a5, a7):
        x = o
        n = q
        if m5 > 1:
            x = RP.crt(x, n, a5, 5)
            n *= 5
        if m7 > 1:
            x = RP.crt(x, n, a7, 7)
            n *= 7
        return x
    X = [el(o, a, b) for o, a, b in zip(ox, r5, r7)]
    Y = [el(o, a, b) for o, a, b in zip(oy, y5, y7)]
    return X, Y, q * m


def main():
    seed, secs = int(sys.argv[1]), float(sys.argv[2])
    rng = random.Random(seed)
    t0 = time.time()
    mods = {}
    choices = [(4, 5, 1), (5, 5, 1), (3, 5, 1), (4, 1, 1), (5, 1, 1), (3, 5, 7), (4, 5, 7), (6, 5, 1)]
    weights = [6, 5, 3, 1, 1, 2, 1, 1]
    k = 0
    while time.time() - t0 < secs:
        K, m5, m7 = rng.choices(choices, weights)[0]
        X, Y, n = gen822(rng, K, m5, m7)
        M = mods.get(n) or mods.setdefault(n, L.Mod(n))
        RP.check(X, Y, n, M, direct=(k % 300 == 0))
        k += 1
    print('(8,2,2) seed %d: %.0f seconds' % (seed, time.time() - t0))
    RP.report()


if __name__ == '__main__':
    main()
