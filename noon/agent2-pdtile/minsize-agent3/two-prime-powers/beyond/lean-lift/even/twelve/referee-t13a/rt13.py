# Referee's test of Lemmas B, D, E, C (through D = B minus u_2) and Theorems 1, 2 on thirteen elements.
# usage: rt13.py KIND SEED SECONDS
import sys, time, random, itertools, collections
sys.path.insert(0, '/home/agent3/lean/lift-check/even/twelve/referee-t13a')
from rlib import *

KIND, SEED, SECONDS = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
random.seed(SEED)
T0 = time.time()
fails = collections.Counter(); failex = {}
stat = collections.Counter(); mx = collections.defaultdict(int)
hist_total = collections.Counter()

def fail(name, B, n, extra=None):
    fails[name] += 1
    if name not in failex:
        failex[name] = (list(B), n, extra)
        print('FAIL', name, list(B), n, extra, flush=True)

SG = signs(13)
SUMS = SG.sum(axis=1)
IDX = np.arange(1 << 13)
BIT = [((IDX >> t) & 1).astype(bool) for t in range(13)]

def ev_single_sum(singles, others):
    """event: the single elements have one sign v, the others add up to v"""
    so = SG[:, others].sum(axis=1)
    e = np.ones(1 << 13, dtype=bool)
    for s in singles: e &= (SG[:, s] == so)
    return e & (np.abs(so) == 1)

def heavy(B, p):
    """heavy at p: (level, T, S) or None"""
    for i in range(1, vp(N_, p) + 1):
        subs = structure0(B, p, i, (14 - p,) + (1,) * (p - 1))
        if subs: return i, subs[0], [s[0] for s in subs[1:]]
    return None

