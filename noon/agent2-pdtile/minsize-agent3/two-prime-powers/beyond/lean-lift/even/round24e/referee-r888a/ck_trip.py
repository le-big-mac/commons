# Referee's tests of Statement C, Lemma III888 and Remark L of R888 with an exact counter of its own (refcyc.py),
# from the definitions: every divisor of the modulus, all 16777216 signings (three parts of eight met in the middle).
# usage: ck_trip.py SECONDS SEED   (SECONDS for the drawn triples of classes of part C)
import sys, time, itertools
import numpy as np
import refcyc as rc

SECS = float(sys.argv[1]); SEED = int(sys.argv[2])
rng = np.random.default_rng(SEED)
t0 = time.time()
Z, OB, ZB = 70, 8, 24

def factor(n):
    out = []; p = 3
    while n > 1:
        a = 0
        while n % p == 0:
            n //= p; a += 1
        if a:
            out.append((p, a))
        p += 2
    return out

def class_profile(Rc, primes):
    # eight elements: for every divisor d > 1 the set of bad signings ; returns list of (v3, d, bool256)
    j3 = [p for p, a in primes].index(3)
    out = []
    for ks in rc.divisors(primes):
        out.append((ks[j3], rc.dval(primes, ks), rc.bad8(Rc, primes, ks)))
    return out

def split_level(vals3, a):
    for j in range(1, a + 1):
        if len(set(int(x) % 3 ** j for x in vals3)) > 1:
            return j
    return None

def triples_and_F(Rcs, primes, check_L8=True):
    # Rcs: three residue arrays (8, len(primes)).  Returns (number of triples, F, info)
    j3 = [p for p, a in primes].index(3); a3 = primes[j3][1]
    sum0 = rc.SUM8 == 0
    profs = [class_profile(Rc, primes) for Rc in Rcs]
    nd = len(profs[0])
    # mask of divisors (d = 1 is bit nd: bad at 1 means sum 0)
    masks = []
    for t in range(3):
        m = np.zeros(256, dtype=object)
        for i, (v, d, b) in enumerate(profs[t]):
            for h in np.nonzero(b)[0]:
                m[h] |= (1 << i)
        for h in np.nonzero(sum0)[0]:
            m[h] |= (1 << nd)
        masks.append(m)
    groups = []
    for t in range(3):
        g = {}
        for h in range(256):
            if masks[t][h]:
                key = (masks[t][h], bool(sum0[h]))
                g[key] = g.get(key, 0) + 1
        groups.append(g)
    trip = 0
    for (m1, z1), c1 in groups[0].items():
        for (m2, z2), c2 in groups[1].items():
            m12 = m1 & m2
            if not m12:
                continue
            for (m3, z3), c3 in groups[2].items():
                if (m12 & m3) and not (z1 and z2 and z3):
                    trip += c1 * c2 * c3
    # levels of the signings of O, and the clauses of Lemma L8 that the proof uses
    o = [dict() for _ in range(3)]; zcount = [dict() for _ in range(3)]; mlev = [None] * 3
    for t in range(3):
        jC = split_level(Rcs[t][:, j3], a3)
        badany = np.zeros(256, dtype=bool)
        for v, d, b in profs[t]:
            badany |= b
        O = badany & ~sum0
        for h in np.nonzero(O)[0]:
            lev = set(v for v, d, b in profs[t] if b[h])
            if check_L8:
                assert len(lev) == 1, ('a signing of O with two exponents', Rcs[t].tolist(), primes)
                assert jC is not None and min(lev) >= jC
            for v in lev:
                o[t][v] = o[t].get(v, 0) + 1
        if check_L8:
            assert int(O.sum()) <= 8
            assert len(o[t]) <= 2
        if o[t]:
            mlev[t] = min(o[t])
            z_from = np.zeros(256, dtype=bool)
            for v, d, b in profs[t]:
                if v >= mlev[t]:
                    z_from |= b
            if check_L8:
                assert int((z_from & sum0).sum()) <= 24, ('more than 24 of sum 0 from the least level on', Rcs[t].tolist())
    levels = sorted(set(v for t in range(3) for v in o[t]))
    F = 0
    for v in levels:
        A = 1; Bz = 1
        for t in range(3):
            zeta = Z if (mlev[t] is None or v < mlev[t]) else ZB
            A *= o[t].get(v, 0) + zeta; Bz *= zeta
        F += A - Bz
    return trip, F, dict(levels=levels, o=o, profs=profs)

