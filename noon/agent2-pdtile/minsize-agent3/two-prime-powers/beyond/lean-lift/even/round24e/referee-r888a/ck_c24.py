# Referee: Statement C (every clause), Lemma III888 and Remark L on drawn multisets of twenty-four elements of the row (8,8,8),
# with the exact counter and the function analyse24 of ck_trip.py (its part before the runs).  usage: ck_c24.py SECONDS SEED
import sys, time
import numpy as np
SECS_C = float(sys.argv[1]); SEED_C = int(sys.argv[2])
_src = open('ck_trip.py').read().split('# ---------- A.')[0]
sys.argv = [sys.argv[0], '0', str(SEED_C)]
exec(compile(_src, 'ck_trip.py (head)', 'exec'))
rng = np.random.default_rng(SEED_C)
t_end = time.time() + SECS_C

HEAVY = [(6, 6, 4, 4, 4), (8, 4, 4, 4, 4), (10, 4, 4, 4, 2), (6, 6, 6, 4, 2), (8, 6, 4, 4, 2), (12, 4, 4, 2, 2), (10, 6, 4, 2, 2),
         (14, 4, 2, 2, 2), (16, 2, 2, 2, 2), (8, 6, 6, 2, 2), (8, 8, 4, 2, 2), (12, 6, 2, 2, 2), (10, 8, 2, 2, 2)]
SEVEN = [(4, 4, 4, 4, 4, 2, 2), (6, 4, 4, 4, 2, 2, 2), (8, 4, 4, 2, 2, 2, 2), (4, 4, 4, 4, 4, 4), (10, 4, 2, 2, 2, 2, 2), (24,), (12, 2, 2, 2, 2, 2, 2)]

def lay(sizes, pairs):
    # 24 residues from class sizes; if pairs: the elements 2i, 2i+1 get one residue (pairs stay pairs)
    out = []
    for c, k in enumerate(sizes):
        out += [c] * k
    out = out[:24] + [0] * (24 - len(out))
    if pairs:
        units = [out[i] for i in range(0, 24, 2)]
        perm = rng.permutation(12)
        res = [0] * 24
        for i in range(12):
            res[2 * i] = res[2 * i + 1] = units[int(perm[i])]
        return res
    perm = rng.permutation(24)
    return [out[int(perm[i])] for i in range(24)]

def three_digits(a3, j0):
    # 24 residues modulo 3^a3: one class modulo 3^(j0-1), three classes of eight modulo 3^j0, then sub-structures
    vals = [0] * 24
    for t in range(3):
        for i in range(8):
            e = 8 * t + i
            vals[e] = int(rng.integers(0, 3 ** (j0 - 1))) * 0 + t * 3 ** (j0 - 1)
    kinds = ['422', '62', '332', '53', 'rand', 'pairs']
    for t in range(3):
        kind = kinds[int(rng.integers(0, len(kinds)))]
        lv = j0 + int(rng.integers(0, max(1, a3 - j0)))          # the level (0-based digit index) of the class's own split
        if lv >= a3:
            continue
        if kind == '422':
            d = [0, 0, 0, 0, 1, 1, 2, 2]
        elif kind == '62':
            d = [0] * 6 + [1, 1]
        elif kind == '332':
            d = [0, 0, 0, 1, 1, 1, 2, 2]
        elif kind == '53':
            d = [0] * 5 + [1] * 3
        elif kind == 'pairs':
            d = [0, 0, 1, 1, 2, 2, 0, 0]
        else:
            d = [int(x) for x in rng.integers(0, 3, size=8)]
        for i in range(8):
            vals[8 * t + i] += d[i] * 3 ** lv
            if lv + 1 < a3 and rng.random() < 0.5:
                vals[8 * t + i] += (d[i] * (i % 3) % 3) * 3 ** (lv + 1) if kind in ('62', '332', '53') else 0
    return vals

MODS = [[(3, 3), (5, 1), (7, 1)], [(3, 4), (5, 1)], [(3, 3), (5, 2)], [(3, 2), (5, 1), (7, 1)], [(3, 4), (5, 1), (7, 1)], [(3, 3), (7, 1)]]
done = 0; best = dict(S=0, III=0, Np=0, out=0); withS = 0; withIII = 0; j0s = {}
while time.time() < t_end:
    primes = MODS[int(rng.integers(0, len(MODS)))]
    a3 = primes[0][1]
    j0 = 1 if rng.random() < 0.7 else 2
    if j0 >= a3:
        j0 = 1
    pairs = rng.random() < 0.5
    cols = [three_digits(a3, j0)]
    for p, a in primes[1:]:
        if p == 5:
            col = lay(HEAVY[int(rng.integers(0, len(HEAVY)))], pairs) if rng.random() < 0.8 else [int(x) for x in rng.integers(0, 5, size=24)]
            if a == 2:
                col = [c + 5 * int(rng.integers(0, 2)) for c in col]
        else:
            col = lay(SEVEN[int(rng.integers(0, len(SEVEN)))], pairs) if rng.random() < 0.8 else [int(x) for x in rng.integers(0, 7, size=24)]
        cols.append(col)
    R = np.array(cols, dtype=np.int64).T.copy()
    n, el = rc.crt(R, primes)
    res = analyse24(n, el, f'drawn {done}')
    done += 1
    j0s[j0] = j0s.get(j0, 0) + 1
    withS += res['S'] > 0; withIII += res['III'] > 0
    for k in best:
        best[k] = max(best[k], res[k])
print(f'ck_c24: {done} multisets of the row counted exactly from the definition, every clause of Statement C asserted on each, and triples <= F <= 57248, III \\ F_0 <= triples;')
print(f'   by j_0: {j0s}; with S\' not empty: {withS}; with III \\ F_0 not empty: {withIII}; largest values met: {best}; no assertion failed   [{time.time()-t0:.0f} s]')
