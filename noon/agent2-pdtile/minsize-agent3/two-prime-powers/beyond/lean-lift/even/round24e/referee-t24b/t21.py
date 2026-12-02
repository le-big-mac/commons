# Referee's tests of Lemma L213 (i), (ii), Lemma L195 and Remark L195' against exact counts.
import sys, time, random
import numpy as np
from math import comb
from rcount import Full, subset_codes, norm_codes, bad_at, divisors, v3, codes_of, split3

def decode(codes, k):
    return (1 - 2 * ((codes[:, None] >> np.arange(k)[None, :]) & 1)).astype(np.int64)

def sets_by_div(A, n):
    m = len(A)
    out = {}
    for d in divisors(n):
        ia, jb = bad_at(A, d)
        out[d] = codes_of(m, ia, jb)
    return out

def union(sets, pred):
    L = [sets[d] for d in sets if pred(d)]
    return np.unique(np.concatenate(L)) if L else np.zeros(0, dtype=np.int64)

def crt(rs, ms):
    n = 1
    for m in ms:
        n *= m
    x = 0
    for r, m in zip(rs, ms):
        q = n // m
        x += r * q * pow(q, -1, m)
    return x % n

fails = []
def bad(cond, what, *info):
    if not cond:
        fails.append((what, info))
        print('FAILURE', what, info, flush=True)

def check213i(B, n):
    """21 elements with 3-split (19,1,1)"""
    j0, cl = split3(B, n)
    if [len(c) for c in cl] != [19, 1, 1]:
        return None
    F = Full(B, n)
    C, u1, u2 = cl[0], cl[1][0], cl[2][0]
    tot = F.csum[0] + F.csum[1] + F.csum[2]
    nbad = 2 * int(F.BAD.sum())
    nN = 2 * int(F.N.sum())
    other = F.BAD & (np.abs(tot) != 3)
    o = 2 * int(other.sum())
    outN = other & ~F.N
    D = [B[i] for i in C] + [B[u1]]
    sD = sets_by_div(D, n)
    NpD = np.setdiff1d(union(sD, lambda d: d % 3 != 0), sD[1])
    R = F.rows(outN)
    if len(R):
        bad(bool((R[:, u1] == R[:, u2]).all()), 'L213 (i): the single elements have one sign', B, n)
        eta = norm_codes(np.concatenate([R[:, C], -R[:, [u1]]], axis=1))
        bad(bool(np.isin(eta, NpD).all()), "L213 (i): (eps|C, -w) in N'(D)", B, n)
    nout = 2 * int(outN.sum())
    bad(int(F.III.sum()) == 0, 'III empty', B, n)
    bad(nout <= 2 * len(NpD) <= 2178, "outside N with another sum <= |N'(D)| <= 2178", B, n, nout, 2 * len(NpD))
    bad(nN <= 62838 and o <= nN + 2 * len(NpD) and o <= 65016 and nbad <= 248462, 'L213 (i) numbers', B, n, nN, o, nbad)
    return dict(n=n, bad=nbad, N=nN, other=o, outN=nout, NpD=2 * len(NpD))

def class_counts(C, n):
    """for a class of odd size: (a, o, all bad, |N|, 3-split, level): a = bad signings with sum +-3"""
    s = sets_by_div(C, n)
    allb = union(s, lambda d: True)
    if len(allb):
        sums = decode(allb, len(C)).sum(axis=1)
        a = 2 * int((np.abs(sums) == 3).sum())
    else:
        a = 0
    j, cl = split3(C, n)
    return a, 2 * len(allb) - a, 2 * len(allb), 2 * len(union(s, lambda d: d % 3 != 0)), tuple(len(c) for c in cl), (j if j is not None else 99), s

def check213(B, n):
    j0, cl = split3(B, n)
    if [len(c) for c in cl] != [21, 3]:
        return None
    F = Full(B, n)
    C = [B[i] for i in cl[0]]
    a, o, allb, nN, sC, jC, _ = class_counts(C, n)
    IIIF = 2 * int((F.III & ~F.F0).sum())
    cap = 313478 if sC == (19, 1, 1) else 431996
    bad(int((F.II & ~F.N).sum()) == 0, 'two classes: II inside N', B, n)
    bad(IIIF <= a + 2 * o <= cap, 'L213 (ii): III outside F_0 <= a + 2o <= the case', B, n, IIIF, a, o, sC)
    bad(allb <= (248462 if sC == (19, 1, 1) else 215998), 'all bad of the class of twenty-one', B, n, allb, sC)
    bad(2 * int((F.BAD & ~F.F0).sum()) <= 462924, 'the row (21,3)', B, n)
    return dict(n=n, IIIF=IIIF, a=a, o=o, sC=sC, exact=(IIIF == a + 2 * o))

