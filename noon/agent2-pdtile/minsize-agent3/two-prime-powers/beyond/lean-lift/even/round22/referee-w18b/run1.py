# run1.py -- (i) the 33 sums of T18's columns; (ii) the named multisets through every clause; (iii) Lemma 3 on fourteen elements
import sys, time, numpy as np
from chk import *
from zc import analyse, factorize

t0 = time.time()
budget = float(sys.argv[1]) if len(sys.argv) > 1 else 200.0
seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1
rng = np.random.default_rng(seed)

# (i)
tab = t18_table()
print('rows of T18\'s table read:', len(tab))
sums = {}
for sp, (e, ii, iii) in tab.items():
    sums[sp] = iii if len(sp) == 2 else (0 if len(sp) == 1 else e + ii + iii)
first4 = [(6, 6, 6), (8, 6, 4), (10, 4, 4), (14, 2, 2)]
rest = sorted(((v, sp) for sp, v in sums.items() if sp not in first4), reverse=True)
print('the', len(rest), 'sums other than the four first rows, largest first:', rest)
print('the four first rows by T18\'s columns alone:', [(sp, tab[sp], sum(tab[sp])) for sp in first4])

# (ii)
named = [
 ("T18 57604 (6,6,6)", [558, 558, 646, 646, 1355, 1355, 1463, 1463, 1555, 1555, 1599, 1599, 1924, 1924, 2037, 2037, 2381, 2381], 2835),
 ("R14a 57594 (14,2,2)", [244, 244, 252, 252, 651, 651, 1215, 1215, 1647, 1647, 1755, 1755, 1784, 1784, 2598, 2598, 2691, 2691], 2835),
 ("T18 third referee 57558 (10,4,4)", [66, 66, 443, 443, 928, 928, 1170, 1170, 1272, 1272, 1560, 1560, 1738, 1738, 2184, 2184, 2468, 2468], 2835),
 ("R8 second referee 57528 (8,6,4)", [1701, 1701, 3402, 3402, 2703, 2703, 3354, 3354, 1675, 1675, 955, 955, 235, 235, 3890, 3890, 1595, 1595], 4725),
 ("R10 first referee |S'| = 140 (10,4,4)", [85, 85, 102, 102, 140, 140, 276, 276, 279, 279, 280, 280, 450, 450, 453, 453, 470, 470], 525),
 ("class of eighteen of the record", [38207, 38207, 44540, 44540, 60401, 60401, 65930, 65930, 67814, 67814, 70931, 70931, 73805, 73805, 91979, 91979, 93047, 93047], 93555),
 ("text 8468 (6,6,6)", [16, 86, 93, 97, 113, 140, 140, 141, 160, 160, 167, 174, 194, 222, 223, 304, 315, 315], 405),
]
stats = {}
for name, C, n in named:
    rec = check18(C, n, tab, stats, tag=name)
    print(name, '| Z_%d |' % n, {k: rec[k] for k in rec if k in ('split', 'Z', 'E', 'Sp', 'sC', 'ZIII', 'Np', 'bad', 'Z_and_Np', 'bad_minus_F0_Np', 'nA', 'nAp', 'Z14', 'split14', 'Y14', 'nU', 'nUp', 'WA', 'WAp', 'n5A', 'n5Ap', 'Z10', 'nX', 'nY', 'nZ')}, flush=True)
print('failures on the named multisets:', stats.get('failures', 0), '; seconds', round(time.time() - t0, 1), flush=True)

# (iii) fourteen elements
def parts3(r):
    return [(a, b, r - a - b) for a in range(r, 0, -1) for b in range(min(a, r - a), -1, -1) if 0 <= r - a - b <= b]

def tree(sizes, k3, rng, pairs):
    """residues modulo 3^k3 with the given classes modulo 3; below, random splits (pairs: keep equal pairs together)"""
    def sub(r, level):
        if level >= k3 or r <= 1: return [0] * r
        if pairs and r % 2 == 0:
            if r == 2: return [0, 0] if rng.random() < 0.9 else [0, 3 ** level]
            h = r // 2
            opts = [p for p in parts3(h)]
            p = opts[rng.integers(len(opts))] if rng.random() < 0.5 else (max(h - 2, 1), 1 if h >= 2 else 0, 1 if h >= 3 else 0)
            p = tuple(2 * x for x in p)
        else:
            opts = parts3(r); p = opts[rng.integers(len(opts))]
        res = []
        for part, dg in zip(p, rng.permutation(3)):
            if part: res += [int(dg) * 3 ** level + x for x in sub(part, level + 1)]
        return res
    out = []
    for part, dg in zip(sizes, (0, 1, 2)):
        if part: out += [dg + x for x in sub(part, 1)]
    return out

def residues(m, q, rng, pairs):
    """residues modulo the prime power q for m elements"""
    p = min(factorize(q))
    mode = rng.integers(0, 5)
    if mode == 0: return [0] * m
    if mode == 1:
        if pairs: v = [int(x) for x in rng.integers(0, p, size=m // 2 + 1) for _ in (0, 1)][:m]
        else: v = [int(x) for x in rng.integers(0, p, size=m)]
    elif mode == 2:   # one large class and single elements
        k = int(rng.integers(1, p)); v = [0] * m
        for t, i in enumerate(rng.choice(m, size=min(k, m), replace=False)): v[int(i)] = t + 1 if t + 1 < p else 0
    elif mode == 3:   # two or three residues only
        pool = rng.choice(p, size=int(rng.integers(2, 4)), replace=False); v = [int(pool[rng.integers(len(pool))]) for _ in range(m)]
    else:             # near-uniform single elements
        v = [int(x) for x in rng.permutation(np.arange(m) % p)]
    if q > p:         # a second level: digits from a small pool
        hi = [int(x) for x in rng.integers(0, 2 if rng.random() < 0.7 else p, size=m)]
        v = [a + p * b for a, b in zip(v, hi)]
    return v

def build(sizes, k3, mods, rng):
    pairs = rng.random() < 0.6
    m = sum(sizes)
    tr = tree(sizes, k3, rng, pairs)
    cols = [(tr, 3 ** k3)] + [(residues(m, q, rng, pairs and rng.random() < 0.8), q) for q in mods]
    n = 1
    for _, q in cols: n *= q
    return [crt([(c[i], q) for c, q in cols]) for i in range(m)], n

if __name__ == '__main__':
    st14 = {}
    r = check14([97, 97, 127, 127, 298, 298, 469, 469, 481, 481, 500, 500, 870, 870], 945, T14COL, st14)
    print('T14\'s multiset on Z_945:', {k: v for k, v in r.items() if k != 'classes'})
    splits14 = [p for p in parts3(14)]
    modsets = [(5,), (5, 7), (25,), (5, 11), (7,), (25, 7)]
    cnt = 0
    while time.time() - t0 < budget:
        sp = (10, 2, 2) if rng.random() < 0.35 else splits14[rng.integers(len(splits14))]
        mods = modsets[rng.integers(len(modsets))]
        D, n = build(sp, int(rng.integers(2, 5)), mods, rng)
        check14(D, n, T14COL, st14); cnt += 1
    print('fourteen elements: multisets counted', cnt, '; failures', st14.get('failures', 0), '; seconds', round(time.time() - t0, 1))
    for k in sorted(st14, key=str):
        print('  ', k, st14[k])
