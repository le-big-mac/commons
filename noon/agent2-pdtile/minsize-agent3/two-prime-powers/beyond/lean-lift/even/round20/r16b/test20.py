"""R16b: the statements of the text against exact counts, clause by clause, on built multisets of twenty elements with
first split (16,2,2).   usage: test20.py SEED SECONDS MODE
Every multiset is counted exactly over all signings (lib18.bad_at at every divisor of the modulus).
ASSERTED (a failure is printed as FAIL with the clause and counted):
  P1   |T| = 22880 and Bad \\ F0 inside T u S u W u N'(B) (the cover; the part "bad below the split level lies in N" is asserted in pieces20)
  W1   |W| <= 4 X_W
  W2   X_W <= the bound of rows16.json for the 3-split of C (plus |Y| for (6,6,4)); |Y| <= 18
  under "B is one full group (4,4,4,4,4) at a level of 5" (found by the program):
  F1   N'(B) = (Pure \\ F0) u E(B) and |Pure \\ F0| = 2050
  Ha   C misses a class: S'(C) is empty (so Y is empty), |S| <= 544, and at most 32 signings of S lie outside the pattern Q5
  Hb   C meets all five classes: |S| <= 128 (and <= 68 if a pair lies over two classes); |S'| <= 128 too (reported if larger than |S| bound)
  Hc   |S| + 4 |Y| <= 544
  R    Bad \\ F0 <= 34306 + |E(B)|
  always:
  TOT  Bad \\ F0 <= 34434   (a failure is a RECORD and is printed)
THE HYPOTHESES, tested and reported apart (a failure is printed as HYPFAIL):
  HE   |E(B)| <= 128                       (twenty elements at divisors prime to 15)
  HN   |N'(B)| <= 2106 unless B is one full group (4,4,4,4,4) at a level of 5
  HU   for A = C u P and A' = C u P' (eighteen elements): among the divisors prime to 3 at which a signing of N' is bad, one divides all the others;
       and its consequence: eta and eta' injective on S, |S| <= 544"""
import sys, time, random, json, math
import numpy as np
from collections import Counter
import pieces20, lib18
seed = int(sys.argv[1]); secs = float(sys.argv[2]); mode = sys.argv[3]
rnd = random.Random(seed); t0 = time.time()
ROW = {tuple(int(x) for x in k.split(',')): v for k, v in json.load(open('rows16.json')).items()}
TREES = {
 '664a': [[[1], [1], [1]], [[1], [1], [1]], [[2]]], '664b': [[[1], [1], [1]], [[1], [1], [1]], [[1], [1]]],
 '664c': [[[2], [1]], [[1], [1], [1]], [[2]]], '664d': [[[1], [1], [1]], [[1], [1], [1]], [[1, 1]]], '664e': [[[1, 1], [1]], [[1], [1], [1]], [[2]]],
 '664r': [[[1], [1], [1]], [[1, 1, 1]], [[2]]], '664s': [[[1], [1], [1]], [[1, 1, 1]], [[1], [1]]], '664t': [[[1], [1], [1]], [[1, 1, 1]], [[1, 1]]],
 '1222a': [[[2, 1, 1], [1], [1]], [[1]], [[1]]], '1222b': [[[1, 1, 1], [2], [1]], [[1]], [[1]]], '1222c': [[[1, 1, 1], [1, 1], [1]], [[1]], [[1]]],
 '1042a': [[[1, 1, 1], [1], [1]], [[2]], [[1]]], '1042b': [[[1], [1], [1, 1, 1]], [[1], [1]], [[1]]], '1042c': [[[1, 1, 1], [1], [1]], [[1, 1]], [[1]]],
 '862a': [[[2], [1], [1]], [[1], [1], [1]], [[1]]], '862b': [[[1, 1], [1], [1]], [[1, 1, 1]], [[1]]], '844a': [[[2], [1], [1]], [[2]], [[2]]], '844b': [[[1], [1], [1, 1]], [[1], [1]], [[2]]],
 '16a': [[[2], [2], [2]], [[1]], [[1]]], '115': None, '97': None,
}
def npairs(t): return sum(sum(sum(l) for l in ch) for ch in t)
for k, t in TREES.items():
    if t is not None: assert npairs(t) == 8, k