def check(B, n):
    global N_
    N_ = n
    j0, cls = split3(B, n)
    split = tuple(len(c) for c in cls)
    main = (split == (11, 1, 1))
    if main:   # reorder: class of eleven first, then u1, u2 (their order as it comes, i.e. random)
        order = cls[0] + cls[1] + cls[2]
        if random.random() < .5: order = cls[0] + cls[2] + cls[1]
        B = [B[t] for t in order]
    stat['multisets'] += 1; stat['split ' + str(split)] += 1
    bad = bad_sets(B, n)
    FULL = 1 << 13
    allbad = union(bad.values(), FULL)
    total = int(allbad.sum())
    hist_total[total] += 1
    mx['total'] = max(mx['total'], total)
    if not main: mx['total other split'] = max(mx['total other split'], total)
    if total > 1260:
        print('REFUTATION: more than 1260:', total, B, n, flush=True); fail('thm1', B, n, total)
    if not main and total > 1226: fail('thm1 other split > 1226', B, n, total)
    if bad[1].any(): fail('F0 nonempty', B, n)
    # ---------- Lemma B ----------
    Nset = union([bad[e] for e in bad if e % 3], FULL)
    ld = live_divisors(B, n)
    Nq = {q: union([bad[e] for e, qq in ld if qq == q], FULL) for q in (5, 7, 11, 13)}
    if any(qq > 13 for e, qq in ld): fail('live prime above 13', B, n)
    if not np.array_equal(Nset, Nq[5] | Nq[7] | Nq[11] | Nq[13]): fail('B: N != union N_q', B, n)
    n5, n7, n11, n13 = (int(Nq[q].sum()) for q in (5, 7, 11, 13))
    mx['N'] = max(mx['N'], int(Nset.sum()))
    if Nset.sum() > 330: fail('B: |N| > 330', B, n)
    h5 = heavy(B, 5); h7 = heavy(B, 7)
    if h5:
        stat['heavy5'] += 1
        ev = ev_single_sum(h5[2], h5[1])
        if not (n5 == 252 and np.array_equal(Nq[5], ev) and np.array_equal(Nq[5], bad[5 ** h5[0]])
                and np.all(np.abs(SUMS[Nq[5]]) == 5)): fail('B5 heavy', B, n, n5)
    else:
        mx['N5 not heavy'] = max(mx['N5 not heavy'], n5)
        if n5 > 210: fail('B5 not heavy > 210', B, n, n5)
    if h7:
        stat['heavy7'] += 1
        ev = ev_single_sum(h7[2], h7[1])
        if not (n7 == 70 and np.array_equal(Nq[7], ev) and np.array_equal(Nq[7], bad[7 ** h7[0]])
                and np.all(np.abs(SUMS[Nq[7]]) == 7)): fail('B7 heavy', B, n, n7)
    else:
        mx['N7 not heavy'] = max(mx['N7 not heavy'], n7)
        if n7 > 64: fail('B7 not heavy > 64', B, n, n7)
    s11 = None
    for i in range(1, vp(n, 11) + 1):
        s11 = s11 or structure0(B, 11, i, (3,) + (1,) * 10)
    if s11:
        stat['11 with (3,1..1)'] += 1
        ev = ev_single_sum([s[0] for s in s11[1:]], s11[0])
        if not (n11 == 6 and np.array_equal(Nq[11], ev) and np.all(np.abs(SUMS[Nq[11]]) == 11)): fail('B11 six', B, n, n11)
    else:
        mx['N11 otherwise'] = max(mx['N11 otherwise'], n11)
        if n11 > 4: fail('B11 otherwise > 4', B, n, n11)
    live13 = any(is_live(B, 13, i) for i in range(1, vp(n, 13) + 1))
    if live13:
        stat['13 live'] += 1
        const = np.zeros(FULL, dtype=bool); const[0] = const[FULL - 1] = True
        if not np.array_equal(Nq[13], const): fail('B13 live', B, n, n13)
    elif n13: fail('B13 not live nonempty', B, n, n13)
    if not main: return
    # ---------- Lemma D ----------
    stat['main'] += 1
    u1, u2 = 11, 12
    C = list(range(11))
    p3 = 3 ** j0
    X = union([bad[d] for d in bad if d > 1 and set(factor(d)) == {3}], FULL)
    sC = SG[:, C].sum(axis=1)
    evX = (SG[:, u1] == SG[:, u2]) & (sC == SG[:, u1])
    if not (np.array_equal(X, evX) and int(X.sum()) == 924 and np.array_equal(X, bad[p3])
            and np.all(np.abs(SUMS[X]) == 3)): fail('D3: X', B, n)
    for d in bad:
        j = vp(d, 3)
        if j > j0 and bad[d].any(): fail('D1: bad at multiple of 3^(j0+1)', B, n, d)
        if j < j0 and np.any(bad[d] & ~bad[d // 3 ** j]): fail('D1: j<j0 not bad at e', B, n, d)
    Dm = B[:12]
    es = [e for e in divisors(n) if e % 3]
    badD = bad_sets(Dm, n, es)
    same = (BIT[11] == BIT[12])
    eta = (IDX & 2047) | ((1 - ((IDX >> 11) & 1)) << 11)     # index of eta(eps) among the signings of D
    diff = (B[u1] - B[u2]) % n
    Yraw = np.zeros(FULL, dtype=bool)
    for e in es:
        if p3 * e in bad:
            rhs = same & badD[e][eta] if diff % e == 0 else np.zeros(FULL, dtype=bool)
            stat['D2 pairs'] += 1
            if rhs.any(): stat['D2 pairs nonempty'] += 1
            if not np.array_equal(bad[p3 * e], rhs): fail('D2', B, n, e)
            if e > 1: Yraw |= bad[p3 * e]
    Y = Yraw & ~X
    if not np.array_equal(allbad, X | Nset | Y): fail('D3: Bad != X u N u Y', B, n)
    # the map onto
    F0D = badD[1]
    NpD = union([badD[e] for e in es], 1 << 12) & ~F0D
    target = union([badD[e] for e in es if e > 1 and diff % e == 0], 1 << 12) & NpD
    img = np.zeros(1 << 12, dtype=bool); img[eta[Y]] = True
    if not (np.array_equal(img, target) and int(img.sum()) == int(Y.sum()) and np.all(same[Y])): fail('D3: map onto', B, n)
    ldD = live_divisors(Dm, n)
    NqD = {q: union([badD[e] for e, qq in ldD if qq == q], 1 << 12) for q in (5, 7, 11, 13)}
    Yq = {}
    for q in (5, 7, 11, 13):
        tq = union([badD[e] for e, qq in ldD if qq == q and diff % e == 0], 1 << 12)
        Yq[q] = Y & tq[eta]
    if not np.array_equal(Y, Yq[5] | Yq[7]): fail('D: Y != Y5 u Y7', B, n)
    # ---------- Lemma C on D ----------
    if np.any(NpD & ~(NqD[5] | NqD[7])): fail('C: N-prime not in N5 u N7', B, n)
    if NqD[11].any() or NqD[13].any(): fail('C: N11(D) nonempty', B, n)
    if NqD[7].sum() > 6: fail('C: |N7(D)| > 6', B, n, int(NqD[7].sum()))
    if (NqD[5] & ~F0D).sum() > 8: fail('C: |N5(D) minus F0| > 8', B, n)
    # ---------- Lemma E ----------
    y5, y7, y = int(Yq[5].sum()), int(Yq[7].sum()), int(Y.sum())
    if y: stat['Y nonempty'] += 1
    stat['Y5=%d' % y5] += 1; stat['Y7=%d' % y7] += 1
    if n5 + y5 > 252: fail('E5 sum > 252', B, n)
    if h5 and y5: fail('E5 heavy: Y5 nonempty', B, n)
    if not h5:
        mx['N5+Y5 not heavy'] = max(mx['N5+Y5 not heavy'], n5 + y5)
        if n5 + y5 > 218: fail('E5 not heavy > 218', B, n)
    if n7 + y7 > 76: fail('E7 sum > 76', B, n)
    if not h7:
        mx['N7+Y7 not heavy'] = max(mx['N7+Y7 not heavy'], n7 + y7)
        if n7 + y7 > 70: fail('E7 not heavy > 70', B, n)
    cond4 = False
    if h7:
        l, T7, S7 = h7
        inT = (u1 in T7) and (u2 in T7)
        stat['heavy7 main, u1 %s u2 %s' % ('T' if u1 in T7 else 'S', 'T' if u2 in T7 else 'S')] += 1
        if not inT and y7: fail('E7: Y7 nonempty though u1,u2 not both in T7', B, n)
        if u2 in T7:
            for b0 in (S7[0], S7[-1]):    # the statement must not depend on the choice of b_0 when it holds
                Apos = [t for t in T7 if t != u2] + [b0]
                A = [B[t] for t in Apos]
                c4 = False
                for k in range(1, vp(n, 5) + 1):
                    if structure0(A, 5, k, (3, 1, 1, 1, 1)):
                        if len({B[t] % 5 ** k for t in S7}) == 1 and (B[u1] - B[u2]) % 5 ** k == 0 and inT:
                            c4 = True
                if b0 == S7[0]: cond4 = c4
                if c4 != (y7 == 6): fail('E7: |Y7|=6 iff four conditions', B, n, (y7, c4, b0))
        else:
            if y7 == 6: fail('E7: 6 though u2 not in T7', B, n)
        if y7 not in (0, 4, 6): fail('E7: |Y7| not 0, 4, 6', B, n, y7)
        if cond4: stat['four conditions'] += 1
        if h5 and y7 not in (0, 6): fail('REFEREE extra: heavy at 5 and 7 but |Y7| not in {0,6}', B, n, y7)
    # ---------- Theorem 2 ----------
    c_i = True; c_ii = bool(h5); c_iii = bool(h7); c_iv = bool(s11); c_v = live13
    c_vi = False
    if h5 and h7:
        sets = [set([u1, u2]), set(h5[2]), set(h7[2])]
        c_vi = not (sets[0] & sets[1] or sets[0] & sets[2] or sets[1] & sets[2])
    allsix = c_ii and c_iii and c_iv and c_v and c_vi
    if allsix: stat['(i)-(vi)'] += 1
    if total == 1260: stat['exactly 1260'] += 1
    if (total == 1260) != allsix: fail('Theorem 2 iff', B, n, total)
    if not allsix:
        mx['total main without (i)-(vi)'] = max(mx['total main without (i)-(vi)'], total)
        if total > 1258: fail('Theorem 2: other > 1258', B, n, total)
    if allsix:
        # the description of the bad signings
        six = allbad & ~(X | Nq[5] | Nq[7] | Nq[11] | Nq[13])
        ok = int(six.sum()) == 6 and sorted(int(abs(s)) for s in SUMS[six]) == [1, 1, 5, 5, 9, 9]
        i5, l7 = h5[0], h7[0]
        ok = ok and np.array_equal(six & bad[p3 * 5 ** i5 * 7 ** l7], six)
        if not ok: fail('Theorem 2: description of the six', B, n)
        if n % 15015: fail('Theorem 2: 15015 does not divide n', B, n)
    if c_ii and c_iii and c_iv and c_v and not c_vi:
        stat['(i)-(v) not (vi)'] += 1
        hist_total['(i)-(v) not (vi): %d' % total] += 1
        if total != 1254: fail('REFEREE extra: (i)-(v) without (vi) is not exactly 1254', B, n, total)
    if c_ii and c_iii:
        stat['(i),(ii),(iii)'] += 1
        if total != 1246 + n11 + n13 + (6 if c_vi else 0) or n11 not in (0, 4, 6) or n13 not in (0, 2):
            fail('REFEREE extra: under (i),(ii),(iii) the count is not 1246 + |N11| + |N13| + 6[(vi)]', B, n, (total, n11, n13, c_vi))
    if total == 1258:
        stat['exactly 1258'] += 1
        if not (c_ii and c_iii and c_vi and n11 + n13 == 6): fail('REFEREE extra: 1258 outside the list', B, n, (n11, n13))
    if total == 1256: stat['exactly 1256 (my first guess that this never happens was wrong: 1246 + 4 + 6)'] += 1
    # ---------- second look: Proposition 3 and Corollary 4 as they stand in the revised text ----------
    c11 = False      # some level i of 11 has structure ((1,...,1); 2) and its two outside elements are congruent modulo 11^i
    c11any = False
    for i11 in range(1, vp(n, 11) + 1):
        for s_, R_, subs_ in full_groups(B, 11, i11):
            if s_ == (1,) * 11 and R_ == 2:
                c11any = True
                inside = set(t for sub in subs_ for t in sub)
                outs = [t for t in range(13) if t not in inside]
                if (B[outs[0]] - B[outs[1]]) % 11 ** i11 == 0: c11 = True
    if c11any: stat['P3: ((1..1);2) at 11'] += 1
    if not h5:
        stat['P3 (a) cases'] += 1; mx['P3 (a) largest'] = max(mx['P3 (a) largest'], total)
        if total > 1226: fail('Proposition 3 (a)', B, n, total)
    if not h7:
        stat['P3 (b) cases'] += 1; mx['P3 (b) largest'] = max(mx['P3 (b) largest'], total)
        if total > 1254: fail('Proposition 3 (b)', B, n, total)
    if h5 and h7:
        stat['P3 (c) cases'] += 1
        if c_vi: stat['P3 (c) cases with (vi)'] += 1
        e11 = 6 if c_iv else 4 if c11 else 0
        if n11 != e11: fail('Proposition 3 (c): |N_11|', B, n, (n11, e11))
        if n11 == 4: stat['P3 (c): |N_11| = 4'] += 1
        if n13 != (2 if c_v else 0): fail('Proposition 3 (c): |N_13|', B, n, n13)
        if y5 != 0 or y7 != (6 if c_vi else 0): fail('Proposition 3 (c): Y_5 empty, Y_7 six or empty', B, n, (y5, y7, c_vi))
        if total != 1246 + e11 + (2 if c_v else 0) + (6 if c_vi else 0): fail('Proposition 3 (c): the count', B, n, total)
        if e11 == 4 and n % 121: fail('Proposition 3 (c): 121 does not divide n', B, n)
        hist_total['P3 (c) count %d' % total] += 1
        if total not in (1246, 1248, 1250, 1252, 1254, 1256, 1258, 1260): fail('Corollary 4: the eight values', B, n, total)
    is1258 = bool(h5 and h7 and c_vi and ((c_iv and not c_v) or (c_v and c11)))
    if is1258: stat['Cor 4: first kind' if c_iv else 'Cor 4: second kind'] += 1
    if (total == 1258) != is1258: fail('Corollary 4: exactly 1258 iff', B, n, total)
    if total > 1254 and not (h5 and h7 and c_vi): fail('Corollary 4: more than 1254 only with (ii), (iii), (vi)', B, n, total)
    if c_ii and c_iii and c_vi and not (c_iv and c_v):
        hist_total['(ii),(iii),(vi), n11=%d n13=%d: %d' % (n11, n13, total)] += 1

# ---------------- generators ----------------
def rand_tree(m, p, a, style):
    """residues modulo p^a for m elements, tree-shaped"""
    if style == 'unif': return [random.randrange(p ** a) for _ in range(m)]
    res = [0] * m
    groups = [list(range(m))]
    for lev in range(a):
        ng = []
        for g in groups:
            if len(g) == 1 or random.random() < (0.35 if lev < a - 1 else 0.05):
                r = random.randrange(p)
                for t in g: res[t] += r * p ** lev
                ng.append(g); continue
            k = random.choice([1, 2, 2, 3, 3, 4, 5, 6, 8, 10])       # number of elements put aside
            k = min(k, len(g) - 1, p - 1) if style == 'heavy' or random.random() < .6 else None
            digs = random.sample(range(p), p)
            if k is not None:
                gg = g[:]; random.shuffle(gg)
                parts = {digs[0]: gg[k:]}
                if random.random() < .7:
                    for x, t in enumerate(gg[:k]): parts.setdefault(digs[1 + x], []).append(t)
                else:
                    for t in gg[:k]: parts.setdefault(random.choice(digs[1:]), []).append(t)
            else:
                parts = {}
                for t in g: parts.setdefault(random.choice(digs), []).append(t)
            for dg, part in parts.items():
                for t in part: res[t] += dg * p ** lev
                ng.append(part)
        groups = ng
    return res

def heavy_res(m, p, a, level, singles, deeper='rand'):
    """heavy at p at the given level with the given positions as single elements; below the level at random"""
    res = [0] * m
    base = random.randrange(p ** (level - 1))
    digs = random.sample(range(p), p)
    for t in range(m): res[t] = base + digs[0] * p ** (level - 1)
    for x, t in enumerate(singles): res[t] = base + digs[1 + x] * p ** (level - 1)
    if a > level:
        sub = rand_tree(m, p, a - level, random.choice(['heavy', 'tree', 'unif']))
        for t in range(m): res[t] += sub[t] * p ** level
    return res

def split_res(a, level):
    """3-split (11,1,1) at the given level; positions 11 and 12 are the single elements (shuffled later)"""
    base = random.randrange(3 ** (level - 1))
    digs = random.sample(range(3), 3)
    res = [base + digs[0] * 3 ** (level - 1)] * 11 + [base + digs[1] * 3 ** (level - 1), base + digs[2] * 3 ** (level - 1)]
    if a > level:
        res = [r + random.randrange(3 ** (a - level)) * 3 ** level for r in res]
    return res

def build(n, resfun):
    f = factor(n); mods = [p ** a for p, a in f.items()]
    cols = [resfun(p, a) for p, a in f.items()]
    B = [crt([c[t] for c in cols], mods) for t in range(13)]
    perm = list(range(13)); random.shuffle(perm)
    return [B[t] for t in perm]

def gen_venn():
    """the single elements of 3, 5, 7 in every relative position (u1, u2 distinguished)"""
    pats = []
    for a5 in itertools.product((0, 1), repeat=2):
        for a7 in itertools.product((0, 1), repeat=2):
            r5 = 4 - sum(a5); r7 = 6 - sum(a7)
            for c in range(0, min(r5, r7) + 1):
                a, b = r5 - c, r7 - c
                if a + b + c <= 11:
                    S5 = [11 + x for x in range(2) if a5[x]] + list(range(0, a)) + list(range(a, a + c))
                    S7 = [11 + x for x in range(2) if a7[x]] + list(range(a, a + c)) + list(range(a + c, a + c + b))
                    pats.append((S5, S7))
    print('venn patterns:', len(pats), flush=True)
    moduli = [105, 15015, 105, 15015, 525, 315, 735, 1155, 1365, 15015, 1575, 3675, 2205, 75075, 45045, 105105]
    rnd = 0
    while True:
        for S5, S7 in pats:
            n = moduli[rnd % len(moduli)] if rnd < len(moduli) else random.choice(moduli)
            f = factor(n)
            lev = {p: random.randint(1, f[p]) for p in f}
            mode = random.random()
            def rf(p, a):
                if p == 3: return split_res(a, lev[3])
                if p == 5: return heavy_res(13, 5, a, lev[5], S5)
                if p == 7: return heavy_res(13, 7, a, lev[7], S7)
                if p == 11:
                    if mode < .7:
                        tr = random.sample(range(13), 3); sing = [t for t in range(13) if t not in tr]
                        return heavy_res(13, 11, a, 1, sing)
                    if mode < .85:   # (1,...,1) and two outside elements congruent: only if 11^2 | n, else random
                        return rand_tree(13, 11, a, 'heavy')
                    return rand_tree(13, 11, a, 'tree')
                if p == 13:
                    if random.random() < .75: return random.sample(range(13), 13)
                    return rand_tree(13, 13, a, 'heavy')
            f2 = [p ** a for p, a in f.items()]
            cols = [rf(p, a) for p, a in f.items()]
            B = [crt([c[t] for c in cols], f2) for t in range(13)]
            yield B, n
        rnd += 1

def gen_e7():
    """heavy at 7 with u1, u2 in T7 on Z_105 (and Z_525): the residues modulo 5 (25) of the thirteen elements gone through:
    u1 -> 0, u2 -> 0 or 1 (after scaling), every multiset of residues on the five other elements of T7 and on S7 (Z_105: all)."""
    n = 105
    S7 = list(range(5, 11)); T7o = list(range(0, 5))
    r7 = [0] * 13
    for x, t in enumerate(S7): r7[t] = 1 + x
    r3 = [0] * 11 + [1, 2]
    for ru2 in (0, 1):
        for mT in itertools.combinations_with_replacement(range(5), 5):
            for mS in itertools.combinations_with_replacement(range(5), 6):
                r5 = list(mT) + list(mS) + [0, ru2]
                yield [crt([r3[t], r5[t], r7[t]], [3, 5, 7]) for t in range(13)], n

def gen_e7b():
    """as gen_e7 but random, with prime powers: n = 525 (5^2) and 735, 315, 3675; heavy at 7, u's mostly in T7,
    the seven elements A' often with (3,1,1,1,1) or (1,1,1,1,1)+2 at level 1 or 2 of 5"""
    while True:
        n = random.choice([525, 525, 525, 2625, 3675, 1575, 5775, 6825, 75075])
        f = factor(n)
        S7 = list(range(5, 11))
        if random.random() < .15: S7 = random.sample(range(13), 6)
        l7 = random.randint(1, f[7])
        a5 = f[5]
        def rf(p, a):
            if p == 3: return split_res(a, random.randint(1, a))
            if p == 7: return heavy_res(13, 7, a, l7, S7)
            if p == 5:
                # build A' = {0,1,2,3,4 (T7 without u2... positions 0..4), 11 (u1), b0=5}
                k = random.randint(1, a)
                base = random.randrange(5 ** (k - 1)); digs = random.sample(range(5), 5)
                res = [0] * 13
                kind = random.random()
                Ap = [0, 1, 2, 3, 4, 11, 5]; random.shuffle(Ap)
                if kind < .6:      # (3,1,1,1,1) for A' at level k
                    for x, t in enumerate(Ap): res[t] = base + digs[max(0, x - 2)] * 5 ** (k - 1)
                else:              # (1,1,1,1,1) and two more in another group, congruent (needs k >= 2)
                    if k == 1:
                        for x, t in enumerate(Ap): res[t] = digs[min(x, 4)]
                    else:
                        b2 = (base + 5 ** (k - 2) * random.randint(1, 4)) % 5 ** (k - 1)
                        for x, t in enumerate(Ap[:5]): res[t] = base + digs[x] * 5 ** (k - 1)
                        for t in Ap[5:]: res[t] = b2 + digs[0] * 5 ** (k - 1)
                # S7 like b0, u2 like u1, with some noise
                for t in S7:
                    if t != 5: res[t] = res[5]
                res[12] = res[11]
                for t in range(13):
                    if random.random() < .04: res[t] = random.randrange(5 ** k)
                if a > k:
                    for t in range(13): res[t] += random.randrange(5 ** (a - k)) * 5 ** k if random.random() < .5 else 0
                return res
            if p == 11:
                tr = random.sample(range(13), 3)
                return heavy_res(13, 11, a, 1, [t for t in range(13) if t not in tr]) if random.random() < .7 else rand_tree(13, 11, a, 'heavy')
            if p == 13: return random.sample(range(13), 13) if random.random() < .7 else rand_tree(13, 13, a, 'heavy')
        mods = [p ** a for p, a in f.items()]
        cols = [rf(p, a) for p, a in f.items()]
        yield [crt([c[t] for c in cols], mods) for t in range(13)], n

def gen_tree():
    moduli = [105, 315, 525, 735, 1155, 1365, 1575, 2205, 3675, 4725, 5005 * 3, 3465, 5775, 8085, 11025, 945, 2835, 385 * 3, 15015, 45045, 75075]
    while True:
        n = random.choice(moduli); f = factor(n)
        force = random.random() < .75
        def rf(p, a):
            if p == 3 and force: return split_res(a, random.randint(1, a))
            return rand_tree(13, p, a, random.choice(['heavy', 'heavy', 'tree', 'unif']))
        mods = [p ** a for p, a in f.items()]
        cols = [rf(p, a) for p, a in f.items()]
        yield [crt([c[t] for c in cols], mods) for t in range(13)], n

def gen_one():
    """heavy structure at ONE prime only (or none), the other primes spread, split (11,1,1)"""
    moduli = [105, 525, 735, 1155, 1365, 15015, 3675, 5775]
    while True:
        n = random.choice(moduli); f = factor(n)
        hp = random.choice([5, 7, 0])
        def rf(p, a):
            if p == 3: return split_res(a, random.randint(1, a))
            if p == hp: return heavy_res(13, p, a, random.randint(1, a), random.sample(range(13), p - 1))
            return rand_tree(13, p, a, random.choice(['tree', 'unif', 'heavy']))
        mods = [p ** a for p, a in f.items()]
        cols = [rf(p, a) for p, a in f.items()]
        yield [crt([c[t] for c in cols], mods) for t in range(13)], n

def eq_cols(n):
    """columns of residues (one per prime power) of a multiset with (i) to (vi): u1, u2 = 11, 12"""
    f = factor(n)
    rest = random.sample(range(11), 11)
    S5, S7 = rest[:4], rest[4:10]
    tr = random.sample(range(13), 3)
    cols = {}
    for p, a in f.items():
        if p == 3: cols[p] = split_res(a, random.randint(1, a))
        elif p == 5: cols[p] = heavy_res(13, 5, a, random.randint(1, a), S5)
        elif p == 7: cols[p] = heavy_res(13, 7, a, random.randint(1, a), S7)
        elif p == 11: cols[p] = heavy_res(13, 11, a, random.randint(1, a), [t for t in range(13) if t not in tr])
        elif p == 13:
            lv = random.randint(1, a); base = random.randrange(13 ** (lv - 1)); dg = random.sample(range(13), 13)
            cols[p] = [base + dg[t] * 13 ** (lv - 1) + (random.randrange(13 ** (a - lv)) * 13 ** lv if a > lv else 0) for t in range(13)]
    return f, cols

def mutate(f, cols):
    p = random.choice([3, 5, 5, 5, 7, 7, 7, 11, 13] if 11 in f else [3, 5, 5, 7, 7])
    t = random.randrange(13)
    r = random.random()
    if r < .6: cols[p][t] = cols[p][random.randrange(13)]
    elif r < .8: cols[p][t] = random.randrange(p ** f[p])
    else:   # exchange two elements' residues at this prime
        t2 = random.randrange(13); cols[p][t], cols[p][t2] = cols[p][t2], cols[p][t]

def gen_near():
    """multisets with (i) to (vi) on multiples of 15015, then 0 to 3 random changes of one residue at one prime"""
    moduli = [15015] * 8 + [45045, 75075, 105105, 165165, 195195, 225225]
    while True:
        n = random.choice(moduli)
        f, cols = eq_cols(n)
        for _ in range(random.choice([0, 1, 1, 1, 2, 2, 3])): mutate(f, cols)
        mods = [p ** a for p, a in f.items()]
        yield [crt([cols[p][t] for p in f], mods) for t in range(13)], n

def gen_eleven():
    """the structures of 11 and 13 that need a square: ((1,...,1); 2) at level 2 of 11 with the two outside elements
    congruent or not; random trees at 11^2 and 13^2; split (11,1,1), 5 and 7 heavy or tree-shaped"""
    moduli = [363, 1815, 2541, 12705, 4719, 507, 2535, 3549, 17745]
    while True:
        n = random.choice(moduli); f = factor(n)
        def rf(p, a):
            if p == 3: return split_res(a, 1)
            if p == 11 and a == 2 and random.random() < .7:
                dg = random.sample(range(11), 11); base = random.randrange(11); b2 = (base + random.randint(1, 10)) % 11
                res = [base + 11 * dg[x] for x in range(11)]
                o = random.randrange(11)
                res += [b2 + 11 * o, b2 + 11 * (o if random.random() < .7 else random.randrange(11))]
                random.shuffle(res); return res
            if p in (5, 7) and random.random() < .6: return heavy_res(13, p, a, 1, random.sample(range(13), p - 1))
            return rand_tree(13, p, a, random.choice(['heavy', 'tree']))
        mods = [p ** a for p, a in f.items()]
        cols = [rf(p, a) for p, a in f.items()]
        B = [crt([c[t] for c in cols], mods) for t in range(13)]
        # put the (11,1,1) split on two random elements
        yield B, n

def gen_e1258():
    """(i), (ii), (iii), (vi) on Z_165165 with the level 2 of 11 laid as ((1,...,1); 2): the two outside elements congruent
    modulo 121 (seven times in ten) or not; 13 live or not; sometimes one residue changed"""
    n = 165165
    while True:
        f, cols = eq_cols(n)
        dg = random.sample(range(11), 11); base = random.randrange(11); b2 = (base + random.randint(1, 10)) % 11
        res = [base + 11 * dg[x] for x in range(11)]
        o = random.randrange(11)
        res += [b2 + 11 * o, b2 + 11 * (o if random.random() < .7 else random.randrange(11))]
        random.shuffle(res); cols[11] = res
        if random.random() < .3: cols[13] = rand_tree(13, 13, 1, 'heavy')
        if random.random() < .2: mutate(f, cols)
        mods = [p ** a for p, a in f.items()]
        yield [crt([cols[p][t] for p in f], mods) for t in range(13)], n

def gen_nothree():
    """Lemma B alone, on moduli prime to 3 (3-split (13)) and on moduli where the 3-tree is random: structures at 5, 7, 11, 13
    heavy, tree-shaped or uniform; squares of 5, 7, 11, 13 among the moduli"""
    moduli = [35, 175, 245, 1225, 385, 5005, 455, 875, 6125, 2695, 4235, 5915, 65065, 105, 315, 525, 735, 3675, 1155, 15015, 2205, 55, 65, 77, 91, 143, 1001, 605, 845, 847, 1183]
    while True:
        n = random.choice(moduli); f = factor(n)
        def rf(p, a):
            if p == 3: return [random.randrange(3 ** a) for _ in range(13)] if random.random() < .5 else rand_tree(13, 3, a, 'tree')
            r = random.random()
            if r < .3 and p <= 13: return heavy_res(13, p, a, random.randint(1, a), random.sample(range(13), p - 1))
            if r < .45 and p == 7 and a >= 2:     # ((1,...,1); 6) at level 2 of 7, the six others in one or two subclasses
                dg = random.sample(range(7), 7); base = random.randrange(7); b2 = (base + random.randint(1, 6)) % 7
                res = [base + 7 * dg[x] for x in range(7)]
                o = random.sample(range(7), 2)
                res += [b2 + 7 * random.choice(o[:random.choice([1, 1, 2])]) for _ in range(6)]
                random.shuffle(res); return [x + (random.randrange(7 ** (a - 2)) * 49 if a > 2 else 0) for x in res]
            return rand_tree(13, p, a, random.choice(['heavy', 'heavy', 'tree', 'unif']))
        mods = [p ** a for p, a in f.items()]
        cols = [rf(p, a) for p, a in f.items()]
        yield [crt([c[t] for c in cols], mods) for t in range(13)], n

def gen_p3():
    """second look, for Proposition 3 and Corollary 4: (i), (ii), (iii) built in at random levels; the single elements of 3, 5, 7
    apart or one of them moved; at 11: (3,1,...,1) at a random level, or (where 121 | n) eleven classes at level 2 and two
    outside elements, congruent modulo 121 or not, or a tree; at 13: thirteen classes at a random level, or a tree"""
    moduli = [15015, 165165, 165165, 12705, 12705, 195195, 45045, 75075, 105105, 63525, 88935, 2145 * 77, 1155, 1365]
    while True:
        n = random.choice(moduli); f, cols = eq_cols(n)
        r = random.random()
        if 11 in f:
            if f[11] == 2 and r < .5:
                dg = random.sample(range(11), 11); base = random.randrange(11); b2 = (base + random.randint(1, 10)) % 11
                res = [base + 11 * dg[x] for x in range(11)]
                o = random.randrange(11)
                res += [b2 + 11 * o, b2 + 11 * (o if random.random() < .7 else random.randrange(11))]
                random.shuffle(res); cols[11] = res
            elif r > .85: cols[11] = rand_tree(13, 11, f[11], 'heavy')
        if 13 in f and random.random() < .4: cols[13] = rand_tree(13, 13, f[13], 'heavy')
        k = random.choice([0, 0, 0, 1, 1, 2])
        for _ in range(k):       # move one single element of 3, 5 or 7 onto another's place (breaks (vi) or a heavy structure)
            p = random.choice([3, 5, 7]); t, t2 = random.sample(range(13), 2)
            if random.random() < .7: cols[p][t], cols[p][t2] = cols[p][t2], cols[p][t]
            else: cols[p][t] = cols[p][t2]
        mods = [p ** a for p, a in f.items()]
        yield [crt([cols[p][t] for p in f], mods) for t in range(13)], n

gens = {'p3': gen_p3, 'nothree': gen_nothree, 'e1258': gen_e1258, 'venn': gen_venn, 'e7': gen_e7, 'e7b': gen_e7b, 'tree': gen_tree, 'one': gen_one, 'near': gen_near, 'eleven': gen_eleven}
bymod = collections.Counter()
for B, n in gens[KIND]():
    if time.time() - T0 > SECONDS: stat['stopped by the clock'] = 1; break
    check(B, n); bymod[n] += 1
print('kind', KIND, 'seed', SEED, 'seconds', round(time.time() - T0, 1))
print('by modulus:', dict(sorted(bymod.items())))
print('stat:', dict(sorted(stat.items())))
print('largest:', dict(sorted(mx.items())))
print('totals (count of bad signings: multisets):', dict(sorted((str(k), v) for k, v in hist_total.items() if isinstance(k, str) or k >= 1240)))
print('FAILURES:', dict(fails))
for k, v in failex.items(): print('first failure of', k, ':', v)
