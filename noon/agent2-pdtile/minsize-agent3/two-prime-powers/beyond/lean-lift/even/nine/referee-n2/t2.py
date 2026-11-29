# Theorem 2 (signings and all weights in {-1,0,1}), Corollary 4 (i), (ii), the list B0 on Z_105 of Theorem 7 (c), Lemma 7:
# B' is built from B by the referee's own transformations; sets of signings / weights compared divisor by divisor.
import sys, time, random; sys.path.insert(0, '/home/agent3/lean/lift-check/even/nine/referee-n2')
from mylib import *
from gen import *
seed = int(sys.argv[1]); secs = float(sys.argv[2])
rng = random.Random(seed); t0 = time.time()
S9 = signs(9)
W3 = np.array(list(itertools.product((-1, 0, 1), repeat=9)), dtype=np.float32)
W3supp = (W3 != 0).sum(axis=1); W3sum = W3.sum(axis=1)
W3const = np.array([len(set(x for x in row if x != 0)) <= 1 for row in W3])
def vanish(B, d, W):
    V = redtable(d)[np.array(B) % d].astype(np.float32)
    return ~((W @ V) != 0).any(axis=1)
def digits(res, p, a): return [[(r // p**t) % p for t in range(a)] for r in res]
def undig(dig, p): return [sum(d*p**t for t, d in enumerate(dg)) for dg in dig]
def transform(dig, p, keep):
    m = len(dig); a = len(dig[0]); new = [[] for _ in range(m)]; pref = [() for _ in range(m)]; lev = {0: 0}; livelev = []
    for t in range(a):
        groups = defaultdict(set)
        for e in range(m): groups[pref[e]].add(dig[e][t])
        live = any(len(s) == p for s in groups.values())
        if rng.random() < 0.3:                      # a level that splits nothing
            f = {}
            for e in range(m):
                if pref[e] not in f: f[pref[e]] = rng.randrange(p)
                new[e].append(f[pref[e]])
        perms = {}; step = {}
        two = (not live) and (not keep) and rng.random() < 0.5
        for e in range(m):
            key = pref[e]
            if key not in perms:
                pm = list(range(p)); rng.shuffle(pm); perms[key] = pm; step[key] = (rng.random() < 0.5, rng.randrange(p))
            d = perms[key][dig[e][t]]
            if two: new[e].extend([d, step[key][1]] if step[key][0] else [step[key][1], d])
            else: new[e].append(d)
        lev[t+1] = None if two else len(new[0])
        if live: livelev.append(t+1)
        for e in range(m): pref[e] = pref[e] + (dig[e][t],)
    if (not keep) and rng.random() < 0.3:           # a deepest new level that splits without a full group
        f = {}
        for e in range(m): new[e].append(rng.randrange(2))
    return new, lev, livelev
def trivial_removed(dig, p):
    m = len(dig); a = len(dig[0]); pref = [() for _ in range(m)]; keepcols = []
    for t in range(a):
        groups = defaultdict(set)
        for e in range(m): groups[pref[e]].add(dig[e][t])
        if any(len(s) > 1 for s in groups.values()): keepcols.append(t)
        for e in range(m): pref[e] = pref[e] + (dig[e][t],)
    return [[dg[t] for t in keepcols] for dg in dig]
def canon(lab):
    seen = {}; out = []
    for x in lab:
        if x not in seen: seen[x] = len(seen)
        out.append(seen[x])
    return out
cnt = Counter()
while time.time()-t0 < secs:
    B, n, tag = gen(rng, 900)
    if '+' in tag: continue
    ex = {p: vp(n, p) for p in (3, 5, 7)}
    keep = rng.random() < 0.5
    parts = []; levs = {}; lives = {}
    for p in (3, 5, 7):
        if ex[p] == 0: continue
        new, lev, livelev = transform(digits([b % p**ex[p] for b in B], p, ex[p]), p, keep)
        parts.append((undig(new, p), p**len(new[0]))); levs[p] = lev; lives[p] = livelev
    B2, n2 = crt_list(parts)
    if rng.random() < 0.15 and n2 < 500:
        q = rng.choice((11, 13)); B2, n2 = crt_list([(B2, n2), ([rng.randrange(q) for _ in range(9)], q)])
    if n2 > 7000: cnt['skipped, new modulus too large'] += 1; continue
    # bad sets as a whole (Corollary 4 (i))
    all1 = np.zeros(256, bool); all2 = np.zeros(256, bool)
    for d in divisors(n): all1 |= vanish(B, d, S9)
    for d in divisors(n2): all2 |= vanish(B2, d, S9)
    assert (all1 == all2).all(), ('Corollary 4 (i) FAILS', B, n, B2, n2)
    cnt['pairs (B, B\') with equal sets of bad signings'] += 1
    if n != n2: cnt['of them on different moduli'] += 1
    if all1.any(): cnt['of them with a bad signing'] += 1
    # divisor by divisor (Theorem 2)
    for d in divisors(n):
        d2 = 1; ok = True
        for p in (3, 5, 7):
            v = vp(d, p)
            if v == 0: continue
            if keep or v in lives[p]:
                if levs[p][v] is None: ok = False
                else: d2 *= p**levs[p][v]
            else: ok = False
        if not ok or d == 1: continue
        assert (vanish(B, d, S9) == vanish(B2, d2, S9)).all(), ('Theorem 2 FAILS (signings)', B, n, d, B2, n2, d2)
        cnt['divisor pairs (d, d\') compared, signings'] += 1
        if n*n2 < 400000 and rng.random() < 0.3:
            v1 = vanish(B, d, W3); v2 = vanish(B2, d2, W3)
            assert (v1 == v2).all(), ('Theorem 2 FAILS (weights)', B, n, d, B2, n2, d2)
            cnt['divisor pairs compared with all 19683 weights in {-1,0,1}'] += 1
            cnt['weights vanishing, summed over those pairs'] += int(v1.sum())
            if d % 7 != 0:                           # Lemma 7 for d = 3^i 5^l
                assert (W3sum[v1 & (W3supp == 4)] == 0).all(), ('Lemma 7 (i) FAILS', B, n, d)
                assert W3const[v1 & (W3supp == 3)].all(), ('Lemma 7 (ii) FAILS', B, n, d)
                cnt['Lemma 7: vanishing weights with three elements'] += int((v1 & (W3supp == 3)).sum())
                cnt['Lemma 7: vanishing weights with four elements'] += int((v1 & (W3supp == 4)).sum())
    # Corollary 4 (ii): all levels that split nothing removed
    parts = []
    for p in (3, 5, 7):
        if ex[p] == 0: continue
        nd = trivial_removed(digits([b % p**vp(n2, p) for b in B2], p, vp(n2, p)), p)
        if nd[0]: parts.append((undig(nd, p), p**len(nd[0])))
    if parts:
        B3, n3 = crt_list(parts)
        assert (3**8*5**8*7**8) % n3 == 0
        all3 = np.zeros(256, bool)
        for d in divisors(n3): all3 |= vanish(B3, d, S9)
        assert (all3 == all2).all(), ('Corollary 4 (ii) FAILS', B2, n2, B3, n3)
        cnt['Corollary 4 (ii): trivial levels removed, same set'] += 1
        if n3 != n2: cnt['of them with a smaller modulus'] += 1
    else:
        assert not all2.any(); cnt['Corollary 4 (ii): no level left, no bad signing'] += 1
    # Theorem 7 (c): the list on Z_105
    i0, s3 = first_split(B, n); L5 = live_levels(B, n, 5); L7 = live_levels(B, n, 7)
    if s3 == (7, 1, 1) and L5 and L5[0][1][0][0] == (5, 1, 1, 1, 1) and L7 and L7[0][1][0][0] == (3, 1, 1, 1, 1, 1, 1):
        r3 = canon([b % 3**i0 for b in B]); r5 = canon([b % 5**L5[0][0] for b in B]); r7 = canon([b % 7**L7[0][0] for b in B])
        assert max(r3) == 2 and max(r5) == 4 and max(r7) == 6
        B0 = [(a*70 + b*21 + cc*15) % 105 for a, b, cc in zip(r3, r5, r7)]
        all0 = np.zeros(256, bool)
        for d in divisors(105): all0 |= vanish(B0, d, S9)
        assert (all0 == all1).all() and 2*int(all0.sum()) == 96, ('Theorem 7 (c), B0 FAILS', B, n, B0)
        cnt['critical: the list on Z_105 has the same set (96)'] += 1
        if n != 105: cnt['of them with B not on Z_105'] += 1
print('seed', seed, round(time.time()-t0), 's')
for k, v in cnt.items(): print('  ', k, ':', v)
print('no assertion failed')