def analyse24(n, elems, name, expect=None):
    primes = factor(n)
    j3 = [p for p, a in primes].index(3); a3 = primes[j3][1]
    j0 = split_level([b % 3 ** a3 for b in elems], a3)
    cls = {}
    for b in elems:
        cls.setdefault(b % 3 ** j0, []).append(b)
    assert len(cls) == 3 and all(len(v) == 8 for v in cls.values()), 'not the row (8,8,8)'
    order = [b for c in sorted(cls) for b in sorted(cls[c])]
    R = rc.residues(order, primes)
    s1 = rc.SUM8.astype(np.int16)
    cs12_1 = np.tile(s1, 256); cs12_2 = np.repeat(s1, 256)          # index h1 + 256*h2
    tot = cs12_1[:, None] + cs12_2[:, None] + s1[None, :]
    F0 = tot == 0
    equal3 = (cs12_1 == cs12_2)[:, None] & (cs12_1[:, None] == s1[None, :])
    assert int(F0.sum()) == 2704156
    E = equal3 & ~F0
    assert int(E.sum()) == 396162
    N = np.zeros((65536, 256), dtype=bool); II = N.copy(); III = N.copy(); LOW = N.copy()
    b8 = {}
    for ks in rc.divisors(primes):
        B = rc.bad24(R, primes, ks)
        v = ks[j3]
        if v == 0:
            N |= B
        elif v < j0:
            LOW |= B
        elif v == j0:
            II |= B
        else:
            III |= B
            # Lemma T, third case: bad at d exactly if the three parts are bad at d (as signings of the classes)
            parts = [rc.bad8(R[8 * t:8 * t + 8], primes, ks) for t in range(3)]
            b12 = (parts[0][None, :] & parts[1][:, None]).reshape(-1)       # index h1 + 256*h2
            assert (B == (b12[:, None] & parts[2][None, :])).all(), ('Lemma T, v > j_0', ks)
        if all(k == (j0 if t == j3 else 0) for t, k in enumerate(ks)):
            assert (B == equal3).all(), 'bad at 3^(j_0) is not exactly "three equal class sums"'
    Np = N & ~F0
    assert not (LOW & ~F0 & ~Np).any()                                   # (R0): v < j_0 gives N
    assert not (E & ~II).any()                                           # E inside II
    Sp = II & ~F0 & ~E
    IIIo = III & ~F0
    bad_out = (N | LOW | II | III) & ~F0
    cover = E | Sp | IIIo | Np
    assert (bad_out == cover).all()
    # S': for two classes with different sums, (eps|X_j, -eps|X_l) in N'(A_jl)
    idx12, h3 = np.nonzero(Sp)
    hh = [idx12 & 255, idx12 >> 8, h3]
    un = {}
    SUM0_16 = (rc.SUM8[:, None] + rc.SUM8[None, :]) == 0
    for j, l in ((0, 1), (0, 2), (1, 2)):
        RA = np.concatenate([R[8 * j:8 * j + 8], R[8 * l:8 * l + 8]])
        NA = np.zeros((256, 256), dtype=bool)
        for ks in rc.divisors(primes):
            if ks[j3] == 0:
                NA |= rc.bad16(RA, primes, ks)
        NpA = NA & ~SUM0_16
        un[(j, l)] = int(NpA.sum())
        diff = rc.SUM8[hh[j]] != rc.SUM8[hh[l]]
        assert NpA[hh[j][diff], 255 - hh[l][diff]].all(), ('Statement C, the clause on S\'', j, l)
    # the triples of the classes, the clauses of Lemma L8, F
    trip, F, info = triples_and_F([R[0:8], R[8:16], R[16:24]], primes)
    assert int(IIIo.sum()) <= trip <= F <= 57248
    nexp = len(info['levels'])
    if nexp <= 2:
        assert trip <= (39200 if nexp <= 1 else 52640)
    res = dict(total=int(F0.sum()) + int(bad_out.sum()), out=int(bad_out.sum()), E=int(E.sum()), S=int(Sp.sum()), III=int(IIIo.sum()), Np=int(Np.sum()),
               trip=trip, F=F, unions=un, levels=[sorted(x.items()) for x in info['o']])
    disjoint = int(E.sum()) + int(Sp.sum()) + int(IIIo.sum()) + int(Np.sum()) == int(bad_out.sum())
    print(f'{name}: Z_{n}, j_0 = {j0}; bad {res["total"]}, outside F_0 {res["out"]}; E {res["E"]}, S\' {res["S"]}, III \\ F_0 {res["III"]}, N\'(B) {res["Np"]}'
          f' (pairwise disjoint: {disjoint}); triples {trip} <= F {F}; levels of O by class {res["levels"]}; |N\'| of the unions {un}   [{time.time()-t0:.0f} s]')
    sys.stdout.flush()
    if expect:
        for k, v in expect.items():
            assert res[k] == v, (name, k, res[k], v)
        print('     as the text has it (asserted):', expect)
    return res