def addresses(tname, top):
    out = []
    for a, ch in enumerate(TREES[tname]):
        for b, l3 in enumerate(ch):
            for c, k in enumerate(l3):
                out += [(3 * a + 9 * b + 27 * c) % 3 ** top] * k
    out.append(1 + 3 * rnd.randrange(3 ** (top - 1))); out.append(2 + 3 * rnd.randrange(3 ** (top - 1)))
    return out
def place(sizes, q):
    cls = rnd.sample(range(q), len(sizes)); lab = []
    for c, s in zip(cls, sizes): lab += [c] * s
    rnd.shuffle(lab); return lab
def crt(res, mods):
    n = math.prod(mods); x = 0
    for r, m in zip(res, mods):
        M = n // m; x += r * M * pow(M, -1, m)
    return x % n
P5 = [(2, 2, 2, 2, 2)] * 5 + [(3, 2, 2, 2, 1)] * 3 + [(3, 3, 2, 1, 1), (4, 2, 2, 1, 1), (3, 3, 3, 1), (4, 2, 2, 2), (5, 2, 1, 1, 1), (4, 3, 1, 1, 1), (6, 1, 1, 1, 1)]
P7 = [(2, 2, 2, 1, 1, 1, 1)] * 4 + [(3, 2, 1, 1, 1, 1, 1), (4, 1, 1, 1, 1, 1, 1), (2, 2, 2, 2, 1, 1), (2, 2, 2, 2, 2), (10,)]
C664 = ['664a', '664b', '664c', '664d', '664e', '664r', '664r', '664s', '664t']
def build(mode):
    trees = [t for t in TREES if TREES[t] is not None]; brk = 0.0; swaps = 0; s5 = rnd.choice(P5); s7 = rnd.choice(P7); mods = [81, 5, 7]
    if mode == 'trade': trees = C664; s5 = (2, 2, 2, 2, 2)
    elif mode == 'b2': trees = C664 + ['1042a', '1222a']; s5 = (2, 2, 2, 2, 2); swaps = rnd.choice([1, 1, 2])
    elif mode == 'all5': s5 = (2, 2, 2, 2, 2); swaps = rnd.choice([0, 0, 1])
    elif mode == 'mixed': brk = 0.5
    elif mode == 'alt5': trees = C664; s5 = rnd.choice([(4, 2, 2, 1, 1), (3, 2, 2, 2, 1), (3, 2, 2, 2, 1), (3, 3, 2, 1, 1), (5, 2, 1, 1, 1), (6, 1, 1, 1, 1)]); s7 = (2, 2, 2, 1, 1, 1, 1)
    elif mode == 'm25': mods = [27, 25, 7]; brk = 0.2
    elif mode == 'm49': mods = [27, 5, 49]; brk = 0.2
    elif mode == 'm11': mods = [27, 5, 7, 11]; brk = 0.2
    elif mode == 'm13': mods = [27, 5, 7, 13]; brk = 0.2
    elif mode == 'm11b': mods = [9, 5, 7, 11]; s5 = (2, 2, 2, 2, 2); swaps = rnd.choice([0, 1])
    elif mode == 'e15': mods = [9, 7, 11] if rnd.random() < 0.6 else [9, 7, 13]
    elif mode == 'k11A': return build_k11A()
    elif mode == 'f4': return build_f4()
    elif mode == 'bx': return build_bx()
    else: raise SystemExit('mode?')
    tname = rnd.choice(trees); top = {81: 4, 27: 3, 9: 2}[mods[0]]
    cols = [addresses(tname, top)]
    for m in mods[1:]:
        if m == 5: cols.append(place(s5, 5))
        elif m == 25:
            base = place(s5, 5); lift = rnd.choice(['none', 'all', 'some'])
            cols.append([b + 5 * (0 if lift == 'none' else rnd.randrange(5) if lift == 'all' or rnd.random() < 0.4 else 0) for b in base] if rnd.random() < 0.7 else [5 * b + (rnd.randrange(5) if lift == 'some' and rnd.random() < 0.2 else 0) for b in base])
        elif m == 7: cols.append(place(s7, 7))
        elif m == 49:
            base = place(s7, 7); cols.append([b + 7 * (rnd.randrange(7) if rnd.random() < 0.3 else 0) for b in base] if rnd.random() < 0.7 else [7 * b for b in base])
        elif m in (11, 13):
            if mode == 'e15':        # singles in many classes, a few classes with more
                k = rnd.choice([1, 2, 3]); cl = rnd.sample(range(m), k); cols.append([rnd.choice(cl) if rnd.random() < 0.5 else rnd.randrange(m) for _ in range(10)])
            else:
                k = rnd.choice([1, 1, 2, m - 1, m]); cl = rnd.sample(range(m), k); cols.append([rnd.choice(cl) for _ in range(10)])
    E = [[c[i // 2] for c in cols] for i in range(20)]       # residues of the twenty elements (pairs equal)
    for i in range(20):
        if rnd.random() < brk / 6 or (mode == 'e15' and rnd.random() < 0.5):
            j = rnd.randrange(1, len(mods)) if mode != 'e15' else len(mods) - 1; E[i][j] = rnd.randrange(mods[j])
    for _ in range(swaps):      # exchange the residues modulo 5 (sometimes modulo 7 too) of an element of P or P' and an element of C: sizes are kept
        a = rnd.randrange(16, 20); b = rnd.randrange(0, 16); j = 1
        E[a][j], E[b][j] = E[b][j], E[a][j]
        if rnd.random() < 0.3 and len(mods) > 2: E[a][2], E[b][2] = E[b][2], E[a][2]
    return tname, [crt(e, mods) for e in E], math.prod(mods)
def build_k11A():
    mods = [9, 5, 7, 11]; tname = rnd.choice(C664 + ['1042a', '1222a']); a3 = addresses(tname, 2)
    r3 = [a3[i // 2] for i in range(20)]
    if rnd.random() < 0.75:      # case (a): P u P' is one class modulo 5
        lab = [0, 1, 2, 3] * 4; rnd.shuffle(lab); r5 = lab + [4] * 4
    else:                        # case (b1): P and P' in two different classes
        lab = [0, 1, 2] * 4 + [3, 3, 4, 4]; rnd.shuffle(lab); r5 = lab + [3, 3, 4, 4]
    big = rnd.choice([(8,), (6, 3)]); cls = rnd.sample(range(11), 11); r0 = rnd.randrange(7); oth = [r for r in range(7) if r != r0]; rnd.shuffle(oth)
    idx = list(range(18)); rnd.shuffle(idx); r7 = [None] * 20; r11 = [None] * 20; pos = 0
    for t, sz in enumerate(big):
        pat = [r0, oth[0], oth[0]] if sz == 3 else oth[:6] if sz == 6 else rnd.choice([[r0, r0] + oth[:6], oth[:6] + [oth[0], oth[0]]])
        for r in pat: r7[idx[pos]] = r; r11[idx[pos]] = cls[t]; pos += 1
    t = len(big)
    while pos < 18: r7[idx[pos]] = r0; r11[idx[pos]] = cls[t]; t += 1; pos += 1
    assert t == 11
    for a, b in ((16, 18), (17, 19)):
        if rnd.random() < 0.8: r7[b] = r7[a]; r11[b] = r11[a]
        else: r7[b] = rnd.randrange(7); r11[b] = rnd.randrange(11)
    return tname, [crt((r3[i], r5[i], r7[i], r11[i]), mods) for i in range(20)], math.prod(mods)
def build_f4():
    mods = [9, 5, 7]; tname = rnd.choice(C664 + ['1042a', '1222a']); a3 = addresses(tname, 2); r3 = [a3[i // 2] for i in range(20)]
    lab = [0, 1, 2] * 4 + [3, 3, 4, 4]; rnd.shuffle(lab); r5 = lab + [3, 4, 3, 4]
    R3 = rnd.sample(range(7), 3); comp = [r for r in range(7) if r not in R3]; r7 = [None] * 20
    for t in (0, 1, 2):
        mem = [k for k in range(16) if r5[k] == t]; perm = rnd.sample(comp, 4)
        for k, r in zip(mem, perm): r7[k] = r
    for t, pk, qk in ((3, 16, 18), (4, 17, 19)):
        mem = [k for k in range(16) if r5[k] == t] + [pk]; perm = rnd.sample(R3, 3)
        for k, r in zip(mem, perm): r7[k] = r
        r7[qk] = r7[pk]
    if rnd.random() < 0.25: r7[rnd.randrange(20)] = rnd.randrange(7)
    return tname, [crt((r3[i], r5[i], r7[i]), mods) for i in range(20)], math.prod(mods)
def toplive(A, e):
    for pp, q in lib18.ppfac(e):
        grp = {}
        for b in A: grp.setdefault(b % (q // pp), set()).add(b % q)
        if not any(len(v) == pp for v in grp.values()): return False
    return True
def live5g(Ms, n):
    i = 1
    while n % 5 ** i == 0:
        grp = {}
        for b in Ms: grp.setdefault(b % 5 ** (i - 1), set()).add(b % 5 ** i)
        if any(len(v) == 5 for v in grp.values()): return True
        i += 1
    return False
def group44442(Ms, n):
    i = 1
    while n % 5 ** i == 0:
        cl = Counter(b % 5 ** i for b in Ms)
        if len(cl) > 1: return sorted(cl.values()) == [2, 4, 4, 4, 4] and len(set(b % 5 ** (i - 1) for b in Ms)) == 1
        i += 1
    return False
AX = [1925, 3850, 2135, 420, 3710, 1995, 280, 3570, 1855, 140, 3430, 1715, 715, 1430, 3146, 4862, 1573, 3289]
def build_bx():
    a, b = rnd.sample(range(18), 2); m1, m2 = rnd.choice([(55, 91), (65, 77), (91, 55), (77, 65)]); p1, p2 = AX[a], AX[b]
    Cc = [x for t, x in enumerate(AX) if t not in (a, b)]
    q1 = crt((p1 % m1, p2 % m2), [m1, m2]); q2 = crt((p2 % m1, p1 % m2), [m1, m2])
    if rnd.random() < 0.15: q2 = rnd.randrange(5005)
    return 'bx', [crt((0, x), [3, 5005]) for x in Cc] + [crt((1, p1), [3, 5005]), crt((1, p2), [3, 5005]), crt((2, q1), [3, 5005]), crt((2, q2), [3, 5005])], 15015
def group44444(B, n):
    """the level i and the five classes if B is one full group (4,4,4,4,4) at a level of 5, else None"""
    i = 1
    while n % 5 ** i == 0:
        cl = Counter(b % 5 ** i for b in B)
        if len(cl) > 1:
            return (i, sorted(cl)) if sorted(cl.values()) == [4] * 5 and len(set(b % 5 ** (i - 1) for b in B)) == 1 else None
        i += 1
    return None
def u18(A, n):
    """Hypothesis HU for the eighteen elements A: for every signing outside F0 bad at some divisor prime to 3, the gcd of those divisors is one of them"""
    S = lib18.signs(18); s = S.sum(axis=1, dtype=np.int64); g = np.zeros(len(S), dtype=np.int64); masks = {}
    for e in lib18.divisors(n):
        if e % 3 == 0 or e == 1: continue
        b = lib18.bad_at(A, e, S) & (s != 0); masks[e] = b; g[b] = np.gcd(g[b], e)
    ok = np.ones(len(S), dtype=bool); anyb = g > 0; hit = np.zeros(len(S), dtype=bool)
    for e, b in masks.items(): hit |= b & (g == e)
    E_ = np.zeros(len(S), dtype=bool); E7_ = E_.copy()
    for e, b in masks.items():
        if e % 5 != 0:
            E_ |= b
            if 7 ** round(math.log(e) / math.log(7)) == e: E7_ |= b
    global N18A
    N18A = (2 * int(E_.sum()), 2 * int(E7_.sum()), 2 * int((E_ & ~E7_).sum()))
    # after the report: Fact K (sums by kind, forms, chain) and item 6 (no least divisor => bad at a top-live multiple of 5)
    tl = {e: toplive(A, e) for e in masks}; kok = True
    for e, b in masks.items():
        if e % 5 == 0 or not tl[e] or not b.any(): continue
        q = max(pp for pp, _ in lib18.ppfac(e)); sv = set(np.abs(s[b]).tolist())
        if q == 7: kok &= sv <= {14}
        elif q == 11: kok &= sv <= {4, 18} and e % 7 == 0
        elif q == 13: kok &= sv <= {6} and e % 7 == 0 and e % 11 != 0
        else: kok = False
    t15 = [e for e in masks if e % 5 != 0 and tl[e] and masks[e].any()]
    for i1 in range(len(t15)):
        for i2 in range(i1 + 1, len(t15)):
            e1, e2 = t15[i1], t15[i2]
            if e1 % e2 != 0 and e2 % e1 != 0 and (masks[e1] & masks[e2]).any(): kok = False
    noleast = anyb & ~hit; m5 = np.zeros(len(S), dtype=bool)
    for e, b in masks.items():
        if e % 5 == 0 and tl[e]: m5 |= b
    if (noleast & ~m5).any(): kok = False
    global U18X
    U18X = (2 * int(noleast.sum()), kok, live5g(A, n))
    return bool((hit | ~anyb).all()), 2 * int(anyb.sum())
cnt = 0; fails = Counter(); hyp = Counter(); mx = {}; cases = {}; kx = Counter(); N18A = None; U18X = None
def upd(key, val, what):
    if key not in mx or val > mx[key][0]: mx[key] = (val, what)
while time.time() - t0 < secs:
    tname, B, n = build(mode)
    try: j0, C, P, P2 = pieces20.reorder(B, n)
    except AssertionError: continue
    p, M = pieces20.pieces(B, n, want_masks=True); B = M['B']; A = M['A']; c = p['C']; st = pieces20.struct(B, n); cnt += 1
    F0 = M['F0']; Nv = M['Nv']; Sm = M['Sm']
    bad = []
    if not (p['T'] == 22880 and p['BAD'] <= p['T'] + p['S'] + p['W'] + p['NP']): bad.append('P1')
    if not p['W'] <= 4 * p['XW']: bad.append('W1')
    Y = p['YW'] if c['split'] == (6, 6, 4) else 0
    if not (p['XW'] <= ROW[c['split']] + Y and Y <= 18): bad.append('W2')
    if c['split'] == (6, 6, 4):
        cl3 = {}
        for b in B[:16]: cl3.setdefault(b % 3 ** c['j1'], []).append(b)
        D_, K1, K2 = sorted(cl3.values(), key=len)
        assert (len(D_), len(K1), len(K2)) == (4, 6, 6)
        def live5(Ms):
            i = 1
            while n % 5 ** i == 0:
                grp = {}
                for b in Ms: grp.setdefault(b % 5 ** (i - 1), set()).add(b % 5 ** i)
                if any(len(v) == 5 for v in grp.values()): return True
                i += 1
            return False
        if live5(K1 + D_) + live5(K2 + D_) + live5(K1 + K2) <= 1:
            kx["multisets with C of 3-split (6,6,4) and a live level of 5 in at most one of K u D, K' u D, K u K' (clause Ha2, wider form: S'(C) empty)"] += 1
            if c.get('SC', 0) != 0: bad.append('Ha2')
        else:
            kx["multisets with C of 3-split (6,6,4) and a live level of 5 in two or three of them"] += 1; upd("S'(C) when two or three of K u D, K' u D, K u K' have a live level of 5 (at most 18)", c.get('SC', 0), (B, n))
    g5 = group44444(B, n); case = 'other'; out5 = 0
    if g5 is not None:
        i, cls = g5; q = 5 ** i; idx = [[k for k in range(20) if B[k] % q == r] for r in cls]
        if not (p['NnotPE'] == 0 and p['P5'] == 2050): bad.append('F1')
        cp = set(B[k] % q for k in range(16, 20)); cC = set(B[k] % q for k in range(16))
        if len(cC) < 5:
            case = 'a'; t5 = [t for t in range(5) if all(k >= 16 for k in idx[t])][0]
            Q5 = np.zeros(len(A), dtype=bool)
            for u in (1, -1):
                m_ = np.ones(len(A), dtype=bool)
                for t in range(5):
                    sm = A[:, idx[t]].sum(axis=1, dtype=np.int64); m_ &= (sm == (2 * u if t != t5 else -4 * u))
                Q5 |= m_
            out5 = 2 * int((Sm & ~Q5).sum()); upd('a: S outside the pattern Q5 (at most 32)', out5, (B, n)); upd('a: S (at most 544)', p['S'], (B, n))
            if not (c.get('SC', 0) == 0 and Y == 0 and p['S'] <= 544 and out5 <= 32): bad.append('Ha')
        else:
            one = lambda pr: len(set(B[k] % q for k in pr)) == 1
            case = 'b1' if one((16, 17)) and one((18, 19)) else 'b2'
            upd(case + ': S (at most %d)' % (64 if case == 'b1' else 36), p['S'], (B, n)); upd(case + ': S1 = |S\'|', p['S1'], (B, n)); upd(case + ': Y', Y, (B, n)); upd(case + ': S + 4Y', p['S'] + 4 * Y, (B, n))
            if not p['S'] <= (64 if case == 'b1' else 36): bad.append('Hb')
        if not p['S'] + 4 * Y <= 544: bad.append('Hc')
        if not p['BAD'] <= 34306 + p['E']: bad.append('R')
        upd('44444: S + 4Y (at most 544)', p['S'] + 4 * Y, (B, n))
    else:
        upd("not 44444: N' (HN: at most 2106)", p['NP'], (B, n, st)); upd("not 44444: S + 4Y + N' (needed: at most 2722)", p['S'] + 4 * Y + p['NP'], (B, n, st))
        if p['NP'] > 2106: hyp['HN'] += 1; print('HYPFAIL HN', B, n, p, st, flush=True)
    if p['BAD'] > 34434: bad.append('TOT'); print('RECORD', B, n, p, st, flush=True)
    if p['E'] > 128: hyp['HE'] += 1; print('HYPFAIL HE', B, n, p, st, flush=True)
    ok1, n1 = u18(B[:18], n); ea1 = N18A; ux1 = U18X; ok2, n2 = u18(B[:16] + B[18:], n); ea2 = N18A; ux2 = U18X
    if not (ux1[1] and ux2[1]): bad.append('K')
    if not (p['S'] <= n1 + ux1[0] and p['S'] <= n2 + ux2[0]): bad.append('I20')
    if (not ux1[2] and p['etaS'] != p['S']) or (not ux2[2] and p['eta2S'] != p['S']): bad.append('I6')
    if (group44442(B[:18], n) and p['etaS'] != p['S']) or (group44442(B[:16] + B[18:], n) and p['eta2S'] != p['S']): bad.append('I2')
    if not live5g(B, n):
        kx['multisets B without a live level of 5 (clause V5)'] += 1; upd('Bad outside F0 when no level of 5 is live for B (at most 31872)', p['BAD'], (B, n)); upd('S when no level of 5 is live for B (at most 32)', p['S'], (B, n))
        if not (Y == 0 and p['NP'] == p['E'] and p['NP'] <= 128 and p['S'] <= 32 and p['BAD'] <= 31872): bad.append('V5')
    if not ux1[2] or not ux2[2]: kx["multisets with no live level of 5 for A or for A' (clause I6)"] += 1
    if group44442(B[:18], n) or group44442(B[:16] + B[18:], n): kx["multisets with A or A' one full group (4,4,4,4,2) (clause I2)"] += 1
    if ux1[0] or ux2[0]: kx["multisets where A or A' has a signing without a least divisor"] += 1; upd("signings without a least divisor in A or A' (Exc)", max(ux1[0], ux2[0]), (B, n)); upd("S when A or A' has a signing without a least divisor", p['S'], (B, n))
    if not p['injS']: kx["multisets where eta or eta' is not injective on S"] += 1; upd("S - (number of different eta), or the same for eta'", max(p['S'] - p['etaS'], p['S'] - p['eta2S']), (B, n))
    upd("S - min(N'(A), N'(A')) (positive: the conclusion of the first Lemma I20 fails)", p['S'] - min(n1, n2), (B, n))
    for ea in (ea1, ea2):
        if not (ea[0] <= 32 and ea[2] <= 8 and (ea[2] == 0 or ea[1] == 0)): bad.append('N18a')
    if g5 is not None:
        q_ = 5 ** g5[0]
        for nn, ea, sub in ((n1, ea1, B[:18]), (n2, ea2, B[:16] + B[18:])):
            szs = list(Counter(b % q_ for b in sub).values())
            if len(set(z % 2 for z in szs)) == 2:
                if not nn - ea[0] <= 2: bad.append('F4')
                upd("N'(A) - E(A) for a sub-multiset of eighteen with classes of both parities (F.4: at most 2)", nn - ea[0], (B, n))
            elif len(szs) == 5:
                if not nn - ea[0] <= 512: bad.append('F3')
                upd("N'(A) - E(A) for a sub-multiset of eighteen with five even classes (F.3: at most 512)", nn - ea[0], (B, n))
    upd('E(A) or E(A\') (T18: at most 32)', max(ea1[0], ea2[0]), (B, n)); upd('EX(A) or EX(A\'): signings of E bad at no power of 7 (T18: at most 8)', max(ea1[2], ea2[2]), (B, n))
    if ea1[2] > 0 or ea2[2] > 0: kx['multisets with EX(A) or EX(A\') not empty'] += 1; upd('S when EX(A) or EX(A\') is not empty', p['S'], (B, n)); upd('S outside Q5 when EX(A) or EX(A\') is not empty (case a)', out5 if case == 'a' else 0, (B, n))
    if p['S'] > 544: hyp['HS'] += 1; print('HYPFAIL HS', B, n, p, n1, n2, st, flush=True)
    for b_ in bad: fails[b_] += 1
    if bad: print('FAIL', bad, tname, B, n, p, st, flush=True)
    r = cases.setdefault((case, c['split']), Counter()); r['count'] += 1
    for k_, v_ in (('BAD', p['BAD']), ('S', p['S']), ('W', p['W']), ('XW', p['XW']), ('Y', Y), ('NP', p['NP']), ('E', p['E']), ("S+4Y+N'", p['S'] + 4 * Y + p['NP']), ("N'(A)", n1), ("N'(A')", n2)): r[k_] = max(r[k_], v_)
    upd('BAD (at most 34434)', p['BAD'], (B, n, p, st)); upd('E (HE: at most 128)', p['E'], (B, n, st)); upd('Y (at most 18)', Y, (B, n, p, st)); upd('S (HU: at most 544)', p['S'], (B, n, st))
    upd('XW - bound of the row', p['XW'] - ROW[c['split']] - Y, (B, n, c)); upd("N'(A) (T18: at most 544)", max(n1, n2), (B, n))
    if c['split'] in ((6, 6, 4), (10, 4, 2), (12, 2, 2)): upd('XW in the row %s (bound %d)' % (c['split'], ROW[c['split']]), p['XW'] - Y, (B, n))
print('mode %s seed %d: multisets counted exactly: %d; failures of asserted clauses: %s; failures of hypotheses: %s; seconds %.0f' % (mode, seed, cnt, dict(fails), dict(hyp), time.time() - t0))
print('T18 Lemma N18 (a) on A and A\' (asserted as clause N18a):', dict(kx))
print('by case (a: C misses a class of the full group (4,4,4,4,4); b1: P and P\' in two different classes; b2: a pair over two classes; other: B not such a group) and 3-split of C: number and largest values')
for k_ in sorted(cases, key=str): print('  ', k_, dict(cases[k_]))
for k_ in sorted(mx): print('largest %s: %d at %s' % (k_, mx[k_][0], mx[k_][1]))
