# Random multisets in the setting M with random structures at 11, 13, 17, 19 (level 1, or level 2 with elements outside
# the full group), against Lemma Z21's bounds, Theorem 1's last two cases and Theorem 2 (referee's own).
# usage: rb_rand.py SEED SECONDS
import sys, time, random
import rb_cnt as C
import rb_build as Bd

seed = int(sys.argv[1])
limit = float(sys.argv[2])
BIAS = 0.85
rng = random.Random(seed)
t0 = time.time()
M = 21
PR = (3, 5, 7, 11, 13, 17, 19)
TOP = {11: 994, 13: 272, 17: 20, 19: 6}
SECOND = {11: 944, 13: 258, 17: 18, 19: 4}
TOPSIZE = {11: 11, 13: 9, 17: 5, 19: 3}


def composition(total, r):
    """r parts >= 2 with the given total, at random"""
    parts = [2] * r
    for _ in range(total - 2 * r):
        parts[rng.randrange(r)] += 1
    return sorted(parts, reverse=True)


def structure(q, S):
    """returns (residues, modulus) for the prime q"""
    seeds = [S[3] | S[5], S[3] | S[7], S[5] | S[7], S[3], S[5], S[7], set()]
    w = [14, 1, 1, 1, 1, 1, 1]
    if rng.random() < BIAS:
        # the top structure with a seed
        sd = rng.choices(seeds, w)[0]
        size = TOPSIZE[q]
        if len(sd) > size:
            sd = set()
        T = list(sd) + rng.sample([i for i in range(M) if i not in sd], size - len(sd))
        blocks = [T] + [[i] for i in range(M) if i not in T]
        return Bd.level1(blocks, q, rng), q
    u = 0
    if 21 - q >= 2 and rng.random() < 0.4:
        u = rng.randrange(2, 21 - q + 1)
    g = M - u
    rmax = min(3, g - q)
    r = rng.randrange(0 if g == q else 1, rmax + 1) if rmax >= 1 else 0
    if g - (q - r) < 2 * r or (r == 0 and g != q):
        r = 0
        u = M - q
        g = q
    sizes = composition(g - (q - r), r) if r else []
    order = []
    sd = rng.choices(seeds, w)[0]
    pool = list(range(M))
    rng.shuffle(pool)
    order = list(sd) + [i for i in pool if i not in sd]
    if rng.random() < 0.3:
        rng.shuffle(order)
    # the first piece gets the seed first; the elements outside come last or are drawn at random
    outside = rng.sample(order[len(sd):], u) if (u and len(order) - len(sd) >= u and rng.random() < 0.6) else order[M - u:] if u else []
    inside = [i for i in order if i not in outside]
    pieces = []
    pos = 0
    for s in sizes:
        pieces.append(inside[pos:pos + s])
        pos += s
    singles = inside[pos:]
    assert len(singles) + len(pieces) == q
    labs = list(range(q))
    rng.shuffle(labs)
    r_ = [None] * M
    lab_of = {}
    for lab, bl in zip(labs, pieces + [[s] for s in singles]):
        for i in bl:
            lab_of[i] = lab
    if u == 0:
        return [lab_of[i] for i in range(M)], q
    c1, c2 = rng.sample(range(q), 2)
    for i in inside:
        r_[i] = c1 + q * lab_of[i]
    # U-pieces
    rest = list(outside)
    rng.shuffle(rest)
    used = set()
    while rest:
        s = min(len(rest), rng.choice([2, 2, 3, 4, 6, len(rest), len(rest)]))
        if len(rest) - s == 1 and rng.random() < 0.8:
            s = len(rest)
        lab = rng.choice([x for x in range(q) if x not in used])
        used.add(lab)
        for i in rest[:s]:
            r_[i] = c2 + q * lab
        rest = rest[s:]
    return r_, q * q


n_all = 0
n_float = 0
n_dis = 0
hits = {q: 0 for q in TOP}
seconds = {q: 0 for q in TOP}
maxZ = {q: 0 for q in TOP}
maxZ_over = {q: 0 for q in TOP}
level2 = 0
n62 = 0
n60 = 0
best_dis = 0
best_over = 0
t2met = {}
fams = {}


def family60(B, n, S, jh):
    """the family of the referee's offer (who has 248460) that the multiset lies in, or None"""
    if jh == (1, 0):
        return 'a'
    if jh == (0, 1):
        return 'b'
    st = {q: C.q_structure(B, q, n) for q in Bd.BIG}
    if any(st[q] is None for q in Bd.BIG):
        return None

    def top(q, size):
        a_, singles, T, U = st[q]
        return (not U) and len(T) == 1 and len(T[0]) == size

    if not (top(11, 11) and top(13, 9)):
        return None
    T11 = st[11][2][0]
    T13 = st[13][2][0]
    S35 = S[3] | S[5]
    if not (S35 <= T11 and S35 <= T13):
        return None
    Y = T11 - S35
    Z = T13 - S35
    j = len(Z & T11)
    a17, s17, Tp17, U17 = st[17]
    a19, s19, Tp19, U19 = st[19]
    if top(19, 3) and not U17 and sorted(len(t) for t in Tp17) == [3, 3]:
        h = len(Tp19[0] & Y)
        return 'c' if (j == 0 and h == 0) else None
    if top(17, 5) and not Tp19 and len(U19) == 1 and len(U19[0]) == 2:
        return 'd' if (j == 0 and not (U19[0] & Y)) else None
    return None