def cases195(sC, sK, jC, jK, nn):
    N19, T19, S19, mC, s3, oth = 16668, 65526, 57346, 34788, 48620, 544
    if sK == (3, 1, 1):
        if jK < jC:
            return 6 * N19 if nn else 8 * N19
        if jK == jC:
            top = 3 * s3 + 6 * oth if sC == (17, 1, 1) else 6 * S19
            return top if nn else 2 * N19 + top
        return 2 * T19 + 6 * mC
    if sK == (3, 2):
        if jK >= jC:
            return 2 * T19 + 4 * mC
        return 4 * T19 if nn else 2 * N19 + 4 * T19
    return 2 * T19

def check195(B, n):
    j0, cl = split3(B, n)
    if [len(c) for c in cl] != [19, 5]:
        return None
    F = Full(B, n)
    Ci, Ki = cl
    C = [B[i] for i in Ci]
    K = [B[i] for i in Ki]
    a, o, allb, nN, sC, jC, setsC = class_counts(C, n)
    setsK = sets_by_div(K, n)
    jK, clK = split3(K, n)
    sK = tuple(len(c) for c in clK)
    jK = jK if jK is not None else 99
    III0 = F.III & ~F.F0
    IIIF = 2 * int(III0.sum())
    cap = cases195(sC, sK, jC, jK, False)
    cap2 = cases195(sC, sK, jC, jK, True)
    bad(int((F.II & ~F.N).sum()) == 0, 'two classes: II inside N', B, n)
    bad(IIIF <= cap <= 377412, 'L195: III outside F_0 <= the number of its case', B, n, IIIF, cap, sC, sK, jC, jK)
    # III° from its definition: the two parts bad at no common e > 1 prime to 3
    ia, jb = np.nonzero(III0)
    nIIIo = 0
    if len(ia):
        from rcount import rows_of
        R = rows_of(24, ia, jb)
        ce = norm_codes(R[:, Ci])
        ck = norm_codes(R[:, Ki])
        common = np.zeros(len(ia), dtype=bool)
        for e in divisors(n):
            if e > 1 and e % 3 != 0:
                common |= np.isin(ce, setsC[e]) & np.isin(ck, setsK[e])
        nIIIo = 2 * int((~common).sum())
        inNp = F.Np[ia, jb]
        bad(bool((inNp | ~common).all()), "L195': III outside F_0 and N' lies in III°", B, n)
        bad(bool((inNp[common]).all()), "L195': a common e puts the signing into N'(B)", B, n)
    bad(nIIIo <= cap2 <= 344076, "L195': III° <= the number of its case", B, n, nIIIo, cap2)
    bad(2 * int((F.BAD & ~F.F0).sum()) <= 2 * int(F.Np.sum()) + nIIIo, "L195': the cover", B, n)
    bad(allb <= (65526 if sC == (17, 1, 1) else 57346) and nN <= 16668, 'the class of nineteen', B, n, allb, nN, sC)
    return dict(n=n, IIIF=IIIF, IIIo=nIIIo, cap=cap, cap2=cap2, sC=sC, sK=sK, jC=jC, jK=jK)

def tree3(rnd, size, a, lead, kind):
    """residues modulo 3^a for `size` elements that lie in one class modulo 3^lead and split at the next level by `kind`"""
    base = rnd.randrange(3 ** lead) if lead else 0
    out = []
    for i, c in enumerate(kind):
        for _ in range(c):
            hi = rnd.choice([0, 0, 0, 1, 2]) if a - lead - 1 > 0 else 0
            hi2 = rnd.choice([0, 0, 1]) if a - lead - 2 > 0 else 0
            out.append((base + i * 3 ** lead + hi * 3 ** (lead + 1) + hi2 * 3 ** (lead + 2)) % 3 ** a)
    return out

