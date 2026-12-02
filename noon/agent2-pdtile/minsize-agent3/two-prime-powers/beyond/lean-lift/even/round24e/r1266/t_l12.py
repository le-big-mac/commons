"""R1266: Lemma L12 and Fact L5 against exact counts.  usage: t_l12.py MODE n COUNT SEED
MODE: free (uniformly random residues), tree (tree-shaped modulo the power of 3 in n, residues modulo the rest from a
small pool), pairs (tree-shaped, six pairs), five (multisets of FIVE elements, Fact L5).
For each multiset X of twelve elements on Z_n: the 3-split, j_X, n' = |N'(X)|, alpha(v) for every level v >= 1 that the
modulus has, O*(X) with the least level mu; ASSERTS the numbers of Lemma L12 (general clauses and the three special
3-splits) and prints, per 3-split, how many multisets and the largest values met."""
import sys, random
import numpy as np
import lib1266 as L
mode, n, cnt, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
rng = random.Random(seed)
K = L.v3(n); m3 = 3 ** K; me = n // m3
PROF = {(12,): (0, 0, 0), (11, 1): (0, 0, 0), (9, 3): (126, 0, 192), (8, 4): (48, 420, 468), (6, 6): (84, 400, 484), (10, 2): (84, 508, 508),
        (10, 1, 1): (92, 508, 0), (9, 2, 1): (0, 508, 0), (8, 3, 1): (78, 508, 0), (7, 4, 1): (70, 508, 0), (6, 5, 1): (80, 508, 0),
        (7, 3, 2): (98, 508, 112), (6, 3, 3): (126, 508, 88), (5, 5, 2): (96, 508, 128), (5, 4, 3): (140, 508, 96), (4, 4, 4): (130, 508, 216),
        (8, 2, 2): (146, 508, 312), (6, 4, 2): (144, 508, 264), (7, 5): (144, 16, 224)}
