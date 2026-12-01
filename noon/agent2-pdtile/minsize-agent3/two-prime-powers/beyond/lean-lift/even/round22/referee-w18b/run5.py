# run5.py -- run3.py with the modes rows14, rows10, rows8 (one first split only)
# usage: run3.py SECONDS SEED MODE     MODE: rows (the three rows on named and random 3-trees), other (all 37 first splits), targ (built cases)
import sys, time, numpy as np, itertools
from chk import *
from gen import parts3, tree, residues, build
from zc import analyse, factorize

t0 = time.time()
budget = float(sys.argv[1]); seed = int(sys.argv[2]); mode = sys.argv[3]
rng = np.random.default_rng(seed)
tab = t18_table()
stats = {}

TREES = {  # residues modulo 81 (27 for the third) of the best known multisets, pair by pair
 (14, 2, 2): ([244, 244, 252, 252, 651, 651, 1215, 1215, 1647, 1647, 1755, 1755, 1784, 1784, 2598, 2598, 2691, 2691], 81),
 (10, 4, 4): ([66, 66, 443, 443, 928, 928, 1170, 1170, 1272, 1272, 1560, 1560, 1738, 1738, 2184, 2184, 2468, 2468], 81),
 (8, 6, 4): ([1701, 1701, 3402, 3402, 2703, 2703, 3354, 3354, 1675, 1675, 955, 955, 235, 235, 3890, 3890, 1595, 1595], 27),
}
MODS = [(5,), (5, 7), (5, 7), (25,), (25, 7), (5, 11), (5, 7, 11), (7,), (5, 49)]

def with_tree(sp, mods, rng):
    if rng.random() < 0.7:
        tr, q3 = TREES[sp]; tr = [x % q3 for x in tr]
    else:
        k3 = int(rng.integers(2, 5)); tr = tree(sp, k3, rng, True); q3 = 3 ** k3
    m = 18
    pairs = rng.random() < 0.75
    cols = [(tr, q3)] + [(residues(m, q, rng, pairs), q) for q in mods]
    n = 1
    for _, q in cols: n *= q
    return [crt([(c[i], q) for c, q in cols]) for i in range(m)], n

