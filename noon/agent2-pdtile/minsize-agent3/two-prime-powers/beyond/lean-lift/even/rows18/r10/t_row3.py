r"""R10, AFTER THE REFEREES' REPORTS (t_row3.py = t_row2.py with the sharper numbers; see the lines (T8) below).
R10: the statements of my text against exact counts (from the definition, lib18.bad_at) on multisets with first split (10,4,4).
usage: t_row.py SEED SECONDS KIND     KIND: m3 (moduli 3*m, m prime to 3: III empty), tree (moduli with 9, 27, 81), named,
 n14 (C u Y built to have many signings of N' at 7^l*5^i and 11^a*5^i with N_5 empty; Z a copy of Y, or of four elements of C u Y, or random)
Asserted for every multiset B = C u Y u Z (classes of 10, 4, 4 at the split level):
 (T1) |E| = 6960 and E inside II;                                  [Theorem R, cover]
 (T2) |III \ (F_0 u N'(B))| <= 1368 = 36*38, and |O*(C)| <= 38;     [Lemma III, Statement O10+]
 (T3) |S'| <= W(C u Y) and |S'| <= W(C u Z), W(A) = sum over eta in N'(A) of w(tau(eta));   [Lemma W (1)]
 (T4) W(A) <= 170, the part of W from signings without fourteen equal signs <= 168; if A is one full group
      (4,4,2,2,2) or (6,2,2,2,2) at its first live level of 5: W(A) <= 130, 140;             [Lemma W (2)]
 (T5) Lemma H for all five heavy structures of B (one full group at a level of 5): for A = C u Y, C u Z the signings of N'(A)
      without fourteen equal signs exist only for the vectors of Lemma H, at most 32, 30, 18, 18, 20, 8, 22, 8 of them; W(A) <= 140;
      |S'| <= 82, 122, 140, 130, 140 for (4,4,4,4,2), (6,4,4,2,2), (6,6,2,2,2), (8,4,2,2,2), (10,2,2,2,2);   [Lemma H, Lemma S]
 (T6) |N'(B)| <= 544; <= 484 unless B is one full group (4,4,4,4,2) or (6,4,4,2,2) at a level of 5 (then 544, 512);  [N18, input]
 (T7) |S'| + |N'(B)| <= 634 and Bad outside F_0 <= 8962.            [Theorem R]
 (T8) added after the reports: |S'| <= 34, 66, 74, 130, 140 [Lemma S+]; |S' u N'(B)| <= 578, 578, 556, 610, 552 under the five heavy
      structures [Remark U]; if B is not heavy: |N'(B)| <= 428 [T18's Remark N18' (ii)] and |S'| + |N'| <= 596; W(A) <= 140 for
      every A [T14's Remark N14']; |S' u N'(B)| <= 610 and Bad outside F_0 <= 8938 for every multiset [Theorems R+ and R++];
      |III outside F_0 and N'| <= 36 * (the number of the 3-split of C) [Remark III'].  Also recorded: the split level of C minus
      that of B, and at which differences 1368 was met.
 kinds added: deep (the class of ten splits one or two levels below the first level under B's split), named4 (the first referee's four).
"""
import sys, time, numpy as np
from math import comb
from collections import Counter, defaultdict
import lib18, an
W4 = {0: 6, 2: 4, -2: 4, 4: 1, -4: 1}
def nprime_mask(A, n):
    """signings (first sign +) of the multiset A outside sum 0, bad at some divisor of n prime to 3"""
    S = lib18.signs(len(A)); m = np.zeros(len(S), dtype=bool)
    for d in lib18.divisors(n):
        if d % 3 and d > 1: m |= lib18.bad_at(A, d, S)
    return S, m & (S.sum(axis=1, dtype=np.int64) != 0)
def Wof(Cl, Yl, n):
    """W(A), its part from the signings without fourteen equal signs, and the number of those signings; A = C u Y, eta = (eps|C, -eps|Y)"""
    A = Cl + Yl; S, m = nprime_mask(A, n); rows = S[m].astype(np.int64)
    tot = 0; nonc = 0; cnt = 0
    for r in rows:
        tau = -int(r[len(Cl):].sum()); w = W4[tau]
        tot += 2 * w
        if abs(int(r.sum())) != len(A): nonc += 2 * w; cnt += 2
    return tot, nonc, cnt