def gen(m):
    if mode == 'free': return [rng.randrange(n) for _ in range(m)]
    pool = [rng.randrange(me) for _ in range(rng.choice([1, 2, 3, 5, 7]))] if me > 1 else [0]
    if mode in ('pairs',):
        t = L.tree(rng, m // 2, K, stay=rng.choice([0.2, 0.4, 0.6])); out = []
        for r in t:
            x = L.crt(r, rng.choice(pool), m3, me); out += [x, x]
        return out
    t = L.tree(rng, m, K, stay=rng.choice([0.2, 0.4, 0.6]), pairs=rng.random() < 0.5)
    return [L.crt(r, rng.choice(pool), m3, me) for r in t]
if mode == 'five':
    s5 = L.sums(5); stat = {}
    for it in range(cnt):
        T = gen(5); D, a = L.sig(T, n); j, sp = L.split(T, n)
        lev = {}
        for t, d in enumerate(D):
            v = L.v3(d); lev[v] = lev.get(v, 0) | (1 << t)
        hi = [v for v in lev if j is not None and v >= j]
        sets = {v: np.flatnonzero(a & lev[v]) for v in hi}
        live = [v for v in hi if len(sets[v])]
        for v in live: assert all(abs(s5[i]) == 3 for i in sets[v]), (T, v)       # sum +-3 at a level >= j_T
        assert len(live) <= 1, (T, live)                                         # one level only
        if live: assert len(sets[live[0]]) <= 6 and sp in ((3, 2), (3, 1, 1)), (T, sp)
        low = np.flatnonzero(a & sum(lev[v] for v in lev if j is None or v < j))
        assert all(abs(s5[i]) == 5 for i in low if s5[i] != 0 or True) or True
        for i in low: assert abs(s5[i]) == 5, (T, i)                             # below j_T: five equal signs
        st = stat.setdefault(sp, [0, 0]); st[0] += 1; st[1] = max(st[1], len(sets[live[0]]) if live else 0)
    print("Fact L5, mode five, Z_%d, %d multisets of five elements, seed %d: ASSERTED for each (a signing bad at a level >= j_T has sum +-3; one level only; at most 6; only for (3,2), (3,1,1); below j_T five equal signs)" % (n, cnt, seed))
    for sp in sorted(stat): print("   3-split %-10s %6d multisets; most signings at the level: %d" % (sp, stat[sp][0], stat[sp][1]))
    raise SystemExit
s12 = L.sums(12); stat = {}
for it in range(cnt):
    X = gen(12); D, a = L.sig(X, n); j, sp = L.split(X, n)
    lev = {}; m0 = 0
    for t, d in enumerate(D):
        v = L.v3(d)
        if v == 0: m0 |= 1 << t
        else: lev[v] = lev.get(v, 0) | (1 << t)
    npr = int(((a & m0) != 0)[s12 != 0].sum())
    assert npr <= 8, (X, npr)
    alpha = {v: int(((a & lev[v]) != 0).sum()) for v in lev}
    o, aII, mX = PROF[sp]
    st = stat.setdefault(sp, dict(cnt=0, o=0, aII=0, m=0, low=0, npr=0, oII=0, oIII=0))
    st['cnt'] += 1; st['npr'] = max(st['npr'], npr)
    if j is None:
        for v in alpha:
            assert alpha[v] <= 924 + npr; st['low'] = max(st['low'], alpha[v])
        continue
    mu = np.full(1 << 12, 99, dtype=np.int64)
    for v in sorted(lev, reverse=True):
        if v >= j: mu[(a & lev[v]) != 0] = v
    ost = (mu < 99) & (s12 != 0)
    no = int(ost.sum()); oII = int((ost & (mu == j)).sum()); oIII = no - oII
    assert no <= o, (X, sp, no)
    st['o'] = max(st['o'], no); st['oII'] = max(st['oII'], oII); st['oIII'] = max(st['oIII'], oIII)
    for v in alpha:
        if v < j:
            assert alpha[v] <= 924 + npr, (X, v); st['low'] = max(st['low'], alpha[v])
        elif v == j:
            assert alpha[v] <= aII, (X, sp, v, alpha[v]); st['aII'] = max(st['aII'], alpha[v])
        else:
            assert alpha[v] <= mX, (X, sp, v, alpha[v]); st['m'] = max(st['m'], alpha[v])
    above = sorted(v for v in alpha if v > j)
    cnt_at = {v: int((ost & (mu == v)).sum()) for v in above}
    if sp == (8, 2, 2):
        assert oII <= 114 and oIII <= 32, (X, oII, oIII)
        lv = [v for v in above if cnt_at[v]]
        assert len(lv) <= 2, (X, lv)
        for v in above:
            assert alpha[v] <= 280, (X, v)
            if lv and v >= lv[0]: assert alpha[v] <= 96 + cnt_at[v], (X, v, alpha[v], cnt_at[v])
    if sp == (6, 4, 2):
        assert oII <= 120 and oIII <= 24, (X, oII, oIII)
        lv = [v for v in above if cnt_at[v]]
        assert len(lv) <= 1, (X, lv)
        for v in above:
            assert alpha[v] <= 240, (X, v)
            if lv and v >= lv[0]: assert alpha[v] <= 96 + (24 if v == lv[0] else 0), (X, v, alpha[v])
    if sp == (7, 5):
        assert oII <= 16 and oIII <= 128, (X, oII, oIII)
        big = [v for v in above if alpha[v] > 56]
        assert len(big) <= 1, (X, big)
        if big:
            l5 = big[0]
            assert alpha[l5] <= 168
            for v in above:
                if v > l5: assert alpha[v] == 0, (X, v)
            assert sum(cnt_at[v] for v in above if v < l5) <= 56, X
            assert all(cnt_at[v] == 0 for v in above if v > l5), X
        else:
            assert oIII <= 56, (X, oIII)
print("Lemma L12, mode %s, Z_%d, %d multisets of twelve elements, seed %d: every clause ASSERTED for each" % (mode, n, cnt, seed))
print("   3-split   multisets | largest |O*| (bound) | at j_X outside F_0, above | alpha(j_X) (bound) | alpha above j_X (bound) | alpha below j_X | n'")
for sp in sorted(stat, key=lambda s: (len(s), [-x for x in s])):
    st = stat[sp]; o, aII, mX = PROF[sp]
    print("   %-10s %6d | %4d (%3d) | %4d, %4d | %4d (%3d) | %4d (%3d) | %4d | %d" % (sp, st['cnt'], st['o'], o, st['oII'], st['oIII'], st['aII'], aII, st['m'], mX, st['low'], st['npr']))
