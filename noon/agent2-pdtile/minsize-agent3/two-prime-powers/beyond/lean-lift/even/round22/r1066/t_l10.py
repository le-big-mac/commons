"""R1066: test of Lemma L10 (the profile of a class of ten by its 3-split) and of what is taken from Fact K / Lemma K6
for six elements.  Exact, every signing, every divisor.
usage: t_l10.py ten SEED SECONDS MODE N | six SEED SECONDS MODE N | ten622 SEED SECONDS N"""
import sys, time, random
import numpy as np
from lib66 import *
O10 = {(10,): 0, (9, 1): 0, (8, 2): 16, (7, 3): 36, (6, 4): 12, (5, 5): 32, (8, 1, 1): 26, (7, 2, 1): 0, (6, 3, 1): 24, (5, 4, 1): 20, (6, 2, 2): 38, (5, 3, 2): 28, (4, 4, 2): 32, (4, 3, 3): 36}
NB = {1: 0, 2: 2, 3: 2, 4: 6, 5: 8, 6: 22, 7: 28, 8: 78, 9: 96}
def data(K, n):
    m = len(K); bs = badsets(K, n); lev = bylevel(bs); s = sums(m, range(m)); j, cls = split(K, n)
    npr = np.zeros(1 << m, bool); bade = {}
    for d, a in bs.items():
        if d % 3: npr |= a
    npr &= (s != 0)
    return bs, lev, s, j, cls, npr
def six_facts(K, n):
    """(j, |O|, v_K or None, |Z_>=|) with the assertions of Fact K (i), (iii) and Lemma K6's numbers"""
    bs, lev, s, j, cls, npr = data(K, n)
    O = np.zeros(64, bool)
    for a in bs.values(): O |= a
    O &= (s != 0)
    assert O.sum() <= 2 and not npr.any()
    vs = sorted(v for v, a in lev.items() if (a & O).any())
    assert len(vs) <= 1
    vK = vs[0] if vs else None
    if j is None:
        assert not O.any(); return None, 0, None, 0
    assert vK is None or vK >= j
    Zge = np.zeros(64, bool)
    for v, a in lev.items():
        if v >= j: Zge |= a & (s == 0)
    assert Zge.sum() <= (8 if O.any() else 12)
    # (iii): a signing of sum 0 bad at 3^v e, v >= j, and not at e: only for v = v_K
    for d, a in bs.items():
        v = v3(d)
        if v >= j:
            e = d // 3 ** v
            if (a & (s == 0) & ~bs[e]).any(): assert vK is not None and v == vK, (K, n, d)
    return j, int(O.sum()), vK, int(Zge.sum())
def ten_facts(X, n, stats):
    bs, lev, s, j, cls, npr = data(X, n)
    sp = tuple(len(c) for c in cls)
    assert npr.sum() <= 2
    if j is None: return sp
    Ostar = np.zeros(1024, bool)
    for v, a in lev.items():
        if v >= j: Ostar |= a
    Ostar &= (s != 0)
    assert Ostar.sum() <= O10[sp], (X, n, sp, Ostar.sum())
    II = lev[j]
    assert II.sum() <= {(9, 1): 0, (8, 2): 140, (7, 3): 0, (6, 4): 120, (5, 5): 4}.get(sp, 110), (X, n)      # sharpened during the tests: the first runs asserted 254 for two classes
    mX = 1
    for c in cls: mX *= NB[len(c)]
    amax = 0
    for v, a in lev.items():
        if v > j:
            assert a.sum() <= mX, (X, n, v); amax = max(amax, int(a.sum()))
    st = stats.setdefault(sp, [0, 0, 0, 0, 0]); st[0] += 1; st[1] = max(st[1], int(Ostar.sum())); st[2] = max(st[2], int(II.sum())); st[3] = max(st[3], amax); st[4] = max(st[4], int(npr.sum()))
    if sp == (7, 3):
        assert len([v for v, a in lev.items() if v >= j and a.any()]) <= 1, (X, n)
    if sp == (6, 2, 2):
        X6 = [X[i] for i in cls[0]]
        sc = [sums(10, c) for c in cls]
        eq = (sc[0] == sc[1]) & (sc[1] == sc[2])
        assert not (II & ~eq).any()                       # at the split level: three equal sums
        assert (II & (s != 0)).sum() <= 30 and (II & (s == 0)).sum() <= 80
        j6, o6, v6, z6 = six_facts(X6, n)
        hi = np.zeros(1024, bool)
        for v, a in lev.items():
            if v > j:
                hi |= a & (s != 0)
                if (a & (s != 0)).any(): assert o6 > 0 and v == v6, (X, n, v)
                if j6 is None or v < j6: assert a.sum() <= 80
                elif o6 > 0: assert a.sum() <= (40 if v == v6 else 32), (X, n, v, a.sum())
                else: assert a.sum() <= 48
        assert hi.sum() <= 8 and not (hi & II).any()
    return sp