def ostar(Cl, n):
    """signings of C outside sum 0 bad at some d with v_3(d) >= split level of C"""
    j, cls = an.split3(Cl, n)
    if j is None: return 0, (len(Cl),)
    S = lib18.signs(len(Cl)); m = np.zeros(len(S), dtype=bool)
    for d in lib18.divisors(n):
        if an.v3(d) >= j: m |= lib18.bad_at(Cl, d, S)
    return 2 * int((m & (S.sum(axis=1, dtype=np.int64) != 0)).sum()), tuple(len(c) for c in cls)
OROW = {(10,): 0, (9, 1): 0, (8, 2): 16, (7, 3): 36, (6, 4): 12, (5, 5): 32, (8, 1, 1): 26, (7, 2, 1): 0, (6, 3, 1): 24, (5, 4, 1): 20,
        (6, 2, 2): 38, (5, 3, 2): 28, (4, 4, 2): 32, (4, 3, 3): 36}
def heavy(B, n):
    """(i, s, classes) if B is one full group at level i of 5 (all of B in one class modulo 5^(i-1), five classes modulo 5^i)"""
    i = 1
    while n % 5 ** i == 0:
        if len(set(b % 5 ** (i - 1) for b in B)) > 1: return None
        cl = Counter(b % 5 ** i for b in B)
        if len(cl) == 5: return i, tuple(sorted(cl.values(), reverse=True)), cl
        if len(cl) > 1: return None
        i += 1
    return None
HV = {(4, 4, 4, 4, 2): 544, (6, 4, 4, 2, 2): 512, (6, 6, 2, 2, 2): 482, (8, 4, 2, 2, 2): 480, (10, 2, 2, 2, 2): 484}
SB = {(4, 4, 4, 4, 2): 34, (6, 4, 4, 2, 2): 66, (6, 6, 2, 2, 2): 74, (8, 4, 2, 2, 2): 130, (10, 2, 2, 2, 2): 140}
UB = {(4, 4, 4, 4, 2): 578, (6, 4, 4, 2, 2): 578, (6, 6, 2, 2, 2): 556, (8, 4, 2, 2, 2): 610, (10, 2, 2, 2, 2): 552}
DIFF = defaultdict(int); DIFF1368 = defaultdict(int)
ALLOWED = {(4, 4, 4, 4, 2): {(4, 4, 2, 2, 2): 32}, (6, 4, 4, 2, 2): {(4, 4, 2, 2, 2): 32, (6, 2, 2, 2, 2): 30, (6, 3, 3, 1, 1): 18},
           (8, 4, 2, 2, 2): {(4, 4, 2, 2, 2): 32, (6, 2, 2, 2, 2): 30, (8, 3, 1, 1, 1): 18},
           (6, 6, 2, 2, 2): {(4, 4, 2, 2, 2): 32, (6, 2, 2, 2, 2): 30, (6, 5, 1, 1, 1): 20, (5, 5, 2, 2, 0): 8},
           (10, 2, 2, 2, 2): {(6, 2, 2, 2, 2): 30, (10, 1, 1, 1, 1): 22, (10, 2, 2, 0, 0): 8}}
