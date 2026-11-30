# referee's test of Lemma Q, Lemma G884, Theorem R884 on whole multisets of twenty elements (exact counts, reflib).
import sys, time, random
sys.path.insert(0, '/home/agent3/lean/lift-check/even/round20/referee-r884')
from reflib import *
seed = int(sys.argv[1]); limit = float(sys.argv[2]); fams = sys.argv[3].split(','); random.seed(seed)
HEAVY = [(4,4,4,4,4), (6,4,4,4,2), (6,6,4,2,2), (8,4,4,2,2), (8,6,2,2,2), (10,4,2,2,2), (12,2,2,2,2)]
NB = {(4,4,4,4,4): 2178, (6,4,4,4,2): 2048, (6,6,4,2,2): 1928, (8,4,4,2,2): 1920, (8,6,2,2,2): 1808, (10,4,2,2,2): 1904, (12,2,2,2,2): 1842}
THREE = [(4,4,4,2,2), (6,4,2,2,2), (8,2,2,2,2)]
def one_full_group(A, n, p=5):
    """(level, sizes) of the first live level of p if it is one full group that is all of A; else (level or None, None)"""
    a = factor(n).get(p, 0)
    for i in range(1, a + 1):
        groups = {}
        for b in A: groups.setdefault(b % p**(i - 1), {}).setdefault(b % p**i, 0)
        for b in A: groups[b % p**(i - 1)][b % p**i] += 1
        live = any(len(g) == p for g in groups.values())
        if live:
            if len(groups) == 1: return i, tuple(sorted(list(groups.values())[0].values(), reverse=True))
            return i, None
    return None, None
def full_group_any_level(A, n, sizes, p=5):
    a = factor(n).get(p, 0)
    for i in range(1, a + 1):
        if len(set(b % p**(i - 1) for b in A)) == 1:
            cl = {}
            for b in A: cl[b % p**i] = cl.get(b % p**i, 0) + 1
            if tuple(sorted(cl.values(), reverse=True)) == sizes: return i
    return None
def Nprime(A, n):
    m = n
    while m % 3 == 0: m //= 3
    tot = signsum(A, range(len(A))); N = np.zeros_like(tot, dtype=bool)
    for d in divisors(m):
        if d > 1: N |= bad_at(A, d)
    return int((N & (tot != 0)).sum())
stats = {}
def note(key, val, B, n):
    s = stats.get(key)
    if s is None or val > s[0]: stats[key] = (val, n, B)
def check(B, n, fam, deep=False):
    r = pieces(B, n, want=True)
    S = r['_sets']; cls = S['cls']
    assert r['split'] == (8, 8, 4), (B, n, r['split'])
    X = [B[i] for i in cls[0]]; Y = [B[i] for i in cls[1]]; Z = [B[i] for i in cls[2]]
    assert r['E'] == 26656 and r['EinII'] == 26656 and r['cover'] == 0 and r['low'] == 0
    assert r['III'] <= 4512
    assert r['Np'] <= 2178
    q = full_group_any_level(B, n, (4,4,4,4,4))
    lev, sz = one_full_group(B, n)
    sx, sy, sz_ = S['sums']
    Sp = S['S']
    TX = int((Sp & (sx != sy) & (sx != sz_)).sum()); TY = int((Sp & (sy != sx) & (sy != sz_)).sum()); TZ = int((Sp & (sz_ != sx) & (sz_ != sy)).sum())
    nX = Nprime(sorted(Y + Z), n); nY = Nprime(sorted(X + Z), n); nZ = Nprime(sorted(X + Y), n)
    assert nX <= 8 and nY <= 8 and nZ <= 136
    assert 2 * TZ <= nX * nY and 2 * TX <= nZ * nY and 2 * TY <= nZ * nX
    assert r['S'] <= 8 * nZ + 32
    l16, s16 = one_full_group(sorted(X + Y), n)
    three = s16 in THREE
    if not three: assert nZ <= 96, ('Remark N16prime', B, n, nZ)
    if not three and nZ > 78: note('n_Z above 78 outside the three structures', nZ, B, n)
    if three: assert r['S'] <= 736; note('S, X u Y one full group %s' % (s16,), r['S'], B, n)
    else: note('S, X u Y not one of the three structures', r['S'], B, n); note('n_Z, X u Y not one of the three', nZ, B, n)
    assert r['S'] <= 800
    note('TZ (bound 32)', TZ, B, n); note('S_Z + S_all', r['Sz'] + r['Sall'], B, n)
    if q:
        assert r['S'] <= 72 and r['Sx'] <= 32 and r['Sy'] <= 32 and r['Sz'] <= 8 and r['Sall'] == 0
        assert r['S'] + r['Np'] <= 2250 and r['out'] <= 33418
        # Lemma Q (1): no signing of S' bad at 3^j0 * e with another exponent of 5
        for d in divisors(n):
            if v3(d) == r['j0']:
                k = 0; e = d
                while e % 5 == 0: e //= 5; k += 1
                if k != q: assert not (bad_at(B, d) & Sp).any(), ('Q (1)', B, n, d)
        note('q444: S', r['S'], B, n); note('q444: S + N', r['S'] + r['Np'], B, n); note('q444: out', r['out'], B, n)
    else:
        assert r['S'] + r['Np'] <= 2876 and r['out'] <= 34044
        note('not q444: S', r['S'], B, n); note('not q444: S + N', r['SuN'], B, n); note('not q444: out', r['out'], B, n)
        if sz in HEAVY:
            assert r['Np'] <= NB[sz]
            note('heavy %s: S' % (sz,), r['S'], B, n); note('heavy %s: S u N' % (sz,), r['SuN'], B, n); note('heavy %s: N' % (sz,), r['Np'], B, n)
        else:
            note('B not heavy: N', r['Np'], B, n); note('B not heavy: S u N', r['SuN'], B, n)
    note('out (all)', r['out'], B, n); note('III', r['III'], B, n)
    if r['total'] > 219190: print('ABOVE 219190', r['total'], n, B, flush=True)
    return r
