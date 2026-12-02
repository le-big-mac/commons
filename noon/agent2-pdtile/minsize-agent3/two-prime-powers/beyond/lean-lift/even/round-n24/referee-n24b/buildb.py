# Referee n24b: built multisets of twenty-four elements, counted from the definition by cntb.py (own code).
import random, sys, math
import numpy as np
import cntb

HEAVY = [(6,6,4,4,4), (8,4,4,4,4), (10,4,4,4,2), (6,6,6,4,2), (8,6,4,4,2), (12,4,4,2,2), (10,6,4,2,2),
         (14,4,2,2,2), (16,2,2,2,2), (8,6,6,2,2), (8,8,4,2,2), (12,6,2,2,2), (10,8,2,2,2)]
SPLIT = {10: (2,2,2,2,2), 12: (4,2,2,2,2), 14: (4,4,2,2,2), 16: (4,4,4,2,2)}
R7 = (4,4,4,4,4,2,2)
R11 = (4,2,2,2,2,2,2,2,2,2,2)

def classes(sizes, p, rng, shuffle=True):
    """a list of 24 residues modulo p with the class sizes given (distinct random residues), in random order of
    the elements when shuffle"""
    assert len(sizes) <= p
    rs = rng.sample(range(p), len(sizes))
    out = []
    for r, s in zip(rs, sizes):
        out += [r] * s
    if shuffle:
        rng.shuffle(out)
    return out

def second_digits(first, split_of, rng):
    """first: residues modulo 5 of the elements; split_of: dict residue -> tuple of sizes (how that class splits
    modulo 25); classes not named lie in one class modulo 25.  Returns residues modulo 25."""
    out = list(first)
    for r in set(first):
        idx = [j for j, f in enumerate(first) if f == r]
        if r in split_of:
            sz = split_of[r]
            assert sum(sz) == len(idx), (sz, len(idx))
            digs = rng.sample(range(5), len(sz))
            dl = []
            for dg, s in zip(digs, sz):
                dl += [dg] * s
            rng.shuffle(dl)
        else:
            dl = [rng.randrange(5)] * len(idx)
        for j, dg in zip(idx, dl):
            out[j] = first[j] + 5 * dg
    return out

def combine(reslists, mods):
    n = 1
    for q in mods:
        n *= q
    B = [cntb.crt([rl[j] for rl in reslists], mods) for j in range(len(reslists[0]))]
    return sorted(B), n

def v5(d):
    k = 0
    while d % 5 == 0:
        d //= 5
        k += 1
    return k, d

def parts(B, n, i):
    """exact parts for a multiset whose level i of 5 is the level in question:
    Nprime; p = outside sum 0 and bad at 5^i; hi = outside sum 0, bad at some d with 5^(i+1) | d (the text's T+ has
    cofactor prime to 15: here every d with a higher power of 5) and not counted in p; a = outside sum 0 and bad at
    some d > 1 prime to 5; t2 = outside sum 0, bad at some 5^i e'' (e'' > 1 prime to 5) and not bad at 5^i;
    left = in N' and in none of p, hi, a, t2; lower = outside sum 0 and bad at some d with 0 < v5(d) < i"""
    sets, h = cntb.bad_sets(B, n, nonzero_only=True)
    def uni(L):
        if not L:
            return np.zeros(0, dtype=np.int64)
        return np.unique(np.concatenate(L))
    allc, pc, hic, ac, t2c, lowc = [], [], [], [], [], []
    for d, (codes, sums) in sets.items():
        c = codes[sums != 0]
        allc.append(c)
        k, e = v5(d)
        if k == 0:
            ac.append(c)
        elif k == i and e == 1:
            pc.append(c)
        elif k == i:
            t2c.append(c)
        elif k > i:
            hic.append(c)
        else:
            lowc.append(c)
    N, P, HI, A, T2, LOW = uni(allc), uni(pc), uni(hic), uni(ac), uni(t2c), uni(lowc)
    T2 = np.setdiff1d(T2, P)
    HIonly = np.setdiff1d(HI, P)
    cover = uni([P, HI, A, T2])
    left = np.setdiff1d(N, cover)
    return {'Nprime': 2 * len(N), 'p': 2 * len(P), 'hi': 2 * len(HIonly), 'hi_all': 2 * len(HI), 'a': 2 * len(A),
            't2': 2 * len(T2), 't2_new': 2 * len(np.setdiff1d(T2, uni([P, HI, A]))),
            't2_not_a': 2 * len(np.setdiff1d(T2, A)),
            'hi_new': 2 * len(np.setdiff1d(HI, uni([P, A]))),
            'p_and_a': 2 * len(np.intersect1d(P, A)), 'left': 2 * len(left), 'lower': 2 * len(LOW)}

