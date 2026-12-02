"""R10104: the statements on the row (10,10,4), tested by exact counts over all 16777216 signings (cnt24.row, which
ASSERTS for every multiset: the cover; |E| = 381600 and E in II; S' = S_X + S_Y + S_ZD; |S_ZD| <= 578;
|S_X| <= Wt(X u Z) <= 7560, |S_Y| <= Wt(Y u Z) <= 7560; |N'| <= 34 for the two unions of fourteen; |S'| <= 15698;
|III°| <= 6 |Pi(X, Y)|; a1010.analyse's assertions on the pair (X, Y) if the modulus is at most 3000;
|N'(B)| <= 30928; at most 498906 bad signings outside F_0; and, since the runs with the seeds 1 and 21, the two
assertions on single signings that the head of cnt24.py names).
families:  lift5, lift7, lift35, liftsmall: a pair (X, Y) of t_pairs10's generator (families forced5, forced7, tree35,
           small) on Z_n, lifted to Z_(3n) as 3X, 3Y + 1, with a class Z = 3z + 2 of four (equal elements, two pairs,
           or four elements of a small set);
           five: Z_(3^K 5), the three classes random 3-trees below the first split, residues modulo 5 by structure
           (the union X u Z or Y u Z one full group (4,4,2,2,2) or (6,2,2,2,2) with the other class in one class
           modulo 5; a heavy list (6,6,4,4,4) or (8,4,4,4,4) dealt at random by pairs or by single elements; random);
           fiveseven: the same on Z_(9*35) and Z_(27*35) with residues modulo 7 by pairs or at random;
           single25: Z_(9*25), residues modulo 25 at random inside classes modulo 5 dealt as in five.
usage: t_row24.py family seed seconds"""
import sys, random, time
import r10lib as L
import cnt24 as C
import t_pairs10 as T


def mod5(rng, kind=None):
    """residues modulo 5 for (X: 10, Y: 10, Z: 4)"""
    kind = kind or rng.choice(['SX44222', 'SY44222', 'SX62222', 'heavy', 'heavy', 'heavy8', 'pairs', 'random', 'XZfull-Yfree'])
    perm = list(range(5)); rng.shuffle(perm)
    def deal(sizes, single):
        slots = [c for c, s in enumerate(sizes) for _ in range(s)]
        if single: rng.shuffle(slots)
        else:
            prs = [slots[i:i + 2] for i in range(0, 24, 2)]; rng.shuffle(prs); slots = [x for p in prs for x in p]
        return slots[:10], slots[10:20], slots[20:]
    if kind in ('SX44222', 'SY44222', 'XZfull-Yfree'):
        a = [0, 0, 0, 0, 1, 1, 2, 2, 3, 3]; z = [4, 4, 4, 4]
        if rng.random() < 0.3: a = [0, 0, 0, 4, 1, 1, 2, 2, 3, 3]; z = [4, 4, 4, 0]
        b = [4] * 10 if kind != 'XZfull-Yfree' else [rng.randrange(5) for _ in range(10)]
        x, y = (a, b) if kind != 'SY44222' else (b, a)
    elif kind == 'SX62222':
        k = rng.randrange(0, 5)                       # elements of Z in the class of six
        x = [0] * (6 - k) + [1, 1, 2, 2, 3, 3, 4, 4][:4 + k]; z = [0] * k + [1, 1, 2, 2, 3, 3, 4, 4][4 + k:]
        y = [0] * 10; x = x + [rng.randrange(5)] * (10 - len(x)); z = (z + [0] * 4)[:4]
    elif kind == 'heavy': x, y, z = deal([6, 6, 4, 4, 4], rng.random() < 0.3)
    elif kind == 'heavy8': x, y, z = deal([8, 4, 4, 4, 4], rng.random() < 0.3)
    elif kind == 'pairs':
        x, y, z = deal([rng.choice([2, 4, 6]) for _ in range(5)] + [24], False)
    else:
        x = [rng.randrange(5) for _ in range(10)]; y = [rng.randrange(5) for _ in range(10)]; z = [rng.randrange(5) for _ in range(4)]
    return [perm[c % 5] for c in x], [perm[c % 5] for c in y], [perm[c % 5] for c in z]