MAXS = defaultdict(int); MET = defaultdict(int); BEST = {}
def check(B, n, tag=''):
    r = an.pieces(B, n); j0, cls = an.split3(B, n)
    if r['split'] != (10, 4, 4): return None
    Cl = [B[i] for i in cls[0]]; Yl = [B[i] for i in cls[1]]; Zl = [B[i] for i in cls[2]]
    assert r['E'] == 6960 and r['EinII'] == 6960, ('T1', B, n, r)
    assert r['III-N'] <= 1368, ('T2', B, n, r)
    o, sp = ostar(Cl, n); assert o <= 38 and o <= OROW[sp], ('T2 O*', Cl, n, o, sp)
    W1, W1n, c1 = Wof(Cl, Yl, n); W2, W2n, c2 = Wof(Cl, Zl, n)
    assert r['S'] <= W1 and r['S'] <= W2, ('T3', B, n, r, W1, W2)
    assert W1 <= 170 and W2 <= 170 and W1n <= 168 and W2n <= 168 and r['S'] <= 170, ('T4', B, n, r, W1, W2)
    h = heavy(B, n); s = h[1] if h else None
    for Al, Wv, Wn, cn in ((Cl + Yl, W1, W1n, c1), (Cl + Zl, W2, W2n, c2)):
        ha = heavy(Al, n)
        if ha and ha[1] == (4, 4, 2, 2, 2): assert Wv <= 130 and Wn <= 128, ('T4 44222', B, n, Wv)
        if ha and ha[1] == (6, 2, 2, 2, 2): assert Wv <= 140 and Wn <= 138, ('T4 62222', B, n, Wv)
        if s in ALLOWED:
            q = 5 ** h[0]; a = tuple(sorted((sum(1 for x in Al if x % q == c) for c in h[2]), reverse=True))
            if cn: assert a in ALLOWED[s] and cn <= ALLOWED[s][a], ('T5 Lemma H', B, n, s, a, cn)
            MET[("nonconst", s, a)] = max(MET[("nonconst", s, a)], cn); assert Wv <= 140, ("T5 W", B, n, s, a, Wv)
    if s in SB: assert r['S'] <= SB[s], ('T5', B, n, s, r)
    assert r['N'] <= 544, ('T6', B, n, r)
    if s in HV: assert r['N'] <= HV[s], ('T6 heavy', B, n, s, r)
    if s not in ((4, 4, 4, 4, 2), (6, 4, 4, 2, 2)): assert r['N'] <= 484, ('T6 484', B, n, s, r)
    assert r['S'] + r['N'] <= 634 and r['out'] <= 8962, ('T7', B, n, r)
    union = r['S'] + r['N'] - r['S&N']
    assert union <= 610 and r['out'] <= 8938 and W1 <= 140 and W2 <= 140, ('T8', B, n, r, W1, W2)
    if s in UB: assert union <= UB[s], ('T8 union', B, n, s, r)
    else: assert r['N'] <= 428 and r['S'] + r['N'] <= 596, ('T8 not heavy', B, n, r)
    assert r['III-N'] <= 36 * OROW[sp], ('T8 III by the 3-split of C', B, n, r, sp)
    jc = an.split3(Cl, n)[0]; dj = 'none' if jc is None else jc - j0; DIFF[dj] += 1
    if r['III-N'] == 1368: DIFF1368[dj] += 1
    MAXS[(s if s in HV else 'other', 'union')] = max(MAXS[(s if s in HV else 'other', 'union')], union)
    key = s if s in HV else 'other'
    for name, val in (('S', r['S']), ('W', max(W1, W2)), ('S+N', r['S'] + r['N']), ('N', r['N']), ('III-N', r['III-N']), ('out', r['out']), ('O*', o), ('SuN', r['SuIIIuN'] - r['III-N'] if r['III&N'] == 0 and r['S&III'] == 0 else 0)):
        MAXS[(key, name)] = max(MAXS[(key, name)], val)
    MAXS[('all', 'out')] = max(MAXS[('all', 'out')], r['out'])
    if r['out'] >= BEST.get('out', (0,))[0]: BEST['out'] = (r['out'], n, sorted(B), {k: v for k, v in r.items() if k in ('E', 'S', 'III', 'N', 'III-N')})
    MET['count'] += 1; MET[('n', n)] += 1; MET[('kind', key)] += 1
    return r
def report(head):
    print(head)
    print('multisets with first split (10,4,4) checked: %d; by modulus: %s' % (MET['count'], ', '.join('%d: %d' % (k[1], v) for k, v in sorted((k, v) for k, v in MET.items() if isinstance(k, tuple) and k[0] == 'n'))))
    for key in list(HV) + ['other']:
        print('  %-18s %5d multisets; largest met: S\' %d, W %d, N\' %d, S\'+N\' %d, S\' u N\' %d, III outside N\' %d, O*(C) %d, Bad outside F_0 %d' % (str(key), MET[('kind', key)], MAXS[(key, 'S')], MAXS[(key, 'W')], MAXS[(key, 'N')], MAXS[(key, 'S+N')], MAXS[(key, 'union')], MAXS[(key, 'III-N')], MAXS[(key, 'O*')], MAXS[(key, 'out')]))
    print('  Lemma H, signings of N\'(A) without fourteen equal signs, largest number met by (structure of B, vector of A):', {str(k[1:]): v for k, v in sorted(MET.items(), key=str) if isinstance(k, tuple) and k[0] == 'nonconst' and v})
    print('  split level of C minus split level of B (multisets):', dict(sorted(DIFF.items(), key=str)), ' with 1368 signings of III outside N\':', dict(sorted(DIFF1368.items(), key=str)))
    print('  largest Bad outside F_0 met:', BEST.get('out'))
    print('  all assertions passed'); sys.stdout.flush()
