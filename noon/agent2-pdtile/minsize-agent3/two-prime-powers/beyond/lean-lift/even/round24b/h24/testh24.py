"""H24: random and built multisets of twenty-four elements by families; every clause of the text ASSERTED on exact counts
(h24lib.check).   usage: testh24.py SECONDS SEED FAMILY MODULUS      FAMILY = exc | M | Eplus | C | top | rand"""
import sys, time, random
from collections import Counter, defaultdict
import h24lib, tabh24 as tab
SEC = float(sys.argv[1]); SEED = int(sys.argv[2]); FAM = sys.argv[3]; n = int(sys.argv[4])
rng = random.Random(SEED)
a5 = h24lib.v5(n); q7 = 49 if n % 49 == 0 else (7 if n % 7 == 0 else 1); q11 = 11 if n % 11 == 0 else 1; q13 = 13 if n % 13 == 0 else 1
assert n == 5 ** a5 * q7 * q11 * q13 and a5 >= 2
BY = defaultdict(list)
for S, info in tab.INFO.items(): BY[info['case']].append(S)
def compose5(size):
    """five positive sizes with the sum given"""
    if size >= 10 and size % 2 == 0 and rng.random() < 0.6:
        s = [2] * 5
        for _ in range((size - 10) // 2): s[rng.randrange(5)] += 2
        return s
    s = [1] * 5
    for _ in range(size - 5):
        s[rng.randrange(5) if rng.random() < 0.5 else 0] += 1
    return s
def higher(size, depth):
    """the digits above level i of the elements of one class"""
    if depth == 0: return [0] * size
    r = rng.random()
    if r < 0.45 or size == 1: return [rng.randrange(5 ** depth)] * size
    if r < 0.8 and size >= 5:
        out = []
        for s, dg in zip(compose5(size), rng.sample(range(5), 5)): out += [dg + 5 * h for h in higher(s, depth - 1)]
        return out
    cl = rng.sample(range(5), rng.randint(1, 2)); l = [rng.choice(cl) for _ in range(size)]
    if rng.random() < 0.5: l = [l[t // 2 * 2] for t in range(size)]
    return l
def five_part(S, i):
    """residues modulo 5^a5 with the structure S at level i; a list of classes (lists of residues), or None"""
    full, lam, g = S; groups = [list(t) for t in full]
    lamc = list(lam); rng.shuffle(lamc); og = [[u] for u in lamc[:g]]
    for u in lamc[g:]: rng.choice([x for x in og if len(x) < 4]).append(u)
    groups += og; npre = 5 ** (i - 1)
    if len(groups) > npre: return None
    r = rng.random()
    if len(groups) <= 5 and i >= 2 and r < 0.4:            # the groups in different classes modulo 5
        d1 = rng.sample(range(5), len(groups)); pres = [d + 5 * rng.randrange(npre // 5) for d in d1]
    elif i >= 3 and r < 0.7:                                # the groups in one class modulo 5
        d1 = rng.randrange(5); pres = [d1 + 5 * x for x in rng.sample(range(npre // 5), len(groups))] if len(groups) <= npre // 5 else rng.sample(range(npre), len(groups))
    else: pres = rng.sample(range(npre), len(groups))
    classes = []
    for grp, pre in zip(groups, pres):
        for size, dg in zip(grp, rng.sample(range(5), len(grp))):
            base = pre + npre * dg
            classes.append([base + 5 ** i * h for h in higher(size, a5 - i)])
    return classes
def seven_part(classes, mode):
    """a residue modulo 7 for every element, class by class"""
    out = []
    few = rng.sample(range(7), rng.randint(1, 3))
    r0 = rng.randrange(7)
    for c in classes:
        k = len(c)
        if mode == 'few': l = [rng.choice(few) for _ in range(k)]
        elif mode == 'class': l = [rng.choice(few)] * k
        elif mode == 'pairs':
            l = []
            for _ in range(k // 2): l += [rng.choice(few)] * 2
            if k % 2: l.append(r0)
        elif mode == 'seven':                              # as near (2^7) with one element as the size allows: 14 = (2^7); 13 = (2^6) and r0; 1 = r0
            if k == 14: l = [t // 2 for t in range(14)]
            elif k == 13: l = [r0] + [x for x in range(7) if x != r0 for _ in range(2)]
            elif k == 3: l = [r0] * 3 if rng.random() < 0.5 else [r0] + [rng.choice(few)] * 2
            elif k % 2 == 1: l = [r0] + [x for _ in range(k // 2) for x in [rng.choice(few)] * 2]
            else: l = [x for _ in range(k // 2) for x in [rng.choice(few)] * 2]
        out.append(l)
    return out
TOP7 = [4, 4, 4, 4, 4, 2, 2]; L11 = [4] + [2] * 10
def by_sizes(sizes, p):
    cls = rng.sample(range(p), len(sizes)); out = []
    for c, s in zip(cls, sizes): out += [c] * s
    rng.shuffle(out); return out
def second7(r7):
    """on a modulus with 49: the second digit of 7 (none; one of two at random; or the classes modulo 7 of at least seven elements spread over the seven digits)"""
    if q7 != 49: return r7
    r = rng.random()
    if r < 0.4: return r7
    if r < 0.7:
        dd = rng.sample(range(7), 2); return [y + 7 * rng.choice(dd) for y in r7]
    cnt = {}; out = []
    for y in r7:
        cnt[y] = cnt.get(y, 0) + 1; out.append(y + 7 * ((cnt[y] - 1) % 7))
    return out
def third13():
    if q13 == 1 or rng.random() < 0.5: return [0] * 24
    if rng.random() < 0.5: return by_sizes(rng.choice([[12] + [1] * 12, [10, 3] + [1] * 11, [14] + [1] * 10, [22, 2], [12, 12]]), 13)
    cl = rng.sample(range(13), 2); return [rng.choice(cl) for _ in range(24)]
def crt(r5, r7, r11, r13=None):
    m5 = 5 ** a5; out = []
    if r13 is None: r13 = third13() if len(r5) == 24 else [0] * len(r5)
    if len(r5) == 24: r7 = second7(r7)
    for x, y, z, w in zip(r5, r7, r11, r13):
        v = next(t for t in range(x, n, m5) if t % q7 == y % q7 and t % q11 == z % q11 and t % q13 == w % q13); out.append(v)
    return sorted(out)
EXC = [(((15, 1, 1, 1, 1), (1, 1, 1, 1, 1)), (), 0), (((13, 3, 1, 1, 1), (1, 1, 1, 1, 1)), (), 0), (((13, 1, 1, 1, 1), (3, 1, 1, 1, 1)), (), 0),
       (((13, 1, 1, 1, 1), (1, 1, 1, 1, 1)), (2,), 1), (((1, 1, 1, 1, 1), (1, 1, 1, 1, 1)), (14,), 1), (((2, 2, 2, 2, 2),), (14,), 1)]
def top_multiset():
    while True:
        classes = five_part((((6, 4, 4, 4, 4),), (2,), 1), 2)
        if classes is not None: break
    return crt([x for c in classes for x in c], by_sizes(TOP7, 7), by_sizes(L11, 11))
B0 = top_multiset() if FAM == 'walk' else None
def grid_part(S):
    """level 3 on a modulus with 125: the groups in different classes modulo 25, at most four classes in each group of the levels 1 and 2
    (so no lower level is live); no further digits"""
    full, lam, g = S; groups = [list(t) for t in full]
    lamc = list(lam); rng.shuffle(lamc); og = [[u] for u in lamc[:g]]
    for u in lamc[g:]: rng.choice([x for x in og if len(x) < 4]).append(u)
    groups += og; assert len(groups) <= 16 and a5 == 3
    pres = rng.sample([a + 5 * b for a in range(4) for b in range(4)], len(groups))
    classes = []
    for grp, pre in zip(groups, pres):
        for size, dg in zip(grp, rng.sample(range(5), len(grp))): classes.append([pre + 25 * dg] * size)
    return classes
ALLQ = [S for S in sorted(tab.INFO, reverse=True) if tab.INFO[S]['case'] != 'heavy'] if FAM == 'all' else []
PARTP, PARTQ = (int(x) for x in sys.argv[5].split('/')) if len(sys.argv) > 5 else (0, 1)
ALLQ = ALLQ[PARTP::PARTQ]
NALL = len(ALLQ)
def gen():
    if FAM == 'all':
        # every structure of the table that is not heavy, once, at level 3 with no live level below
        S = ALLQ.pop(); classes = grid_part(S); mode = rng.choice(['seven', 'pairs', 'few', 'class'])
        r7 = by_sizes(TOP7, 7) if rng.random() < 0.15 else [x for l in seven_part(classes, mode) for x in l]
        return crt([x for c in classes for x in c], r7, by_sizes(L11, 11) if (q11 > 1 and rng.random() < 0.5) else [0] * 24), S
    while True:
        if FAM == 'exc': S = rng.choice(EXC); mode = rng.choice(['seven', 'seven', 'seven', 'pairs', 'few'])
        elif FAM == 'M':
            S = rng.choice(BY['M']) if rng.random() < 0.6 else max(rng.sample(BY['M'], 6), key=lambda s: tab.INFO[s]['P'])
            mode = rng.choice(['seven', 'pairs', 'few', 'class'])
        elif FAM == 'e14':
            # (2,2,2,2,2) with a class of fourteen at level 2, further digits of 5 above it (Statement 3 (e) and (e'))
            S = (((2, 2, 2, 2, 2),), (14,), 1); mode = rng.choice(['seven', 'seven', 'pairs', 'few', 'class'])
        elif FAM == 'Eplus':
            S = rng.choice(BY['E+']) if rng.random() < 0.5 else max(rng.sample(BY['E+'], 6), key=lambda s: tab.INFO[s]['P'])
            mode = rng.choice(['seven', 'pairs', 'few', 'class'])
        elif FAM in ('C', 'V'):
            S = rng.choice(BY[FAM]) if rng.random() < 0.5 else max(rng.sample(BY[FAM], 5), key=lambda s: tab.INFO[s]['P'])
            mode = rng.choice(['seven', 'pairs', 'few', 'class'])
        elif FAM == 'c5':
            # the two structures of Lemma C5 at level 2, the five groups in five classes modulo 5 (level 1 is live), residues modulo 7
            # made for the signings at 5.7: the group (1^5) in five residues, every class of two in the two others
            S = rng.choice(BY['C5']); full, lam, g = S
            d1 = rng.sample(range(5), 5); res7 = rng.sample(range(7), 7); r5 = []; r7 = []
            groups = [list(t) for t in full] + [[u] for u in lam]
            for grp, pre in zip(groups, d1):
                for size, dg in zip(grp, rng.sample(range(5), len(grp))):
                    r5 += [pre + 5 * dg + 25 * rng.randrange(5 ** (a5 - 2))] * size
                if grp == [1, 1, 1, 1, 1] and (full[0] == (1, 1, 1, 1, 1) or rng.random() < 0.9): r7 += res7[:5]
                elif grp == [2]: r7 += res7[5:]
                elif grp == [9, 1, 1, 1, 1]:
                    m = rng.random()
                    if m < 0.5: r7 += [res7[0]] * 9 + res7[1:5]                       # with a class of two: (9,1^6) at 7
                    elif m < 0.75: r7 += [res7[5]] * 5 + [res7[6]] * 4 + [rng.choice(res7) for _ in range(4)]
                    else: r7 += [rng.choice(res7[:3]) for _ in range(13)]
                elif grp == [10]:
                    m = rng.random()
                    if m < 0.5: r7 += [res7[5]] * 5 + [res7[6]] * 5
                    elif m < 0.75: r7 += [res7[5]] * 3 + [res7[6]] * 3 + [rng.choice(res7[:5])] * 2 + [rng.choice(res7[:5])] * 2
                    else: r7 += [rng.choice(res7[4:]) for _ in range(10)]
                else: r7 += [rng.choice(res7) for _ in range(sum(grp))]
            if rng.random() < 0.15: r7 = [rng.choice(res7[:3]) for _ in range(24)]
            return crt(r5, r7, by_sizes(L11, 11) if rng.random() < 0.3 else [0] * 24), S
        elif FAM == 'clow':
            # case C, five groups, among them a group (1^5) and a class of two, at level 2 with the five groups in five classes modulo 5
            # (level 1 is live and has sizes of both parities); residues modulo 7: the group (1^5) in five residues, the other odd full
            # group with all but four of its elements in the first of them and four in the others, the even groups in the two residues left, an odd number of each group in each of the two
            cand = [t for t in BY['C'] if len(t[0]) == 2 and (1, 1, 1, 1, 1) in t[0] and t[2] == 3 and len(t[1]) == 3 and min(t[1]) == 2]
            S = rng.choice(cand); full, lam, g = S
            d1 = rng.sample(range(5), 5); res7 = rng.sample(range(7), 7); r5 = []; r7 = []
            groups = [list(t) for t in full] + [[u] for u in lam]
            for grp, pre in zip(groups, d1):
                for size, dg in zip(grp, rng.sample(range(5), len(grp))):
                    r5 += [pre + 5 * dg + 25 * rng.randrange(5 ** (a5 - 2))] * size
                o = sum(grp)
                if grp == [1, 1, 1, 1, 1]: r7 += res7[:5]
                elif len(grp) == 5: r7 += [res7[0]] * (o - 4) + res7[1:5]
                else:
                    a = o // 2 if (o // 2) % 2 else o // 2 - 1          # an odd number of the group in each of the two residues
                    r7 += [res7[5]] * a + [res7[6]] * (o - a)
            if rng.random() < 0.25: r7[rng.randrange(24)] = rng.choice(res7)
            return crt(r5, r7, by_sizes(L11, 11) if rng.random() < 0.3 else [0] * 24), S
        elif FAM == 'top':
            S = rng.choice([s for s in BY['E24'] if tab.INFO[s]['bound'] >= 15000]) if rng.random() < 0.6 else (((6, 4, 4, 4, 4),), (2,), 1)
            mode = 'top'
        elif FAM == 'rand':
            cl = rng.sample(range(5 ** a5), rng.randint(2, 9)); l = [rng.choice(cl) for _ in range(24)]
            if rng.random() < 0.5: l = [l[t // 2 * 2] for t in range(24)]
            r7 = [rng.choice(rng.sample(range(7), 3)) for _ in range(24)] if rng.random() < 0.3 else by_sizes(rng.choice([[15, 4, 1, 1, 1, 1, 1], [18, 1, 1, 1, 1, 1, 1], TOP7, [13, 6, 1, 1, 1, 1, 1], [8, 8, 8]]), 7)
            return crt(l, r7, by_sizes(L11, 11) if rng.random() < 0.5 else [0] * 24), None
        elif FAM == 'walk':
            # the multiset of Statement 5 (d) (or its like on this modulus) with one to three elements moved
            B = list(B0)
            for _ in range(rng.randint(1, 3)):
                j = rng.randrange(24); r = rng.random(); m5 = 5 ** a5
                if r < 0.25: B[j] = rng.randrange(n)
                elif r < 0.5: B[j] = B[rng.randrange(24)]
                else:
                    x, y, z = B[j] % m5, B[j] % q7, B[j] % q11; r2 = rng.random()
                    if r2 < 0.5: x = rng.randrange(m5) if rng.random() < 0.5 else B[rng.randrange(24)] % m5
                    elif r2 < 0.75: y = rng.randrange(q7)
                    else: z = rng.randrange(q11)
                    B[j] = crt([x], [y], [z], [B[j] % q13])[0]
            return sorted(B), None
        else: raise SystemExit('family?')
        i = 2 if FAM == 'e14' else rng.randint(2, a5)
        classes = five_part(S, i)
        if classes is None: continue
        r5 = [x for c in classes for x in c]
        if mode == 'top' or (FAM in ('M', 'Eplus', 'C', 'V') and rng.random() < 0.15): r7 = by_sizes(TOP7, 7)
        elif FAM in ('C', 'M', 'V') and rng.random() < 0.15: r7 = by_sizes(rng.choice([[15, 4, 1, 1, 1, 1, 1], [18, 1, 1, 1, 1, 1, 1], [13, 6, 1, 1, 1, 1, 1], [16, 3, 1, 1, 1, 1, 1]]), 7)
        else: r7 = [x for l in seven_part(classes, mode) for x in l]
        r11 = by_sizes(L11, 11) if (mode == 'top' or rng.random() < 0.3) else [0] * 24
        return crt(r5, r7, r11), S
t0 = time.time(); seen = Counter(); mx = defaultdict(int); mxB = {}; mxt = defaultdict(int); mxh = defaultdict(int); hit = Counter(); beyond = defaultdict(int); k = 0
tppseen = defaultdict(int); tpponly = defaultdict(int); smx = defaultdict(int); mixseen = defaultdict(int); cstat = Counter(); estat = Counter()
while time.time() - t0 < SEC and (FAM != 'all' or ALLQ):
    B, S = gen(); o = h24lib.check(B, n); k += 1; c = o['case']; seen[c] += 1
    if FAM == 'all': assert o['struct'] == S and o['i'] == 3 and o['live5'] == [3] and c == tab.INFO[S]['case'], ('all', S, o['struct'], o['i'], o['live5'])
    if S is not None and o['struct'] == S: hit[c] += 1
    if o['NP'] > mx[c]: mx[c] = o['NP']; mxB[c] = B
    if o['struct'] is not None: smx[o['struct']] = max(smx[o['struct']], o['NP'])
    mxt[c] = max(mxt[c], o['tpp']); mxh[c] = max(mxh[c], o['high'])
    if 'beyond' in o: beyond[c] = max(beyond[c], o['beyond'])
    if 'mix' in o: mixseen[o['struct']] = max(mixseen[o['struct']], o['mix'])
    if 'highlive' in o:
        estat['n'] += 1; estat['with'] += (1 if o['high'] else 0); estat['live'] = max(estat['live'], o['highlive']); estat['all'] = max(estat['all'], o['high'])
        if o['struct'] == (((2, 2, 2, 2, 2),), (14,), 1): estat['n14'] += 1; estat['np14'] = max(estat['np14'], o['NP'])
    if 'mixC' in o:
        cstat['n'] += 1; cstat['low'] += (1 if o['below'] else 0); cstat['mix'] = max(cstat['mix'], o['mixC'])
        if not o['below']: cstat['nolow'] = max(cstat['nolow'], o['NP'])
    if o['struct'] in [e for e in EXC]:
        tppseen[o['struct']] = max(tppseen[o['struct']], o['tpp']); tpponly[o['struct']] = max(tpponly[o['struct']], o['tpp_only'])
if FAM == 'walk': print('the start of the walk: B0 = %s' % B0)
print('family %s on Z_%d, seed %d: %d multisets checked, no assertion failed; by the case found: %s; with the structure aimed at as the lowest level with a signing: %s' % (FAM, n, SEED, k, dict(seen), dict(hit)))
for c in sorted(mx):
    print('   case %s: the largest |N\'| %d ; the largest |T\'\'(B, i)| %d ; the largest number at higher levels of 5 outside F_0 %d%s ; B = %s' % (c, mx[c], mxt[c], mxh[c], (' ; the largest |N\'| - Tool 1: %d' % beyond[c]) if c in beyond else '', mxB[c]))
for S in tppseen: print('   exception %s: the largest |T\'\'| met %d (not in A(B): %d)' % (tab.name(*S), tppseen[S], tpponly[S]))
for S in mixseen: print('   structure %s: the largest number of signings outside F_0 at divisors with the lower live level of 5 met %d (allowed: %d)' % (tab.name(*S), mixseen[S], tab.INFO[S]['MIX']))
if FAM == 'top':
    for S in sorted(smx, key=lambda t: -tab.INFO[t]['bound'])[:12]:
        print('   structure %s: bound %d ; the largest |N\'| met %d%s' % (tab.name(*S), tab.INFO[S]['bound'], smx[S], ' (the bound is met)' if smx[S] == tab.INFO[S]['bound'] else ''))
if FAM == 'all': print('   family all: %d of the %d structures of the table that are not heavy were built, each once, at level 3 of 5 with no other live level; for each the program asserted that level 3 is the lowest level with a pure signing, that its structure is the one built, and its case' % (k, NALL))
if cstat['n']: print('   case C, Statement 4c: %d multisets, %d of them with a live level of 5 below i; the largest number of signings outside F_0 at divisors with a lower live level of 5: %d ; the largest |N\'| without a live level below: %d' % (cstat['n'], cstat['low'], cstat['mix'], cstat['nolow']))
if estat['n']: print("   case E+, Statement 3 (e) and (e'): %d multisets, %d of them with a signing outside F_0 at a divisor with a higher exponent of 5; the largest number of such signings at divisors with a LIVE higher level of 5: %d ; at all higher exponents of 5: %d ; of the structure (2^5) with a class of fourteen: %d multisets, the largest |N'| %d" % (estat['n'], estat['with'], estat['live'], estat['all'], estat['n14'], estat['np14']))