def crt_el(c3, n3, rm, m):
    z = c3
    while z % m != rm: z += n3
    return z
def build(n3, m, c3s, rms):
    return sorted(crt_el(c3s[i], n3, rms[i], m) for i in range(20))
def deal(sizes):
    lab = []
    for t, s in enumerate(sizes): lab += [t] * s
    return lab
def res7(m7):
    # residues modulo m7 (7, 49, 11, 13, 77 ...) for ten pairs or twenty elements
    mode = random.random()
    if mode < 0.3: return [0] * 20
    if mode < 0.6 and m7 % 7 == 0:
        lst = random.choice([(4,4,4,2,2,2,2), (6,4,2,2,2,2,2), (8,2,2,2,2,2,2), (4,4,4,2,2,2,2)])
        lab = deal(lst); pairs_ = [lab[2*i] for i in range(10)]; random.shuffle(pairs_)
        vals = [k * (m7 // 7) + (7 * random.randrange(m7 // 7) if random.random() < 0.3 else 0) for k in range(7)]
        out = []
        for p in pairs_: out += [vals[p] % m7] * 2
        return out
    pal = [random.randrange(m7) for _ in range(random.choice([2, 3, 7, 10]))]
    return [random.choice(pal) for _ in range(20)]
def gen(fam):
    m5 = random.choice([5, 5, 25]); m7 = random.choice([1, 7, 7, 7, 49, 11, 13, 77])
    while 3 * m5 * m7 > 4000: m7 = random.choice([1, 7, 11, 13])
    m = m5 * m7; n3 = 3; n = 3 * m
    c3 = [0] * 8 + [1] * 8 + [2] * 4
    r5 = [0] * 20
    lift = (m5 == 25)
    base = 5 * random.randrange(5) if lift and random.random() < 0.5 else 0   # the five classes at level 2 of 5
    def cls5(t):
        if lift and base == 0 and False: return t
        return t
    if fam == 'q444':
        # vectors: prefer the types with S' not empty
        while True:
            if random.random() < 0.6:
                p = random.randrange(5); kY = [2] * 5; kY[p] = 0
                if random.random() < 0.7:
                    q_ = random.randrange(5); kX = [2] * 5; kX[q_] = 0
                else:
                    kX = None
            else: kY = None; kX = None
            lab = deal((4,4,4,4,4)); random.shuffle(lab)
            if kY is not None:
                # place Y by kY, then X by kX or at random, Z the rest
                slots = {t: 4 for t in range(5)}
                ly = deal(kY)
                for t in ly: slots[t] -= 1
                if kX is not None:
                    if any(slots[t] < kX[t] for t in range(5)): continue
                    lx = deal(kX)
                else:
                    pool = []
                    for t in range(5): pool += [t] * slots[t]
                    random.shuffle(pool); lx = pool[:8]
                for t in lx: slots[t] -= 1
                lz = []
                for t in range(5): lz += [t] * slots[t]
                lab = lx + ly + lz
            break
        if lift and random.random() < 0.5:
            r5 = [5 * t + random.choice([0, 0, 1, 2]) for t in lab]     # the five classes modulo 5 with a second level inside
            if random.random() < 0.5: r5 = [(5 * t) % 25 + 1 * 0 for t in lab]; r5 = [t + 0 for t in r5]
            # alternative: all in one class modulo 5, the five classes at level 2
            if random.random() < 0.5: r5 = [3 + 5 * t for t in lab]
        else:
            r5 = [t + (5 * random.randrange(5) if lift and random.random() < 0.3 else 0) for t in lab]
    elif fam == 'heavy':
        L = random.choice(HEAVY[1:])
        lab = deal(L)
        mode = random.random()
        if mode < 0.4: random.shuffle(lab)
        elif mode < 0.7:
            # pairs dealt at random
            pr = [lab[2*i] for i in range(10)]; random.shuffle(pr); lab = []
            for p in pr: lab += [p, p]
        else:
            # the large class takes X (or X and Z), the rest in order
            order = list(range(20)); 
            if random.random() < 0.5: order = list(range(0, 8)) + list(range(16, 20)) + list(range(8, 16))
            lab2 = [None] * 20
            for pos, t in zip(order, lab): lab2[pos] = t
            lab = lab2
        r5 = list(lab)
        if lift:
            # a second level of 5 inside the large class (class 0)
            big = [i for i in range(20) if lab[i] == 0]
            sub = random.choice([(4,2,2,2,2), (4,4,2,2), (2,2,2,2,2), (4,2,2,2), (4,4,4), (2,2,2,2,2,2)])
            sl = deal(sub)
            if len(sl) < len(big): sl += [0] * (len(big) - len(sl))
            sl = sl[:len(big)]
            if random.random() < 0.5:
                pr = [sl[2*i] for i in range(len(big) // 2)]; random.shuffle(pr); sl = []
                for p in pr: sl += [p, p]
            else: random.shuffle(sl)
            for i, s in zip(big, sl): r5[i] = 5 * s
    elif fam == 'three':
        pi = random.choice(THREE)
        while True:
            kY = [random.randrange(p + 1) for p in pi]
            if random.random() < 0.5: kY = [random.choice([0, p]) for p in pi]
            if sum(kY) == 8: break
        kX = [p - y for p, y in zip(pi, kY)]
        lx = deal(kX); ly = deal(kY)
        zmode = random.random()
        if zmode < 0.4: lz = [random.randrange(5) for _ in range(4)]
        elif zmode < 0.7:
            t = random.randrange(5); lz = [t] * 4
        else:
            t = random.randrange(5); u = random.randrange(5); lz = [t, t, u, u]
        lab = lx + ly + lz; r5 = list(lab)
        if lift:
            big = [i for i in range(20) if lab[i] == 0]
            sub = random.choice([(4,2,2,2,2), (2,2,2,2,2), (4,2,2,2), (4,4,2,2)]); sl = deal(sub)
            if len(sl) < len(big): sl += [0] * (len(big) - len(sl))
            sl = sl[:len(big)]; random.shuffle(sl)
            for i, s in zip(big, sl): r5[i] = 5 * s
    elif fam == 'n16x':
        # X u Y with |N'(X u Y)| = 70 and no full group of 5 on it: a full group (10,1^6) of 7; the class of ten with one single
        # element is (7,1,1,1,1) modulo 5; the six single elements congruent modulo 5
        a_, b_, c_, d_, e_ = random.sample(range(5), 5)
        if random.random() < 0.5: t5 = [a_] * 7 + [b_, c_, d_]; s5 = e_
        else: t5 = [a_] * 6 + [b_, c_, d_, e_]; s5 = a_
        sl = [(t5[i], 0) for i in range(10)] + [(s5, k) for k in range(1, 7)]
        random.shuffle(sl)
        zm = random.random()
        if zm < 0.3: zl = [(random.randrange(5), random.randrange(7)) for _ in range(4)]
        elif zm < 0.6:
            p1 = (random.randrange(5), random.randrange(7)); p2 = (random.randrange(5), random.randrange(7)); zl = [p1, p1, p2, p2]
        else:
            p1 = random.choice(sl); p2 = random.choice(sl); zl = [p1, p1, p2, p2] if random.random() < 0.5 else [p1, p2, (random.randrange(5), 0), (random.randrange(5), 0)]
        sl += zl
        rms = [crt_el(sl[i][0], 5, sl[i][1], 7) for i in range(20)]
        return build(3, 35, c3, rms), 105
    elif fam == 'n16':
        # X u Y with many signings in N' and no full group of 5: a full group (10,1^6) or (7,4,1^5) of 7 on X u Y
        m5 = 5; m7 = 7; m = 35; n = 105
        lst = random.choice([(10,1,1,1,1,1,1), (7,4,1,1,1,1,1), (8,3,1,1,1,1,1), (6,5,1,1,1,1,1)])
        l7 = deal(lst); 
        pos = list(range(16)); random.shuffle(pos)
        r7 = [0] * 20
        for p, t in zip(pos, l7): r7[p] = t
        for i in range(16, 20): r7[i] = random.randrange(7)
        # residues of 5: X u Z one group (4,2,2,2,2) where the draw allows; else random
        r5 = [random.randrange(5) for _ in range(20)]
        if random.random() < 0.7:
            big = [i for i in range(16) if r7[i] == 0]
            v = random.randrange(5)
            for i in big: r5[i] = v if random.random() < 0.8 else random.randrange(5)
        if random.random() < 0.6:
            l5 = deal((4,2,2,2,2)); random.shuffle(l5)
            for i, t in zip(list(range(0, 8)) + list(range(16, 20)), l5): r5[i] = t
        rms = [crt_el(r5[i], 5, r7[i], 7) for i in range(20)]
        return build(3, 35, c3, rms), 105
    else:
        pal5 = [random.randrange(m5) for _ in range(random.choice([5, 6, 8]))]
        r5 = []
        for i in range(10):
            v = random.choice(pal5); r5 += [v, v]
    r7 = res7(m7) if m7 > 1 else [0] * 20
    if fam in ('q444', 'three', 'rand') and random.random() < 0.5 and m7 > 1:
        r7 = [random.randrange(m7) if random.random() < 0.3 else r7[i] for i in range(20)]
    rms = [crt_el(r5[i] % m5, m5, r7[i] % m7, m7) if m7 > 1 else r5[i] % m5 for i in range(20)]
    return build(3, m, c3, rms), n
def deepen(B, n):
    # put a 3-tree on a multiset of Z_(3m): X splits (4,2,2) at level 2 or random, Y at level 3 or random, Z random
    m = n // 3; a = random.choice([3, 3, 4]); n2 = 3**a * m
    byc = {0: [], 1: [], 2: []}
    for b in B: byc[b % 3].append(b % m)
    out = []
    for c in (0, 1, 2):
        els = byc[c]; random.shuffle(els) if random.random() < 0.3 else None
        k = len(els)
        mode = random.random()
        if k == 8 and mode < 0.6:
            lvl = 2 if c == 0 else 3
            if random.random() < 0.3: lvl = random.choice([2, 3])
            if lvl >= a: lvl = a - 1 if c == 0 else a
            lvl = max(2, min(lvl, a))
            digs = deal((4,2,2))
            r3 = [c + 3**(lvl - 1) * dg for dg in digs]
        elif mode < 0.8: r3 = [c] * k
        else:
            pal = [c + 3 * random.randrange(3**(a - 1)) for _ in range(random.choice([2, 3]))]
            r3 = [random.choice(pal) for _ in range(k)]
        for x, y in zip(r3, els): out.append(crt_el(x, 3**a, y, m) if m > 1 else x)
    return sorted(out), n2
t0 = time.time(); count = {}
named = [([135, 135, 650, 650, 1351, 1351, 1627, 1627, 1678, 1678, 1729, 1729, 2655, 2655, 3350, 3350, 3690, 3690, 4320, 4320], 4725),
         ([82, 82, 219, 219, 769, 769, 1083, 1083, 1093, 1093, 1190, 1190, 1830, 1830, 1946, 1946, 2131, 2131, 2307, 2307], 2835)]
for B, n in named:
    r = check(B, n, 'named'); print('named', n, {k: v for k, v in r.items() if k != '_sets'}, flush=True)
while time.time() - t0 < limit:
    fam = random.choice(fams)
    if fam == 'deep':
        B, n = gen(random.choice(['q444', 'heavy', 'three', 'rand']))
        if n > 600: continue
        B, n = deepen(B, n)
        if split3(B, n)[1] and tuple(len(c) for c in split3(B, n)[1]) != (8, 8, 4): continue
        check(B, n, fam); count[fam] = count.get(fam, 0) + 1
        continue
    if fam == 'climb':
        B, n = gen(random.choice(['heavy', 'three', 'n16', 'three'] if 'n16x' not in fams else ['n16x', 'n16x', 'three']))
        r = check(B, n, fam); cur = r['S']; count[fam] = count.get(fam, 0) + 1
        m = n // 3
        for step in range(25):
            if time.time() - t0 > limit: break
            i = random.randrange(20); Bn = list(B)
            c = B[i] % 3
            if random.random() < 0.5:
                j = random.randrange(20); rm = B[j] % m
            else: rm = random.randrange(m)
            Bn[i] = crt_el(c, 3, rm, m)
            if random.random() < 0.5:
                # move the equal partner too
                for j in range(20):
                    if j != i and B[j] == B[i]: Bn[j] = Bn[i]; break
            Bn = sorted(Bn)
            rn = check(Bn, n, fam); count[fam] = count.get(fam, 0) + 1
            if rn['S'] >= cur: B, cur = Bn, rn['S']
        continue
    B, n = gen(fam)
    check(B, n, fam); count[fam] = count.get(fam, 0) + 1
print('seed', seed, 'seconds', round(time.time() - t0), 'multisets by family', count, 'no assertion failed')
for k in sorted(stats): print('  largest', k, ':', stats[k][0], 'on Z_%d' % stats[k][1], stats[k][2])