kind, seed, secs = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
rng = random.Random(seed); t0 = time.time(); cnt = 0; stats = {}
def rnd(n, size, mode):
    pool = [rng.randrange(n) for _ in range(rng.randint(2, 4))]
    divs = [x for x in divisors(n) if x > 1]
    def near():
        b = rng.choice(pool)
        if rng.random() < 0.4: return b
        d = rng.choice(divs); return (b + d * rng.randrange(n // d)) % n
    if mode == 'free': return sorted(rng.randrange(n) for _ in range(size))
    out = []
    while len(out) < size:
        b = near(); k = rng.choice([1, 2, 2, 2, 3]) if mode == 'mixed' else 2
        out += [b] * min(k, size - len(out))
    return sorted(out)
if kind == 'six':
    mode, n = sys.argv[4], int(sys.argv[5]); seen = {}
    while time.time() - t0 < secs:
        K = rnd(n, 6, mode); r = six_facts(K, n); cnt += 1
        sp = tuple(len(c) for c in split(K, n)[1]); k = (sp, r[1] > 0); seen[k] = max(seen.get(k, 0), r[3])
    print('six, seed %d, %s, Z_%d: %d multisets of six elements; ASSERTED for each: |O| <= 2, no signing of O bad at a divisor prime to 3, one level v_K >= j_K, |Z_>=| <= 8 (12 if O is empty), and a signing of sum 0 bad at 3^v e (v >= j_K) and not at e only for v = v_K' % (seed, mode, n, cnt))
    print('   largest |Z_>=| met, by (3-split, O not empty): %s' % sorted(seen.items()))
elif kind == 'ten':
    mode, n = sys.argv[4], int(sys.argv[5])
    while time.time() - t0 < secs:
        X = rnd(n, 10, mode); ten_facts(X, n, stats); cnt += 1
    print('ten, seed %d, %s, Z_%d: %d multisets of ten elements; ASSERTED for each: |N\'| <= 2; |O*| at most the number of its 3-split (Statement O10+); |II| <= a_II of Lemma L10 (0, 140, 0, 120, 4 for (9,1), (8,2), (7,3), (6,4), (5,5); 110 for three classes); at most m_X bad signings at each level above the split level; (7,3): one level; (6,2,2): Lemma L622' % (seed, mode, n, cnt))
    for sp in sorted(stats): print('   3-split %s: %d multisets; largest |O*| %d (bound %d), largest |II| %d, largest number at a level above %d, largest |N\'| %d' % ((sp, stats[sp][0], stats[sp][1], O10[sp]) + tuple(stats[sp][2:])))
elif kind == 'ten622':
    n = int(sys.argv[4]); k3 = 0
    while n % 3 ** (k3 + 1) == 0: k3 += 1
    rest = n // 3 ** k3
    while time.time() - t0 < secs:
        # a class of six and two pairs: 3-split (6,2,2) at level j; inside, random
        j = rng.randint(1, max(1, k3 - 2)); base = rng.randrange(3 ** (j - 1)) if j > 1 else 0
        def el(c, pool):
            if pool and rng.random() < 0.6: return rng.choice(pool)
            hi = rng.randrange(3 ** (k3 - j)); r3 = base + 3 ** (j - 1) * c + 3 ** j * hi
            if rng.random() < 0.6: r3 = base + 3 ** (j - 1) * c + 3 ** j * (rng.choice([0, 1, 2, 3, 6, 9, 18]) % 3 ** (k3 - j))
            t = rng.randrange(rest) if rng.random() < 0.3 else 0
            return next(b for b in range(r3 % 3 ** k3, n, 3 ** k3) if b % rest == t)
        X = []
        for c, size in ((0, 6), (1, 2), (2, 2)):
            pool = []
            for _ in range(size):
                b = el(c, pool); pool.append(b); X.append(b)
        sp = ten_facts(sorted(X), n, stats); assert sp == (6, 2, 2); cnt += 1
    print('ten622, seed %d, Z_%d: %d multisets with 3-split (6,2,2); every assertion of Lemma L622 held; largest |O*| %d, largest |II| %d, largest number at a level above %d, largest |N\'| %d' % ((seed, n, cnt) + tuple(stats[(6, 2, 2)][1:])))