# ---------- builders
def crt(res, mods):
    n = 1
    for m in mods: n *= m
    x = 0
    for r, m in zip(res, mods):
        M = n // m; x += r * M * pow(M, -1, m)
    return x % n
def deal(rng, sizes, k):
    """a random list of k residues 0..len(sizes)-1 with the given class sizes (sizes add up to k)"""
    l = [t for t, s in enumerate(sizes) for _ in range(s)]; rng.shuffle(l); return l
def struct5(rng):
    u = rng.random()
    if u < 0.75: s = list(rng.choice(np.array(list(HV)), 1)[0])
    else:
        s = [0] * 5
        for _ in range(18): s[rng.integers(5)] += 1
    rng.shuffle(s); return [int(x) for x in s]
def struct7(rng):
    u = rng.random()
    if u < 0.4: s = [4, 4, 2, 2, 2, 2, 2]
    elif u < 0.5: s = [6, 2, 2, 2, 2, 2, 2]
    elif u < 0.6: s = [18, 0, 0, 0, 0, 0, 0]
    elif u < 0.7: s = [9, 4, 1, 1, 1, 1, 1]
    elif u < 0.8: s = [12, 1, 1, 1, 1, 1, 1]
    else:
        s = [0] * 7
        for _ in range(18): s[rng.integers(7)] += 1
    rng.shuffle(s); return [int(x) for x in s]