def five_vectors(sp, rng):
    """residues modulo 5 class by class: each class gets a random vector; pairs kept with probability 1/2"""
    out = []
    for size in sp:
        if rng.random() < 0.5 and size % 2 == 0:
            v = [int(x) for x in rng.integers(0, 5, size=size // 2) for _ in (0, 1)]
        else:
            v = [int(x) for x in rng.integers(0, 5, size=size)]
        if rng.random() < 0.3: v = [int(rng.integers(0, 5))] * size
        out += v
    return out

cnt = 0
if mode in ('rows', 'rows14', 'rows10', 'rows8'):
    while time.time() - t0 < budget:
        sp = {'rows': [(14, 2, 2), (10, 4, 4), (8, 6, 4)][cnt % 3], 'rows14': (14, 2, 2), 'rows10': (10, 4, 4), 'rows8': (8, 6, 4)}[mode]
        mods = MODS[int(rng.integers(len(MODS)))]
        if rng.random() < 0.5:
            C, n = with_tree(sp, mods, rng)
        else:   # the residues modulo 5 by class vectors, the other primes from the pools
            tr, q3 = TREES[sp]; tr = [x % q3 for x in tr]
            # order of TREES lists is not class by class: sort the positions by class modulo 3
            order = sorted(range(18), key=lambda i: (-sum(1 for x in tr if x % 3 == tr[i] % 3), tr[i] % 3, i))
            v5 = five_vectors(sp, rng); r5 = [0] * 18
            for pos, i in enumerate(order): r5[i] = v5[pos]
            cols = [(tr, q3), (r5, 5)] + [(residues(18, q, rng, True), q) for q in mods if q not in (5, 25)]
            n = 1
            for _, q in cols: n *= q
            C = [crt([(c[i], q) for c, q in cols]) for i in range(18)]
        check18(C, n, tab, stats, tag='rows'); cnt += 1
elif mode == 'other':
    splits = [p for p in parts3(18)]
    while time.time() - t0 < budget:
        sp = splits[int(rng.integers(len(splits)))]
        sp = tuple(x for x in sp if x)
        mods = MODS[int(rng.integers(len(MODS)))]
        C, n = build(sp + (0,) * (3 - len(sp)), int(rng.integers(2, 5)), mods, rng)
        check18(C, n, tab, stats, tag='other'); cnt += 1
elif mode == 'targ':
    # (1) T14's referee's multiset A on Z_385 (20 signings of N_7x, 2 of N_11, N_5 empty): every D of four elements, D' = D modulo 385
    A = [1, 75, 78, 105, 135, 150, 170, 230, 232, 275, 305, 309, 310, 345]
    combos = list(itertools.combinations(range(14), 4)); rng.shuffle(combos)
    for D in combos:
        if time.time() - t0 > budget * 0.45: break
        C10 = [A[i] for i in range(14) if i not in D]; Dv = [A[i] for i in D]
        Dp = Dv if rng.random() < 0.6 else [A[int(i)] for i in rng.integers(0, 14, size=4)]
        C = [crt([(0, 3), (x, 385)]) for x in C10] + [crt([(1, 3), (x, 385)]) for x in Dv] + [crt([(2, 3), (x, 385)]) for x in Dp]
        check18(C, 1155, tab, stats, tag='targ-N7x'); cnt += 1
    stats['targ-N7x multisets'] = cnt
    # (2) (8,6,4): X = two in each of the residues 1..4 modulo 5, Y and Z in residue 0 (the proof's case B with Y inside c_1), with levels of 25, 7, 11 laid on
    c2 = 0
    while time.time() - t0 < budget:
        which = int(rng.integers(0, 4))
        r5 = [1, 1, 2, 2, 3, 3, 4, 4] + [0] * 10
        if which == 1:   # Y not inside c_1: (y_1; y_2..) = (4;2,0,0,0) or (2;2,2,0,0) or (2;4,0,0,0)
            r5[8:14] = [[0, 0, 0, 0, 1, 1], [0, 0, 1, 1, 2, 2], [0, 0, 1, 1, 1, 1]][int(rng.integers(3))]
        if which == 2:   # case A: c* meets X
            r5 = [0, 1, 1, 2, 2, 3, 3, 4] + [4, 0, 0, 0, 0, 0] + [0, 0, 0, 4]
            if rng.random() < 0.5: r5 = [0, 0, 1, 1, 2, 2, 3, 3] + [4, 4, 0, 0, 0, 0] + [0, 0, 4, 4]
        if which == 3:   # C with sizes (6,3,3,3,3), (5,4,3,3,3), (4,4,4,3,3): n_X = 2 by a group (2,2,2,2,2) of Y u Z
            kz = [[0, 0, 1, 2], [0, 1, 2, 3], [1, 2, 3, 4]][int(rng.integers(3))]
            cnt5 = [0] * 5
            for z in kz: cnt5[z] += 1
            y = [t for t in range(5) for _ in range(2 - cnt5[t])]
            xx = [0, 0] + [t for t in range(5) for _ in range(2 - (1 if t in y else 0) * 0)][:6]
            r5 = [0, 0, 1, 1, 2, 2, 3, 3][:8] + y[:6] + kz
        mods = [(5,), (25,), (5, 7), (5, 11), (25, 7), (5, 7, 11)][int(rng.integers(6))]
        cols = [([0] * 8 + [1] * 6 + [2] * 4, 3)]
        for q in mods:
            if q == 5: cols.append((r5, 5))
            elif q == 25:
                lay = int(rng.integers(0, 3))
                hi = [0] * 18
                if lay == 0:   # Y u Z takes 0, 5, 10, 15, 20 twice
                    hi[8:18] = [int(x) for x in rng.permutation([0, 0, 1, 1, 2, 2, 3, 3, 4, 4])]
                elif lay == 1: # a group (6,1,1,1,1) inside Y u Z
                    hi[8:18] = [int(x) for x in rng.permutation([0, 0, 0, 0, 0, 0, 1, 2, 3, 4])]
                else: hi = [int(x) for x in rng.integers(0, 5, size=18)]
                cols.append(([a + 5 * b for a, b in zip(r5, hi)], 25))
            elif q == 7:
                lay = int(rng.integers(0, 4))
                if lay == 0:   # X u Y takes every residue modulo 7 twice
                    v = [int(x) for x in rng.permutation([0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6])] + [int(x) for x in rng.integers(0, 7, size=4)]
                elif lay == 1: # six single elements beside a class (shapes of N_7 for twelve and N_7x for fourteen)
                    v = [0] * 18
                    for t, i in enumerate(rng.choice(18, size=6, replace=False)): v[int(i)] = t + 1
                else: v = residues(18, 7, rng, rng.random() < 0.5)
                cols.append((v, 7))
            else: cols.append((residues(18, q, rng, rng.random() < 0.5), q))
        n = 1
        for _, q in cols: n *= q
        C = [crt([(c[i], q) for c, q in cols]) for i in range(18)]
        check18(C, n, tab, stats, tag='targ-864'); cnt += 1; c2 += 1
    stats['targ-864 multisets'] = c2
print('mode', mode, 'seed', seed, ': multisets counted', cnt, '; failures', stats.get('failures', 0), '; seconds', round(time.time() - t0, 1))
for k in sorted(stats, key=str):
    print('  ', k, stats[k])