def gen(family, rng):
    if family.startswith('lift'):
        fam = {'lift5': 'forced5', 'lift7': 'forced7', 'lift35': 'tree35', 'liftsmall': 'small'}[family]
        while True:
            n, X, Y = T.gen(fam, rng)
            if 3 * n <= 4000: break
        r = rng.random(); zs = [rng.randrange(n) for _ in range(2)]
        Z = [zs[0]] * 4 if r < 0.5 else [zs[0], zs[0], zs[1], zs[1]] if r < 0.8 else [rng.choice(zs + [rng.randrange(n)]) for _ in range(4)]
        return 3 * n, [3 * x % (3 * n) for x in X] + [(3 * y + 1) % (3 * n) for y in Y] + [(3 * z + 2) % (3 * n) for z in Z]
    if family == 'five': K = rng.choice([2, 3, 3, 4]); qs = [5]
    elif family == 'fiveseven': K = rng.choice([2, 3]); qs = [5, 7]
    elif family == 'single25': K = 2; qs = [25]
    j0 = rng.randint(1, K - 1) if K > 2 and rng.random() < 0.3 else 1
    dg = rng.sample([0, 1, 2], 3)
    t3 = []
    for size, g in zip((10, 10, 4), dg):
        t3.append([g * 3 ** (j0 - 1) + x for x in T.gen_tree(size, j0 + 1, K, rng, pstop=0.3)])
    res = [t3[0] + t3[1] + t3[2]]; mods = [3 ** K]
    for q in qs:
        if q == 5:
            x, y, z = mod5(rng)
        elif q == 25:
            x, y, z = mod5(rng)
            x, y, z = [[c + 5 * rng.choice([0, 0, 1, 2]) for c in w] for w in (x, y, z)]
        else:
            if rng.random() < 0.5:
                slots = [c for c, s in enumerate(rng.choice([[4, 4, 4, 4, 4, 2, 2], [4, 4, 4, 4, 2, 2, 2, 2], [6, 4, 4, 4, 2, 2, 2]])) for _ in range(s)]
                prs = [slots[i:i + 2] for i in range(0, 24, 2)]; rng.shuffle(prs); slots = [a for p in prs for a in p]
            else: slots = [rng.randrange(7) for _ in range(24)]
            x, y, z = slots[:10], slots[10:20], slots[20:]
        # elements of X (and Y, Z) are sorted by the tree, so equal elements of the tree are neighbours
        res.append(x + y + z); mods.append(q)
    n = 1
    for m in mods: n *= m
    order = sorted(range(10), key=lambda i: t3[0][i]) + [10 + i for i in sorted(range(10), key=lambda i: t3[1][i])] + [20 + i for i in sorted(range(4), key=lambda i: t3[2][i])]
    B = [L.crt([res[0][o]] + [r[k] for r in res[1:]], mods) for k, o in enumerate(order)]
    return n, B


if __name__ == '__main__':
    family, seed, secs = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
    rng = random.Random(seed); t0 = time.time(); cnt = 0
    keys = ['out', 'S', 'S_X', 'S_Y', 'S_ZD', 'III0', 'Np', 'wXZ', 'wYZ', 'Pi']
    top = {k: (-1, None) for k in keys}; gap = (10 ** 9, None)
    while time.time() - t0 < secs:
        n, B = gen(family, rng)
        res = C.row(B, n); cnt += 1
        for k in keys:
            if res[k] > top[k][0]: top[k] = (res[k], (n, sorted(B)))
        g = 6 * res['Pi'] - res['III0']
        if res['III0'] > 0 and g < gap[0]: gap = (g, (n, sorted(B)))
    print('family %s, seed %d: %d multisets of twenty-four elements with first split (10,10,4), each counted exactly over all signings; no assertion failed' % (family, seed, cnt))
    names = {'out': 'bad signings outside F_0 (the theorem: at most 498906)', 'S': "|S'| (at most 15698)", 'S_X': '|S_X| (7560)', 'S_Y': '|S_Y| (7560)', 'S_ZD': '|S_ZD| (578)',
             'III0': '|III°| (70680)', 'Np': "|N'(B)| (30928)", 'wXZ': 'Wt(X u Z) (7560)', 'wYZ': 'Wt(Y u Z) (7560)', 'Pi': '|Pi(X, Y)| (11780)'}
    for k in keys: print('largest %s: %d at %s' % (names[k], top[k][0], top[k][1]))
    print('least 6|Pi| - |III°| among the multisets with III° not empty: %s at %s' % gap)
    print('%d s' % (time.time() - t0))