# ---------- A. the three multisets of Remark L and Lemma III888
analyse24(81, [0,0,0,0,3,3,6,6, 1,1,1,1,10,10,19,19, 2,2,2,2,29,29,56,56], 'M2', dict(III=57248, trip=57248))
analyse24(27, [0,0,0,0,3,3,6,6, 1,1,1,1,10,10,19,19] + [2]*8, 'M2b', dict(III=52640, trip=52640))
analyse24(9, [0,0,0,0,3,3,6,6] + [1]*8 + [2]*8, 'M2c', dict(III=39200, trip=39200))
# the triple of the text's part 3 (5) on Z_81
T81 = [[72, 72, 72, 72, 75, 75, 78, 78], [32, 32, 32, 32, 41, 41, 50, 50], [19, 19, 19, 19, 46, 46, 73, 73]]
pr81 = [(3, 4)]
tr, F, info = triples_and_F([rc.residues(c, pr81) for c in T81], pr81)
print('the triple of the text on Z_81:', tr, 'triples; F =', F)
assert tr == 57248
# ---------- B. Statement C on the two multisets from below (an independent exact count)
D0 = [326, 353, 405, 2350, 4780, 6085, 8100, 11845, 12152, 12854, 13290, 13935]
analyse24(14175, D0 + D0, 'D0', dict(total=3190822, S=6280, III=57248, Np=26976, E=396162))
M1 = [729, 1216, 1460, 2673, 2683, 3646, 3647, 4889, 4916, 5352, 5608, 8265]
analyse24(8505, M1 + M1, 'M1 (the map\'s best of the row)', dict(total=3189390, S=904, III=57248, Np=30920))

# ---------- C. drawn triples of classes of eight: the number of triples against F and 57248; the clauses of Lemma L8
def draw_class(a3, top):
    # eight elements by their base-3 digits, split again and again by templates
    dig = np.zeros((8, a3), dtype=np.int64)
    pre = int(rng.integers(0, 3))
    TPL = {8: [(4, 2, 2), (4, 2, 2), (6, 2), (3, 3, 2), (5, 3), (6, 1, 1), (4, 3, 1), (4, 4), (2, 2, 4), (5, 2, 1)], 6: [(2, 2, 2), (4, 1, 1), (3, 3), (4, 2)],
           5: [(3, 1, 1), (2, 2, 1), (3, 2)], 4: [(2, 1, 1), (2, 2), (3, 1)], 3: [(1, 1, 1), (2, 1)], 2: [(1, 1)]}
    def rec(els, level):
        if len(els) < 2 or level >= a3:
            return
        if len(els) < 8 and rng.random() < 0.25:
            return
        lv = level + int(rng.integers(0, 2)) if level + 1 < a3 else level
        if lv >= a3:
            return
        tpl = TPL[len(els)][int(rng.integers(0, len(TPL[len(els)])))] if len(els) in TPL else None
        if tpl is None:
            return
        ds = [int(x) for x in rng.permutation(3)]
        els = [int(x) for x in rng.permutation(els)]
        s = 0
        for c, k in enumerate(tpl):
            part = els[s:s + k]; s += k
            for e in part:
                dig[e, lv] = ds[c]
            rec(part, lv + 1)
    rec(list(range(8)), top)
    return [sum(int(dig[e, v]) * 3 ** v for v in range(a3)) for e in range(8)]

t_end = time.time() + SECS
cnt = 0; best = (-1, None); hist = {}
by_exp = {0: 0, 1: 0, 2: 0, 3: 0}
MODC = [[(3, 4)], [(3, 5)], [(3, 4), (5, 1)], [(3, 3), (5, 1)], [(3, 4), (7, 1)]]
while time.time() < t_end:
    primes = MODC[int(rng.integers(0, len(MODC)))]
    a3 = primes[0][1]
    Rcs = []
    for t in range(3):
        vals = draw_class(a3, int(rng.integers(0, max(1, a3 - 2))))
        cols = [vals]
        for p, a in primes[1:]:
            pool = [int(x) for x in rng.integers(0, p, size=int(rng.integers(1, 4)))]
            cols.append([pool[int(rng.integers(0, len(pool)))] for _ in range(8)])
        Rcs.append(np.array(cols, dtype=np.int64).T.copy())
    tr, F, info = triples_and_F(Rcs, primes)
    assert tr <= F <= 57248, (tr, F)
    nexp = len(info['levels'])
    if nexp <= 1:
        assert tr <= 39200
    elif nexp == 2:
        assert tr <= 52640
    by_exp[min(nexp, 3)] += 1
    cnt += 1
    hist[tr] = hist.get(tr, 0) + 1
    if tr > best[0]:
        best = (tr, [rc.crt(Rc, primes) for Rc in Rcs])
print(f'drawn triples of classes of eight: {cnt} counted exactly in {SECS:.0f} s; by the number of exponents that carry levels (0, 1, 2, 3 or more): {by_exp}')
print('   asserted on each: every signing of O has one level, at or above the split level; |O| <= 8; at most two levels in a class; at most 24 of sum 0 bad from the least level on;')
print('   triples <= F <= 57248; at most 39200 on one exponent, 52640 on two')
print('   largest numbers of triples met (value, how often):', sorted(hist.items(), reverse=True)[:8])
print('   the largest at', best)
print('ck_trip: every assertion passed   [%.0f s]' % (time.time() - t0))