def heavy_multiset(lst, rng, with7=R7, with11=R11, split=True, mod25=True):
    """one full group lst at level 1 of 5; the largest class split modulo 25 by SPLIT when it has ten or more"""
    first = classes(lst, 5, rng)
    res, mods = [], []
    if mod25:
        sp = {}
        if split and lst[0] >= 10:
            # the residue of the largest class
            cnt = {}
            for f in first:
                cnt[f] = cnt.get(f, 0) + 1
            big = [r for r, c in cnt.items() if c == lst[0]][0]
            sp[big] = SPLIT[lst[0]]
        res.append(second_digits(first, sp, rng)); mods.append(25)
    else:
        res.append(first); mods.append(5)
    if with7:
        res.append(classes(with7, 7, rng)); mods.append(7)
    if with11:
        res.append(classes(with11, 11, rng)); mods.append(11)
    return combine(res, mods)

def fmt(lst):
    return '(' + ','.join(str(x) for x in lst) + ')'

if __name__ == '__main__':
    rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 11)
    # (0) the author's multiset E385-0 and the definition
    E = [8, 9, 16, 21, 34, 47, 50, 60, 61, 63, 69, 79, 90, 165, 220, 241, 257, 261, 272, 273, 287, 290, 348, 381]
    r = cntb.analyse(E, 385)
    print('the text\'s E385-0 on Z_385: Nprime', r['Nprime'], 'pure5', r['pure5'], 'a', r['a'], 'rest', r['rest'])
    assert r['Nprime'] == 30928
    # (1) the record's structures, three multisets of my own
    for k in range(3):
        B, n = heavy_multiset((6,6,4,4,4), rng, mod25=False)
        r = parts(B, n, 1)
        print('record', k, 'n', n, 'B', B, {x: r[x] for x in ('Nprime', 'p', 'hi', 'a', 't2', 'left')})
        assert r['Nprime'] == 30928 and r['p'] == 28872 and r['a'] == 2056
    # (2) the thirteen heavy lists on Z_1925 with the record's lists at 7 and 11
    P = {(6,6,4,4,4): 28872, (8,4,4,4,4): 28728, (10,4,4,4,2): 26880, (6,6,6,4,2): 27000, (8,6,4,4,2): 26880,
         (12,4,4,2,2): 25344, (10,6,4,2,2): 25200, (14,4,2,2,2): 24024, (16,2,2,2,2): 22880, (8,6,6,2,2): 25200,
         (8,8,4,2,2): 25088, (12,6,2,2,2): 23760, (10,8,2,2,2): 23520}
    CLAIM = {(6,6,4,4,4): 30928, (8,4,4,4,4): 30784, (10,4,4,4,2): 29800, (6,6,6,4,2): 29056, (8,6,4,4,2): 28936,
             (12,4,4,2,2): 28584, (10,6,4,2,2): 28216, (14,4,2,2,2): 27952, (16,2,2,2,2): 27432, (8,6,6,2,2): 27256,
             (8,8,4,2,2): 27144, (12,6,2,2,2): 27126, (10,8,2,2,2): 26696}
    ATT = [(6,6,4,4,4), (8,4,4,4,4), (10,4,4,4,2), (6,6,6,4,2), (8,6,4,4,2), (10,6,4,2,2), (8,6,6,2,2), (8,8,4,2,2), (10,8,2,2,2)]
    for lst in HEAVY:
        vals = []
        for k in range(3):
            B, n = heavy_multiset(lst, rng)
            r = parts(B, n, 1)
            assert r['p'] == P[lst], (lst, r)
            assert r['Nprime'] <= CLAIM[lst], (lst, B, r)
            assert r['left'] == 0 and r['lower'] == 0
            vals.append((r['Nprime'], r['p'], r['hi'], r['a'], r['t2']))
        print('heavy', fmt(lst), 'Z_1925, three multisets: (Nprime, five equal sums, higher powers of 5 only, prime to 5, T″-kind):', vals,
              'claimed', CLAIM[lst], 'attained in all three' if all(v[0] == CLAIM[lst] for v in vals) else 'NOT attained here')
        if lst in ATT:
            assert all(v[0] == CLAIM[lst] for v in vals), lst
    print('all assertions of buildb.py hold')
