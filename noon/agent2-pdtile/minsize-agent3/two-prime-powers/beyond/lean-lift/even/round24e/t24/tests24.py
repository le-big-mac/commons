"""T24: the tests.  Every count is exact and from the definition (fast24.pieces: every signing, every divisor of the modulus).
usage: tests24.py rows SEED SECONDS [SPLIT]      built multisets of twenty-four elements over the 61 first splits (or one): the Rules, row by row
       tests24.py l213i SEED SECONDS             twenty-one elements with 3-split (19,1,1): Lemma L213 (i)
       tests24.py l213 SEED SECONDS              (21,3): Lemma L213 (ii)
       tests24.py l195 SEED SECONDS              (19,5): Lemma L195 by case, and Remark L195' (outside N'(B))
       tests24.py l996 SEED SECONDS [MOD ...]    (9,9,6) and the other rows of one even and two odd classes: Lemma L996, with a climb on |II|
What is ASSERTED is said in each function's docstring."""
import sys, time, random
from math import comb
import numpy as np
import fast24, lib24t, tlib24, tables24 as T
INF = 10 ** 6
ROWS = {r[0]: r for r in T.rows24()}
R = T.Rules(T.NP, T.OS24)
def c2(x): return 2 * int(x.sum())
def build_row(rng, n, sp, pairs=None, palsize=None, levels=None):
    """twenty-four elements with first split sp at level 1 (classes 0, 1, 2 modulo 3 in a random order).  Mode 'units' (three
    times of four): every class is cut into units of 1 to 4 equal elements (pairs most often), the units get their further
    3-adic digits from a random tree (tlib24.tree, T20's) and their residues at each other prime q from a list that is
    balanced over all q residues (most often) or over a palette.  Mode 'free': single elements with a palette."""
    a = tlib24.v3(n); rest = [q for p, q in lib24t.ppfac(n) if q % 3]; B = []
    if rng.random() < 0.75:
        units = []
        for c, r in zip(rng.sample(range(3), len(sp)), sp):
            sizes = []; left = r; big = rng.choice([2, 2, 2, 4, 3, 1])
            while left: k = min(left, big if rng.random() < 0.85 else rng.choice([1, 2])); sizes.append(k); left -= k
            for dg, k in zip(tlib24.tree(rng, len(sizes), 1, a), sizes): units.append((c, dg, k))
        res = {}
        for q in rest:
            p_ = [pp for pp, qq in lib24t.ppfac(n) if qq == q][0]
            if rng.random() < 0.7: pal = [(i * (q // p_) + (rng.randrange(q // p_) if rng.random() < 0.3 else 0)) % q for i in range(p_)]       # all p classes modulo the prime
            else: pal = rng.sample(range(q), rng.randint(1, min(q, 5)))
            lst = [pal[i % len(pal)] for i in range(len(units))]; rng.shuffle(lst)
            if rng.random() < 0.3: lst = [rng.choice(pal) for _ in units]
            res[q] = lst
        for i, (c, dg, k) in enumerate(units):
            x = tlib24.crt([(3 ** a, (c + 3 * sum(d * 3 ** t for t, d in enumerate(dg))) % 3 ** a)] + [(q, res[q][i]) for q in rest]); B += [x] * k
        return B
    pairs = rng.choice([0.0, 0.5, 0.85, 1.0]) if pairs is None else pairs
    pal = {q: rng.sample(range(q), rng.randint(1, min(q, palsize or rng.choice([2, 3, 4, 5, 7])))) for q in rest}
    memo = {}
    for c, r in zip(rng.sample(range(3), len(sp)), sp):
        for dg in tlib24.tree(rng, r, 1, a):
            key = (c, tuple(dg)) if rng.random() < pairs else (c, tuple(dg), rng.random())
            if key not in memo: memo[key] = [(q, rng.choice(pal[q])) for q in rest]
            B.append(tlib24.crt([(3 ** a, (c + 3 * sum(d * 3 ** i for i, d in enumerate(dg))) % 3 ** a)] + memo[key]))
    return B
def check_row(B, n, p=None):
    """ASSERTED for a multiset B of twenty-four elements with first split sp: Lemma T (a signing bad at d with v_3(d) < j_0
    is in N), (R0), |F_0| = 2704156, |N'| <= 30928, and by the kind of the row: (R1) II = III = empty for (24), (23,1);
    two classes: II \\ F_0 inside N'; (R5): III empty; three even classes: |E| = the column, E inside II, the rest of II
    outside F_0 at most the column 'II other'; one even and two odd classes: |II| at most (R6) AND the two pieces of
    (R6'') (Lemma L996) each at most its term; III \\ F_0 at most the column III (with the lemma number where the table
    takes one); all bad signings outside F_0 at most the row."""
    mixed = lambda sp: len(sp) == 3 and sp[2] > 1 and not all(r % 2 == 0 for r in sp)
    j0, sp, parts = fast24.split3(B, n)
    p = fast24.pieces(B, n, want_sets=mixed(sp)) if p is None else p
    sp = p['split']; row = ROWS[sp]; _, E, S, S2, III, III2, X, r0, r1, how, rule = row
    assert p['lemmaT'] and p['R0'] and p['F0'] == 2704156 and p['Np'] <= 30928, (B, n, p)
    assert p['bad'] - p['F0'] <= r1, ('row', B, n, p['bad'] - p['F0'], r1)
    if len(sp) == 1 or sp == (23, 1): assert p['II'] == 0 and p['III'] == 0, (B, n)
    elif len(sp) == 2: assert p['IIoutN'] == 0 and p['IIIF'] <= III2, (B, n, p)
    elif sp[2] == 1: assert p['III'] == 0 and p['II'] <= S, (B, n, p)
    elif all(r % 2 == 0 for r in sp): assert p['E'] == E and p['EinII'] and p['IIrest'] <= S and p['IIIF'] <= III2, (B, n, p)
    else:
        s = p['sets']; cs = s['cs']; sizes = [len(q) for q in p['parts']]; ix = [i for i in range(3) if sizes[i] % 2 == 0][0]; iy, iz = [i for i in range(3) if i != ix]
        x, y, z = sizes[ix], sizes[iy], sizes[iz]; eq = cs[iy] == cs[iz]; IIe = c2(s['II'] & eq); IIn = c2(s['II'] & ~eq)
        assert p['II'] <= S and p['IIIF'] <= III2, (B, n, p['II'], S)
        assert IIe <= min(R.NU(x + y) * T.M(z), R.NU(x + z) * T.M(y)) and IIn <= T.NP[y + z] * 2 ** x and p['II'] <= R.R6pp(x, y, z), ('R6pp', B, n, IIe, IIn)
        p['IIe'], p['IIn'] = IIe, IIn; del p['sets']
    return p
MODS = [105, 315, 945, 2835, 8505, 1155, 3465, 525, 1575, 4725, 735, 2205, 495, 585]
def rows(seed, secs, only=None):
    rng = random.Random(seed); t0 = time.time(); nb = 0; per = {}; sps = [only] if only else T.splits(24)
    while time.time() - t0 < secs:
        sp = rng.choice(sps); n = rng.choice(MODS); B = build_row(rng, n, sp)
        p = check_row(B, n); nb += 1; sp2 = p['split']; k = per.setdefault(sp2, [0, 0, 0, 0, 0, None])
        k[0] += 1; k[1] = max(k[1], p['IIrest'] if 'IIrest' in p else p['IIoutN'] if len(sp2) == 2 else p['II']); k[2] = max(k[2], p['IIIF']); k[3] = max(k[3], p['Np'])
        if p['bad'] - p['F0'] >= k[4]: k[4] = p['bad'] - p['F0']; k[5] = (n, sorted(B))
    print('rows, seed %d: %d built multisets of twenty-four elements in %.0f seconds, %d first splits met, moduli %s; no assertion failed' % (seed, nb, time.time() - t0, len(per), MODS))
    for sp in sorted(per, reverse=True):
        k = per[sp]; print('   %s: %d multisets; largest "II other" (for two classes: II outside F_0 and N\') %d (column %d), III outside F_0 %d (column %d), N\' %d, bad outside F_0 %d (row %d)' % (str(sp).replace(' ', ''), k[0], k[1], ROWS[sp][3], k[2], ROWS[sp][5], k[3], k[4], ROWS[sp][8]))
def with_sums(A, n):
    """for a class A: (pieces with sets, vector of the sum of all signs over the signings with first sign +)"""
    p = fast24.pieces(A, n, want_sets=True); tot = fast24.class_sums([range(len(A))], len(A))[0]
    return p, tot
ODD5 = [(17, 1, 1, 1, 1), (15, 3, 1, 1, 1), (13, 3, 3, 1, 1), (13, 5, 1, 1, 1), (11, 3, 3, 3, 1), (9, 3, 3, 3, 3), (7, 5, 3, 3, 3), (5, 5, 5, 5, 1), (9, 9, 1, 1, 1), (11, 7, 1, 1, 1)]
ODD7 = [(15, 1, 1, 1, 1, 1, 1), (13, 3, 1, 1, 1, 1, 1), (9, 3, 3, 3, 1, 1, 1), (3, 3, 3, 3, 3, 3, 3), (11, 5, 1, 1, 1, 1, 1), (9, 7, 1, 1, 1, 1, 1), (7, 3, 3, 3, 3, 1, 1)]
def profile_res(rng, q, p_, prof, m):
    """m residues modulo q: the classes modulo the prime p_ have the sizes of prof (in a random order of elements), the higher digits 0 or (sometimes) random"""
    cls = rng.sample(range(p_), len(prof)); lst = [c for c, k in zip(cls, prof) for _ in range(k)]; rng.shuffle(lst)
    hi = rng.random() < 0.25
    return [(c + p_ * (rng.randrange(q // p_) if hi else 0)) % q for c in lst]
def l213i(seed, secs):
    """ASSERTED for twenty-one elements with 3-split (19,1,1): the bad signings with a sum other than +-3 number at most
    65016; those of them outside N(B) at most |N'(D)|, D the class of nineteen with one single element (counted exactly), which
    is at most 2178; |N(B)| <= 62838; all bad signings at most 248462.  Three of four multisets have classes of odd sizes at 5
    and at 7 (profiles from a list, the single structure among them), the others palettes."""
    rng = random.Random(seed); t0 = time.time(); nb = 0; best = (0, None); bestout = (0, None); bestN = 0
    while time.time() - t0 < secs:
        n = rng.choice([105, 315, 945, 2835, 1155, 525, 735, 1575, 3465]); a = tlib24.v3(n)
        lead = rng.randrange(a); pf = lib24t.ppfac(n); rest = [(p_, q) for p_, q in pf if q % 3]
        d3 = [sum(d * 3 ** i for i, d in enumerate([0] * (lead + 1) + dg)) for dg in tlib24.tree(rng, 19, lead + 1, a)]
        d3 += [(c * 3 ** lead + 3 ** (lead + 1) * rng.randrange(3 ** (a - lead - 1))) % 3 ** a for c in (1, 2)]
        res = {}
        for p_, q in rest:
            if p_ in (5, 7) and rng.random() < 0.75: res[q] = profile_res(rng, q, p_, rng.choice(ODD5 if p_ == 5 else ODD7), 21)
            elif rng.random() < 0.5: res[q] = profile_res(rng, q, p_, (21 - p_ + 1,) + (1,) * (p_ - 1), 21) if p_ <= 21 else [rng.randrange(q) for _ in range(21)]
            else:
                pal = rng.sample(range(q), rng.randint(1, min(q, 4))); res[q] = [rng.choice(pal) for _ in range(21)]
        B = [tlib24.crt([(3 ** a, d3[i])] + [(q, res[q][i]) for p_, q in rest]) for i in range(21)]
        C, us = B[:19], B[19:]; j0, sp, parts = fast24.split3(B, n)
        if sp != (19, 1, 1): continue
        p, tot = with_sums(B, n); s = p['sets']
        other = s['bad'] & (np.abs(tot) != 3); o = c2(other); out = c2(other & ~s['Np'])
        D = C + us[:1]; pD = fast24.pieces(D, n)
        assert p['F0'] == 0 and o <= 65016 and out <= pD['Np'] <= 2178 and p['Np'] <= 62838 and p['bad'] <= 248462, (B, n, o, out, pD['Np'])
        nb += 1; bestN = max(bestN, p['Np'])
        if out > bestout[0]: bestout = (out, (n, sorted(B), pD['Np']))
        if o > best[0]: best = (o, (n, sorted(B), p['bad'], p['Np'], out))
    print('l213i, seed %d: %d built multisets of twenty-one elements with 3-split (19,1,1) in %.0f seconds; no assertion failed; the largest number of bad signings with a sum other than +-3: %d of 65016 at (modulus, multiset, all bad, N, outside N with another sum) %s' % (seed, nb, time.time() - t0, best[0], best[1]))
    print('   the largest number outside N with a sum other than +-3: %d of 2178 at (modulus, multiset, |N\'(D)|) %s; the largest |N(B)| met: %d of 62838' % (bestout[0], bestout[1], bestN))
def build_two(rng, n, sizes, FORCE, palC=(2, 3, 5), palK=(1, 1, 2, 5)):
    a = tlib24.v3(n); lk = min(rng.choice([1, 1, 2, 3]), a - 1); lc = min(rng.choice([1, 1, 2, 3]), a - 1)
    C = tlib24.built_class(rng, n, sizes[0], lead=[0] * lc, force=rng.choice([None, (sizes[0] - 2, 1, 1), None, (sizes[0] - 2, 2)]), palsize=rng.choice(palC))
    K = tlib24.built_class(rng, n, sizes[1], lead=[1] + [0] * (lk - 1), force=rng.choice(FORCE), palsize=rng.choice(palK), pairs=rng.choice([0.0, 1.0]))
    return C, K
def l213(seed, secs):
    """ASSERTED for twenty-four elements with first split (21,3), C the class of twenty-one: |III(B) \\ F_0| <= a + 2o (a the bad
    signings of C with sum +-3, o the others, both counted exactly on C) <= the number of its case (313478 if C is (19,1,1), else
    431996); and the row."""
    rng = random.Random(seed); t0 = time.time(); nb = 0; best = (0, None); pos = 0
    while time.time() - t0 < secs:
        n = rng.choice([81, 243, 135, 405, 945, 1215, 189, 567]); C, K = build_two(rng, n, (21, 3), [(1, 1, 1)], palK=(1, 1, 1, 2))
        if rng.random() < 0.5: K = [K[0], (K[0] + n // 3) % n, (K[0] + 2 * (n // 3)) % n]          # three elements bad at every divisor with the full power of 3
        B = C + K; j0, sp, parts = fast24.split3(B, n)
        if sp != (21, 3): continue
        p = check_row(B, n); pc, tot = with_sums(C, n); bad = pc['sets']['bad']; a_ = c2(bad & (np.abs(tot) == 3)); o = pc['bad'] - a_
        jC, sC, _ = fast24.split3(C, n); cap = 313478 if sC == (19, 1, 1) else 431996
        assert p['IIIF'] <= a_ + 2 * o and p['IIIF'] <= cap and (sC != (19, 1, 1) or o <= 65016) and (sC == (19, 1, 1) or pc['bad'] <= 215998), (B, n, p['IIIF'], a_, o, sC)
        nb += 1; pos += p['IIIF'] > 0
        if p['IIIF'] > best[0]: best = (p['IIIF'], (n, sorted(C), sorted(K), sC, a_, o))
    print('l213, seed %d: %d built multisets with first split (21,3) in %.0f seconds (%d with a signing of III outside F_0); no assertion failed; the largest |III \\ F_0| met: %d of 431996 at (modulus, C, K, 3-split of C, a, o) %s' % (seed, nb, time.time() - t0, pos, best[0], best[1]))
def l195(seed, secs):
    """ASSERTED for twenty-four elements with first split (19,5): |III(B) \\ F_0| at most the number of its CASE in the proof of
    Lemma L195 (by the 3-splits and the split levels of C and K), so at most 377412; |III(B) \\ (F_0 u N'(B))| at most the number
    of its case in Remark L195' (the list without the pairs 'N with N'); and the row."""
    rng = random.Random(seed); t0 = time.time(); nb = 0; best = (0, None); pos = 0; near = (10 ** 9, None); bestn = 0
    cs = T.L195()[1]; csn = T.L195(nn=True)[1]
    def cap(c, sC, sK, jC, jK):
        if sK == (3, 1, 1):
            if jK == jC and sC == (17, 1, 1): return c['K (3,1,1), j_K = j_C, C (17,1,1)']
            return c['K (3,1,1), j_K < j_C'] if jK < jC else c['K (3,1,1), j_K = j_C'] if jK == jC else c['K (3,1,1), j_K > j_C']
        if sK == (3, 2): return c['K (3,2), j_K >= j_C'] if jK >= jC else c['K (3,2), j_K < j_C']
        return c['K another 3-split']
    while time.time() - t0 < secs:
        n = rng.choice([81, 243, 135, 405, 945, 1215, 189, 567, 2835]); C, K = build_two(rng, n, (19, 5), [(3, 1, 1), (3, 1, 1), (3, 2)])
        B = C + K; j0, sp, parts = fast24.split3(B, n)
        if sp != (19, 5): continue
        p = check_row(B, n); (jC, sC, _), (jK, sK, _) = fast24.split3(C, n), fast24.split3(K, n); jC = INF if jC is None else jC; jK = INF if jK is None else jK
        cc = cap(cs, sC, sK, jC, jK); cn = cap(csn, sC, sK, jC, jK)
        assert p['IIIF'] <= cc <= 377412 and p['IIIo'] <= cn, (B, n, p['IIIF'], cc, p['IIIo'], cn)
        nb += 1; pos += p['IIIF'] > 0; bestn = max(bestn, p['IIIo'])
        if p['IIIF'] and cc - p['IIIF'] < near[0]: near = (cc - p['IIIF'], (n, sorted(C), sorted(K), p['IIIF'], cc))
        if p['IIIF'] > best[0]: best = (p['IIIF'], (n, sorted(C), sorted(K), sC, sK, jC, jK))
    print('l195, seed %d: %d built multisets with first split (19,5) in %.0f seconds (%d with a signing of III outside F_0); no assertion failed; the largest |III \\ F_0| met: %d of 377412 at (modulus, C, K, 3-splits, levels) %s' % (seed, nb, time.time() - t0, pos, best[0], best[1]))
    print('   nearest to the number of its own case: %d below, at %s; the largest |III \\ (F_0 u N\'(B))| met: %d' % (near[0], near[1], bestn))
def fam996(rng, n):
    """a multiset of the row (9,9,6) on Z_n, n = 3 n', built to have many signings in II: at 5 the class of six X is (2,1,1,1,1)
    and the classes of nine Y, Z lie in the class of X's two; at 7 (if 7 | n) X is six single elements and Y, Z lie in the
    seventh class; other primes: one residue, or a like structure where the prime is at most 13"""
    pf = lib24t.ppfac(n); a = tlib24.v3(n); res = {}
    for p_, q in pf:
        if p_ == 3: continue
        cl = rng.sample(range(p_), p_)
        if p_ == 5: xs = [cl[0], cl[0], cl[1], cl[2], cl[3], cl[4]]; ys = [cl[0]] * 9; zs = [cl[0]] * 9
        elif p_ == 7: xs = cl[1:7]; ys = [cl[0]] * 9; zs = [cl[0]] * 9
        elif p_ == 11 and rng.random() < 0.7: xs = cl[1:7]; ys = [cl[0]] * 5 + cl[7:11]; zs = [cl[0]] * 5 + cl[7:11]
        elif p_ == 13 and rng.random() < 0.7: xs = cl[1:7]; ys = [cl[0]] * 3 + cl[7:13]; zs = [cl[0]] * 3 + cl[7:13]
        else: xs = [cl[0]] * 6; ys = [cl[0]] * 9; zs = [cl[0]] * 9
        res[q] = xs + ys + zs
    c3 = [0] * 6 + [1] * 9 + [2] * 9
    return [tlib24.crt([(3 ** a, (c3[i] + 3 * rng.randrange(3 ** (a - 1))) % 3 ** a)] + [(q, res[q][i]) for p_, q in pf if p_ != 3]) for i in range(24)]
def l996(seed, secs, mods):
    """ASSERTED (in check_row) for every multiset met with one even class X and two odd classes Y, Z: the signings of II with
    sigma(Y) = sigma(Z) number at most min(NU(x+y) M(z), NU(x+z) M(y)), those with sigma(Y) != sigma(Z) at most NP(y+z) 2^x, and
    |II| at most (R6) and at most (R6''); for (9,9,6): 151452, 34816, 186268.  Starts: the family fam996 (half), built multisets
    of (9,9,6) (three of ten), of another row of that kind (the rest); then a climb on |II| (one element, or all equal copies of
    it, gets a new residue modulo one prime power other than the power of 3; the classes modulo 3 are held)."""
    rng = random.Random(seed); t0 = time.time(); nb = 0; best = (0, None); starts = 0; fam = (0, None)
    mods = mods or [105, 315, 525, 735, 1155, 3675, 5775, 1365, 195, 231]
    mixed = [s_ for s_ in T.splits(24) if len(s_) == 3 and s_[2] > 1 and not all(r % 2 == 0 for r in s_)]
    while time.time() - t0 < secs:
        n = rng.choice(mods); u = rng.random(); isfam = u < 0.5
        B = fam996(rng, n) if isfam else build_row(rng, n, (9, 9, 6) if u < 0.8 else rng.choice(mixed), palsize=rng.choice([2, 3, 4, 5]))
        p = check_row(B, n); nb += 1; starts += 1; cur = p['II']; stale = 0
        if isfam and cur > fam[0]: fam = (cur, (n, sorted(B), p['IIe'], p['IIn']))
        rest = [q for pp, q in lib24t.ppfac(n) if q % 3]
        while stale < 30 and time.time() - t0 < secs:
            B2 = list(B); i = rng.randrange(24); q = rng.choice(rest)
            r = rng.choice([B[rng.randrange(24)] % q, rng.randrange(q)])
            y = tlib24.crt([(qq, r if qq == q else B[i] % qq) for pp, qq in lib24t.ppfac(n)])
            if y == B[i]: continue
            for jx in [jj for jj in range(24) if B[jj] == B[i]][:rng.choice([1, 1, 2, 9])]: B2[jx] = y
            p2 = check_row(B2, n); nb += 1
            if p2['II'] >= cur:
                stale = 0 if p2['II'] > cur else stale + 1; B, cur, p = B2, p2['II'], p2
            else: stale += 1
        if p['split'] == (9, 9, 6) and cur > best[0]: best = (cur, (n, sorted(B), p['IIe'], p['IIn'], p['IIIF'], p['Np'], p['bad']))
    print('l996, seed %d, moduli %s: %d multisets with one even and two odd classes in %.0f seconds (%d starts, each with a climb on |II|); no assertion failed; the largest |II| met for (9,9,6): %d of 186268 at (modulus, multiset, II with equal sums of the two odd classes [at most 151452], II with unequal sums [at most 34816], III outside F_0, N\', all bad) %s' % (seed, mods, nb, time.time() - t0, starts, best[0], best[1]))
    print('   the largest |II| of the family fam996 before the climb: %d at (modulus, multiset, equal sums, unequal sums) %s' % fam)
def named():
    """the coordinator's best multisets of pairs on Z_8505, one or two for each first split of three even classes
    (twenty-four/recount-ends-1.out), with their pieces from the definition.  ASSERTED: check_row, and that the total equals
    the count printed in that file (a second exact count, by another program)."""
    import re
    for line in open('/home/agent3/lean/lift-check/even/twenty-four/recount-ends-1.out'):
        mm = re.match(r'^u24\S+\s+Z_(\d+)\s+12 pairs\s+first split \(([0-9, ]+)\): the search \d+, EXACT (\d+) .*pairs at \[([0-9, ]+)\]', line)
        if not mm: continue
        n = int(mm.group(1)); want = int(mm.group(3)); B = sorted(int(x) for x in mm.group(4).split(',') for _ in (0, 1))
        p = check_row(B, n); assert p['bad'] == want, (B, n, p['bad'], want); row = ROWS[p['split']]
        print('   Z_%d, first split %s: %d bad signings (the file: %d, EQUAL) = 2704156 + E %d + the rest of II outside F_0 %d (column %d) + III outside F_0 %d (column %d; outside N\' too: %d) + N\' %d; the row: %d; pairs at %s' % (n, str(p['split']).replace(' ', ''), p['bad'], want, p['E'], p['IIrest'], row[3], p['IIIF'], row[5], p['IIIo'], p['Np'], row[8], sorted(set(B)) if len(set(B)) == 12 else B))
        assert p['bad'] == p['F0'] + p['E'] + p['IIrest'] + p['IIIo'] + p['Np'] - (p['IIrest'] - p['IIrestNotNp']), (B, n, p)
if __name__ == '__main__':
    if sys.argv[1] == 'named': named(); sys.exit()
    what, seed, secs = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
    if what == 'rows': rows(seed, secs, tuple(int(x) for x in sys.argv[4].split(',')) if len(sys.argv) > 4 else None)
    elif what == 'l213i': l213i(seed, secs)
    elif what == 'l213': l213(seed, secs)
    elif what == 'l195': l195(seed, secs)
    elif what == 'l996': l996(seed, secs, [int(x) for x in sys.argv[4:]])