def build_m3(rng):
    mods = [3] + list(rng.choice(np.array([[5], [5, 7], [25], [25, 7], [5, 49], [5, 11], [5, 13], [5, 7, 11], [7], [5, 7, 13]], dtype=object), 1)[0])
    cls3 = [0] * 10 + [1] * 4 + [2] * 4
    pairs = rng.random() < 0.6
    res = [cls3]
    for q in mods[1:]:
        if q in (5, 25):
            if pairs:
                s = struct5(rng)
                if all(x % 2 == 0 for x in s):
                    # deal pairs: C five pairs, Y two pairs (or one four), Z two pairs
                    half = deal(rng, [x // 2 for x in s], 9); r5 = [half[i // 2] for i in range(18)]
                else: r5 = deal(rng, s, 18)
            else: r5 = deal(rng, struct5(rng), 18)
            u = rng.random()
            if u < 0.35:      # targeted: a class of four all in one class modulo 5 (the best multiset known), or both
                c = int(rng.integers(5)); r5[10:14] = [c] * 4
                if rng.random() < 0.6: r5[14:18] = [c if rng.random() < 0.5 else int(rng.integers(5))] * 4
            if q == 25:
                v = rng.random()
                if v < 0.3: hi = [0] * 18
                elif v < 0.6: hi = [int(rng.integers(5)) for _ in range(18)]
                else:
                    hi = [0] * 18
                    big = Counter(r5).most_common(1)[0][0]; idx = [i for i in range(18) if r5[i] == big]
                    for t, i in enumerate(idx): hi[i] = t % 5 if rng.random() < 0.8 else int(rng.integers(5))
                res.append([a + 5 * b for a, b in zip(r5, hi)])
            else: res.append(r5)
        elif q in (7, 49):
            s = struct7(rng)
            if pairs and all(x % 2 == 0 for x in s):
                half = deal(rng, [x // 2 for x in s], 9); r7 = [half[i // 2] for i in range(18)]
            else: r7 = deal(rng, s, 18)
            if q == 49: r7 = [a + 7 * (int(rng.integers(7)) if rng.random() < 0.5 else 0) for a in r7]
            res.append(r7)
        else:
            u = rng.random()
            if u < 0.5: res.append([0] * 18)
            else: res.append([int(rng.integers(q)) if rng.random() < 0.7 else 0 for _ in range(18)])
    n = 1
    for m in mods: n *= m
    return [crt([r[i] for r in res], mods) for i in range(18)], n
def build_tree(rng):
    p3 = int(rng.choice([9, 27, 81])); mods = [p3] + list(rng.choice(np.array([[5], [5, 7], [7], [5], [5, 7]], dtype=object), 1)[0])
    # 3-digits: C in class 0, Y in 1, Z in 2 modulo 3; higher digits by a tree
    def tree(k, kind):
        out = []
        if kind == 'best10':   # (6,2,2) then (2,2,2)
            d1 = [0] * 6 + [1] * 2 + [2] * 2; d2 = [0, 0, 1, 1, 2, 2] + [0] * 4
            out = [3 * a + 9 * b + 27 * int(rng.integers(3)) * 0 for a, b in zip(d1, d2)]
        elif kind == 'const': out = [0] * k
        elif kind == 'pairs': out = [x for x in [3 * int(rng.integers(p3 // 3)) for _ in range(k // 2)] for _ in range(2)]
        else: out = [3 * int(rng.integers(p3 // 3)) for _ in range(k)]
        return [x % p3 for x in out]
    kc = rng.choice(['best10', 'best10', 'pairs', 'rand']); ky = rng.choice(['const', 'const', 'pairs', 'rand']); kz = rng.choice(['const', 'const', 'pairs', 'rand'])
    r3 = tree(10, kc) + [1 + x for x in tree(4, ky)] + [2 + x for x in tree(4, kz)]
    res = [r3]
    for q in mods[1:]:
        if q == 5:
            s = struct5(rng)
            if all(x % 2 == 0 for x in s) and rng.random() < 0.8:
                half = deal(rng, [x // 2 for x in s], 9); r5 = [half[i // 2] for i in range(18)]
            else: r5 = deal(rng, s, 18)
            if rng.random() < 0.4:
                c = int(rng.integers(5)); r5[10:14] = [c] * 4
                if rng.random() < 0.6: r5[14:18] = [c] * 4
            res.append(r5)
        else:
            s = struct7(rng)
            if all(x % 2 == 0 for x in s) and rng.random() < 0.8:
                half = deal(rng, [x // 2 for x in s], 9); r7 = [half[i // 2] for i in range(18)]
            else: r7 = deal(rng, s, 18)
            res.append(r7)
    n = 1
    for m in mods: n *= m
    return [crt([r[i] for r in res], mods) for i in range(18)], n

T14REF = [1, 75, 78, 105, 135, 150, 170, 230, 232, 275, 305, 309, 310, 345]   # T14, Remark N14': Z_385, 20 signings of N_7x and 2 of N_11
def build_n14(rng):
    u = rng.random()
    if u < 0.3: A = list(T14REF); mods = [5, 7, 11]
    else:
        mods = [5, 7] + ([11] if rng.random() < 0.3 else [])
        s7 = [[8, 1, 1, 1, 1, 1, 1], [5, 4, 1, 1, 1, 1, 1], [6, 3, 1, 1, 1, 1, 1], [10, 1, 1, 1, 1, 1, 1][:0] or [7, 2, 1, 1, 1, 1, 1], [4, 4, 2, 1, 1, 1, 1], [6, 1, 1, 1, 1, 1, 1, ]][int(rng.integers(6))]
        s7 = list(s7); s7[0] += 14 - sum(s7); r7 = [t for t, k in enumerate(s7) for _ in range(k)]
        s5 = [[10, 1, 1, 1, 1], [9, 2, 1, 1, 1], [8, 2, 2, 1, 1], [6, 5, 1, 1, 1], [7, 4, 1, 1, 1], [6, 2, 2, 2, 2]][int(rng.integers(6))]
        r5 = [t for t, k in enumerate(s5) for _ in range(k)]
        v = rng.random()
        if v < 0.5: rng.shuffle(r5)
        elif v < 0.8:   # the single elements of 7 into the big class of 5
            r5 = r5[::-1]
            if rng.random() < 0.5: r5[:6] = list(rng.permutation(r5[:6]))
        r11 = [0] * 14 if len(mods) == 3 and rng.random() < 0.6 else [int(rng.integers(11)) for _ in range(14)]
        res = [r5, r7] + ([r11] if len(mods) == 3 else [])
        A = [crt([r[i] for r in res], mods) for i in range(14)]
    m = 1
    for q in mods: m *= q
    idx = list(rng.permutation(14)); Y = [A[i] for i in idx[:4]]; C = [A[i] for i in idx[4:]]
    v = rng.random()
    if v < 0.45: Z = list(Y)
    elif v < 0.8: Z = [A[i] for i in rng.choice(14, 4, replace=False)]
    else: Z = [int(rng.integers(m)) for _ in range(4)]
    n = 3 * m
    lift = lambda x, c: crt([c, x % m], [3, m])
    return [lift(x, 0) for x in C] + [lift(x, 1) for x in Y] + [lift(x, 2) for x in Z], n
def build_exc(rng):
    """the six exceptional vectors of Lemma H (b), (c), built so that the signings without fourteen equal signs exist (see the proof)"""
    fam = int(rng.integers(6)); h = None
    if fam == 0:    # (6,4,4,2,2), a = (6,3,3,1,1)
        f = [0] * 6 + [1] * 3 + [2] * 3 + [3, 4]; g = [1, 2, 3, 4, 5, 6] + [0] * 8; fz = [1, 2, 3, 4]; q5 = 5
    elif fam == 1:  # (8,4,2,2,2), a = (8,3,1,1,1)
        f = [0] * 8 + [1] * 3 + [2, 3, 4]; g = [0, 0, 1, 2, 3, 4, 5, 6] + [0] * 6; fz = [1, 2, 3, 4]; q5 = 5
    elif fam == 2:  # (6,6,2,2,2), a = (6,5,1,1,1)
        f = [0] * 6 + [1] * 5 + [2, 3, 4]; g = [1, 2, 3, 4, 5, 6] + [0] * 8; fz = [1, 2, 3, 4]; q5 = 5
    elif fam == 3:  # (10,2,2,2,2), a = (10,1,1,1,1); with 11: the ten and a single element in eleven classes
        f = [0] * 10 + [1, 2, 3, 4]; g = [0, 0, 0, 0, 1, 2, 3, 4, 5, 6] + [0] * 4; fz = [1, 2, 3, 4]; q5 = 5
        if rng.random() < 0.5: h = list(range(1, 11)) + [0] * 4
    elif fam == 4:  # (6,6,2,2,2), a = (5,5,2,2,0), level 2 of 5
        f = [0, 5, 10, 15, 20, 1, 6, 11, 16, 21, 2, 2, 3, 3]; g = [int(rng.integers(7)) if rng.random() < 0.3 else 0 for _ in range(14)]
        fz = [int(5 * rng.integers(5)), int(1 + 5 * rng.integers(5)), 4, 4 + 5 * int(rng.integers(2))]; q5 = 25
    else:           # (10,2,2,2,2), a = (10,2,2,0,0), level 2 of 5: the ten as (2^5) or as (6,1^4) with the six in six classes modulo 7
        if rng.random() < 0.5: f = [0, 0, 5, 5, 10, 10, 15, 15, 20, 20, 1, 1, 2, 2]; g = [0] * 14
        else: f = [0] * 6 + [5, 10, 15, 20] + [1, 1, 2, 2]; g = [1, 2, 3, 4, 5, 6] + [0] * 4 + [1, 1, 2, 2]
        fz = [3, 3, 4, 4]; q5 = 25
    gz = [int(rng.integers(7)) if rng.random() < 0.5 else 0 for _ in range(4)]
    if rng.random() < 0.3:    # one residue changed
        i = int(rng.integers(14))
        if rng.random() < 0.5: g[i] = int(rng.integers(7))
        else: f[i] = int(rng.integers(q5))
    mods = [q5, 7] + ([11] if h else [])
    m = q5 * 7 * (11 if h else 1)
    A = [crt([f[i], g[i]] + ([h[i]] if h else []), mods) for i in range(14)]
    Z = [crt([fz[i], gz[i]] + ([int(rng.integers(11))] if h else []), mods) for i in range(4)]
    idx = list(rng.permutation(14)); Y = [A[i] for i in idx[:4]]; C = [A[i] for i in idx[4:]]
    lift = lambda x, c: crt([c, x % m], [3, m])
    return [lift(x, 0) for x in C] + [lift(x, 1) for x in Y] + [lift(x, 2) for x in Z], 3 * m

def build_deep(rng):
    """the 3-tree of the best multiset known, pushed down: B splits at level 1, the class of ten at level 2, 3 or 4 into (6,2,2),
    its six one level deeper into (2,2,2); the classes of four constant or pairs; residues modulo 5 and 7 by structures"""
    p3 = int(rng.choice([81, 243])); shift = int(rng.integers(0, 3 if p3 == 243 else 2))   # the class of ten is constant for shift further levels
    mods = [p3] + list(rng.choice(np.array([[5], [5, 7], [5]], dtype=object), 1)[0])
    d1 = [0] * 6 + [1] * 2 + [2] * 2; d2 = [0, 0, 1, 1, 2, 2] + [0] * 4
    tc = [(3 ** (1 + shift)) * a + (3 ** (2 + shift)) * b for a, b in zip(d1, d2)]
    if rng.random() < 0.3: tc = [x + (3 ** (1 + shift)) * int(rng.integers(3)) * (i >= 6) for i, x in enumerate(tc)]
    def four():
        u = rng.random()
        if u < 0.6: return [0] * 4
        h = [3 * int(rng.integers(p3 // 3)) for _ in range(2)]; return [h[0], h[0], h[1], h[1]]
    r3 = [x % p3 for x in tc] + [(1 + x) % p3 for x in four()] + [(2 + x) % p3 for x in four()]
    res = [r3]
    for q in mods[1:]:
        if q == 5:
            s = struct5(rng)
            if all(x % 2 == 0 for x in s) and rng.random() < 0.8:
                half = deal(rng, [x // 2 for x in s], 9); r5 = [half[i // 2] for i in range(18)]
            else: r5 = deal(rng, s, 18)
            if rng.random() < 0.5:
                c = int(rng.integers(5)); r5[10:14] = [c] * 4
                if rng.random() < 0.7: r5[14:18] = [c] * 4
            res.append(r5)
        else:
            s = struct7(rng)
            if all(x % 2 == 0 for x in s) and rng.random() < 0.8:
                half = deal(rng, [x // 2 for x in s], 9); r7 = [half[i // 2] for i in range(18)]
            else: r7 = deal(rng, s, 18)
            res.append(r7)
    n = 1
    for m in mods: n *= m
    return [crt([r[i] for r in res], mods) for i in range(18)], n
NAMED4 = [(105, [12, 13, 20, 20, 24, 24, 33, 42, 42, 55, 57, 58, 78, 81, 81, 86, 86, 100], (4, 4, 4, 4, 2), 34, 544),
          (735, [6, 100, 100, 101, 102, 147, 153, 246, 249, 294, 296, 393, 395, 590, 640, 640, 642, 642], (6, 4, 4, 2, 2), 66, 512),
          (315, [9, 15, 15, 21, 21, 45, 81, 105, 105, 108, 117, 153, 180, 207, 246, 246, 261, 279], (6, 6, 2, 2, 2), 74, 482),
          (1365, [50, 50, 85, 85, 213, 396, 520, 520, 549, 795, 810, 987, 1083, 1176, 1182, 1220, 1220, 1329], (10, 2, 2, 2, 2), 140, None)]
NAMED = [(2835, [66, 66, 443, 443, 928, 928, 1170, 1170, 1272, 1272, 1560, 1560, 1738, 1738, 2184, 2184, 2468, 2468]),
         (405, [21, 24, 24, 84, 84, 120, 120, 182, 182, 198, 198, 247, 247, 247, 247, 291, 317, 317])]
if __name__ == '__main__':
    seed = int(sys.argv[1]); secs = float(sys.argv[2]); kind = sys.argv[3]
    rng = np.random.default_rng(seed); t0 = time.time(); skipped = 0
    if kind == 'named':
        for n, B in NAMED: print(n, B, {k: v for k, v in check(B, n).items() if k in ('bad', 'out', 'E', 'S', 'III', 'N', 'S&N')})
    elif kind == 'named4':
        for n, B, s4, S4, N4 in NAMED4:
            r = check(B, n); h = heavy(B, n)
            assert r is not None and h is not None and h[1] == s4 and r['S'] == S4 and (N4 is None or r['N'] == N4), (n, B, r, h)
            print('the first referee\'s multiset on Z_%d %s: split %s at level %d, heavy %s at level %d of 5: bad %d, |S\'| %d, |N\'| %d, |S\' u N\'| %d, Bad outside F_0 %d' % (n, B, r['split'], r['j0'], h[1], h[0], r['bad'], r['S'], r['N'], r['S'] + r['N'] - r['S&N'], r['out']))
    else:
        while time.time() - t0 < secs:
            B, n = build_m3(rng) if kind == 'm3' else build_n14(rng) if kind == 'n14' else build_exc(rng) if kind == 'exc' else build_deep(rng) if kind == 'deep' else build_tree(rng)
            if check(B, n) is None: skipped += 1
    report('seed %d, kind %s, %.0f seconds (%d built multisets had another first split and were skipped)' % (seed, kind, time.time() - t0, skipped))