def run(mode, seed, secs):
    rnd = random.Random(seed)
    t0 = time.time()
    res = []
    while time.time() - t0 < secs:
        if mode == '213i':
            ms = rnd.choice([[5, 7], [5], [7], [5, 7], [5, 11]])
            a = rnd.choice([1, 2])
            n = 3 ** a
            for q in ms:
                n *= q
            cols = []
            for p in ms:
                k = rnd.choice(['evenD', 'evenD', 'heavy', 'one', 'pal'])
                if k == 'evenD':        # the twenty elements of D in classes of even sizes, u_2 with u_1
                    parts = [0] * p
                    for _ in range(10):
                        parts[rnd.randrange(p) if rnd.random() < 0.8 else 0] += 2
                    r = []
                    for i, c in enumerate(parts):
                        r += [i] * c
                    rnd.shuffle(r)
                    r = r + [r[-1]]
                elif k == 'heavy':
                    r = [0] * (21 - p + 1) + list(range(1, p))
                    rnd.shuffle(r)
                elif k == 'one':
                    r = [0] * 21
                else:
                    pal = [rnd.randrange(p) for _ in range(3)]
                    r = [rnd.choice(pal) for _ in range(21)]
                cols.append(r)
            r3 = [3 * rnd.choice([0, 0, 1]) % 3 ** a for _ in range(19)] + [1, 2]
            B = [crt([r3[i]] + [c[i] for c in cols], [3 ** a] + ms) for i in range(21)]
            r = check213i(B, n)
        else:
            a = rnd.choice([3, 3, 4])
            ms = rnd.choice([[], [], [5], [5], [7]])
            n = 3 ** a
            for q in ms:
                n *= q
            big, small = (21, 3) if mode == '213' else (19, 5)
            if mode == '213':
                kindC = rnd.choice([(7, 7, 7), (19, 1, 1), (9, 9, 3), (15, 3, 3), (13, 5, 3), (11, 5, 5), (17, 3, 1), (21,), (19, 2), (18, 3), (9, 6, 6)])
                kindK = (1, 1, 1)
            else:
                kindC = rnd.choice([(17, 1, 1), (17, 1, 1), (13, 3, 3), (17, 2), (7, 6, 6), (9, 5, 5), (14, 5), (11, 5, 3), (19,), (15, 2, 2), (16, 3)])
                kindK = rnd.choice([(3, 1, 1), (3, 1, 1), (3, 2), (3, 2), (5,), (4, 1), (2, 2, 1)])
            leadC = rnd.choice([1, 1, 2])
            leadK = rnd.choice([1, 1, 2])
            rc = tree3(rnd, big, a, leadC, kindC)
            rk = tree3(rnd, small, a, leadK, kindK)
            rc = [(v - v % 3) % 3 ** a for v in rc]                       # the class 0 modulo 3
            rk = [(v - v % 3 + 1) % 3 ** a for v in rk]                   # the class 1 modulo 3
            if rnd.random() < 0.5:                                          # few values, so that many signings are bad
                vals = sorted(set(rc))
                keep = vals[:3]
                rc = [v if v in keep else rnd.choice(keep) for v in rc]
            cols = []
            for p in ms:
                c = rnd.randrange(p)
                col = [c] * 24
                if rnd.random() < 0.6:
                    for _ in range(rnd.choice([1, 2, 5])):
                        col[rnd.randrange(24)] = rnd.randrange(p)
                cols.append(col)
            r3 = rc + rk
            B = [crt([r3[i]] + [c[i] for c in cols], [3 ** a] + ms) for i in range(24)]
            r = check213(B, n) if mode == '213' else check195(B, n)
        if r is not None:
            res.append(r)
    return res

if __name__ == '__main__':
    mode = sys.argv[1]
    t0 = time.time()
    if mode == 'named':
        r = check213([0] * 7 + [9] * 7 + [18] * 7 + [1, 10, 19], 27)
        print("the author's example for L213 (ii) on Z_27:", r)
        r = check195([0] * 13 + [3] * 3 + [6] * 3 + [1, 1, 1, 4, 7], 9)
        print("the author's example for L195 on Z_9:", r)
        r = check195([45, 45, 54] + [72] * 15 + [117] + [1, 37, 46, 82, 82], 135)
        print("the author's largest for L195 on Z_135:", r)
        r = check213([0, 405, 567] + [594] * 15 + [612, 846, 864] + [169, 484, 799], 945)
        print("the author's largest for L213 (ii) on Z_945:", r)
        r = check213i([126, 261, 441, 651, 882, 981, 1161, 1386, 1575, 1638, 1701, 1971, 2061, 2121, 2709, 2961, 2961, 2961, 2961, 2961, 3456], 3465)
        print("the author's largest for L213 (i) on Z_3465:", r)
    else:
        res = run(mode, int(sys.argv[2]), float(sys.argv[3]))
        print('mode', mode, 'seed', sys.argv[2], ':', len(res), 'multisets in %.0f seconds' % (time.time() - t0))
        if mode == '213i':
            print('  with a bad signing of another sum outside N:', sum(1 for r in res if r['outN'] > 0), '; largest other:', max(res, key=lambda r: r['other']),
                  '; largest outside N:', max(res, key=lambda r: r['outN']))
        elif mode == '213':
            print('  with III outside F_0 > 0:', sum(1 for r in res if r['IIIF'] > 0), '; a + 2o met exactly with o > 0:', sum(1 for r in res if r['exact'] and r['o'] > 0),
                  '; largest:', max(res, key=lambda r: r['IIIF']))
            by = {}
            for r in res:
                by[r['sC']] = by.get(r['sC'], 0) + 1
            print('  3-splits of the class of twenty-one:', by)
        else:
            print('  with III outside F_0 > 0:', sum(1 for r in res if r['IIIF'] > 0), '; with III° smaller than III outside F_0:', sum(1 for r in res if r['IIIo'] < r['IIIF']),
                  '; largest:', max(res, key=lambda r: r['IIIF']))
            by = {}
            for r in res:
                k = (r['sK'], 'jK<jC' if r['jK'] < r['jC'] else 'jK=jC' if r['jK'] == r['jC'] else 'jK>jC', r['IIIF'] > 0)
                by[k] = by.get(k, 0) + 1
            print('  cases met (3-split of K, levels, III > 0):', by)
    print('failures:', len(fails), '; %.0f s' % (time.time() - t0))