while time.time() - t0 < limit:
    S = {}
    S[3] = set(rng.sample(range(M), 2))
    if rng.random() < 0.95:
        S[5] = set(rng.sample([i for i in range(M) if i not in S[3]], 4))
        S[7] = set(rng.sample([i for i in range(M) if i not in S[3] | S[5]], 6))
    else:
        S[5] = set(rng.sample(range(M), 4))
        S[7] = set(rng.sample(sorted(S[5]), rng.choice([0, 1, 3, 4])) )
        S[7] |= set(rng.sample([i for i in range(M) if i not in S[7]], 6 - len(S[7])))
    res = [Bd.level1(Bd.single_blocks(S[p]), p, rng) for p in (3, 5, 7)]
    mods = [3, 5, 7]
    for q in Bd.BIG:
        r, mo = structure(q, S)
        res.append(r)
        mods.append(mo)
        level2 += mo > q
    B, n = Bd.crt(res, mods)
    a = Bd.analyse(B, n)
    assert a['setting']
    assert {p: set(a['S'][p]) for p in (3, 5, 7)} == S
    dis = a['disjoint']
    assert a['W'] == 246246 + 924 * dis
    assert a['union'] == a['count'] and a['other_outside_union'] == 0
    for q in Bd.BIG:
        assert a['Z'][q] == a['formula'][q], (q, a['Z'][q], a['formula'][q], B, n)
    n_all += 1
    if n_all % 12 == 1:
        assert C.count_float(B, n) == a['count'], ("the two counters differ", B, n)
        n_float += 1
    Zq = a['Z']
    if dis:
        n_dis += 1
        for q in Bd.BIG:
            assert Zq[q] <= TOP[q], ("REFUTATION of Lemma Z21", q, B, n)
            st = C.q_structure(B, q, n)
            top_here = False
            if st is not None:
                aq, singles, T, U = st
                top_here = (not U and len(T) == 1 and len(T[0]) == TOPSIZE[q] and
                            (q >= 17 or (a['S'][3] | a['S'][5]) <= T[0]))
            assert (Zq[q] == TOP[q]) == top_here, ("REFUTATION of Lemma Z21, case of equality", q, B, n)
            if Zq[q] != TOP[q]:
                assert Zq[q] <= SECOND[q], ("REFUTATION of Lemma Z21, second value", q, B, n)
            hits[q] += Zq[q] == TOP[q]
            seconds[q] += Zq[q] == SECOND[q]
            maxZ[q] = max(maxZ[q], Zq[q])
        assert a['count'] <= 248462, ("REFUTATION of Theorem 1", B, n, a['count'])
        jh = Bd.theorem2_data(B, n, a['S'])
        if jh is not None:
            assert a['count'] == 248462 - jh[0] * (jh[0] + 1) - 2 * jh[1], ("REFUTATION of the count formula", B, n)
            t2met[jh] = t2met.get(jh, 0) + 1
        assert (a['count'] == 248462) == (jh == (0, 0)), ("REFUTATION of Theorem 2", B, n)
        n62 += a['count'] == 248462
        n60 += a['count'] == 248460
        if a['count'] == 248460:
            fam = family60(B, n, a['S'], jh)
            assert fam is not None, ("248460 outside the four families of the referee's offer", B, n)
            fams[fam] = fams.get(fam, 0) + 1
        best_dis = max(best_dis, a['count'])
    else:
        assert Zq[11] <= 1020 and Zq[13] <= 278 and Zq[17] <= 20 and Zq[19] <= 6, ("REFUTATION of (Z0)", B, n)
        assert a['count'] <= 247570, ("REFUTATION of the fourth case", B, n)
        for q in Bd.BIG:
            maxZ_over[q] = max(maxZ_over[q], Zq[q])
        best_over = max(best_over, a['count'])
print("seed %d: %d multisets in the setting M (pairwise disjoint %d, not %d); structures of a prime >= 11 at level 2 (elements outside the full group): %d; in every one: |W| by M1, exact |Z_q| = the formula of M2 (c), (d), Bad = W u Z_q (asserted)"
      % (seed, n_all, n_dis, n_all - n_dis, level2))
print("  pairwise disjoint: |Z_q| <= 994, 272, 20, 6; equality exactly at the structure and placement of (Z11), (Z13), (Z17), (Z19); otherwise <= 944, 258, 18, 4; count <= 248462; count == 248462 exactly when (i) to (x); with (i) to (viii) count == 248462 - j(j+1) - 2h (all asserted); top values met %s times, second values %s times; largest |Z_q| %s; (j, h) met %s; count 248462: %d, 248460: %d; largest count %d"
      % (hits, seconds, maxZ, sorted(t2met.items()), n62, n60, best_dis))
print("  not pairwise disjoint: |Z_q| <= 1020, 278, 20, 6 and count <= 247570 (asserted); largest |Z_q| met %s; largest count %d; the floating-point count equals the exact count in %d multisets (every twelfth; asserted); seconds %.0f" % (maxZ_over, best_over, n_float, time.time() - t0))
print("  the multisets with exactly 248460 by family of the referee's offer (a: (j,h) = (1,0); b: (0,1); c: 17 with ((3,3,1^15); 0); d: 19 with ((1^19); 2)): %s; every one lies in one of the four (asserted)" % sorted(fams.items()))
