"""Role O21.  Test of the statements outside the setting M for twenty-one elements (Lemma L21, Lemma B21, Lemma D21,
Lemma S21, Lemma C21, Theorem O, Corollary P; this is test_o21.py with the families c133, lev11, d20b, picred and the assertions of Lemma C21 and of Corollary P added) on multisets counted exactly over all signings (lib19, a copy of T19's counter by slices; the
exact set of bad signings divisor by divisor).  Form taken from T19's test_c19.py; generators written here, except
ref17.random_tree_multiset (T17's, copied by T19).   usage: test_o21.py SEED SECONDS [FAMILY]
Families: tree (random trees at every prime), pic (the brief's multiset, reduced to a divisor of its modulus, with
one structure spoiled), kind (single structures or near ones at each prime, level 1), lev7 (two live levels of 7:
the four structures of Lemma L21 and the two that carry nothing), ns7 (a full group of 7 without a single element,
all shapes of 21 = seven sizes of at least 2; and (2^7) with (1^7) at one level), d20 (3-split (19,1,1), heavy at
5, the twenty elements D rich at 7 or at 5), c133 (3-split (19,1,1), heavy at 5, the classes (13,3,1^5) modulo 7,
single structures or near ones at 11, 13, 17, 19; S_3 and S_5 mostly inside the class of thirteen), lev11 (two live
levels of 11 on a modulus with 121: the classes (11,1^10) modulo 11 and the class of eleven in eleven classes modulo
121), d20b (3-split (19,1,1) on Z_105, the twenty elements D = B less u_2 with one of T20's seven heavy lists of
sizes modulo 5 and classes of even size modulo 7, u_2 mostly in the classes of u_1), picred (the brief's multiset
reduced to a modulus without 3, without 5 or without 7, with at most two residues changed).
After the referee's report (test_o21d.py): the assertions of E1, E2, E3, E4, E6 (the last print lines name them) and
the families h5s7 (3-split (19,1,1), heavy at 5, at 7 one full group with single elements that holds all of B, mostly
(11,5,1^5)), r1533 (3-split (15,3,3); modulo 5 the class of fifteen with one class of three in classes of even size),
ref5 (the referee's multiset on Z_969969, or reduced, with at most two residues changed)."""
import sys, time, random
import numpy as np
import lib19, ref17, setm19, tab21, tab21d
rng = random.Random(int(sys.argv[1])); SECS = float(sys.argv[2]); FAMS = sys.argv[3].split(',') if len(sys.argv) > 3 else ['tree', 'pic', 'kind', 'lev7', 'ns7', 'd20', 'c133', 'lev11', 'd20b', 'picred', 'h5s7', 'r1533', 'ref5']
t0 = time.time(); m = 21
PIC = [2722720, 2858856, 2339337, 4117113, 2066064, 218505, 3403400, 3680250, 2802660, 166335, 4500435, 2545725, 3174930, 1708245, 3061065, 2605845, 553770, 2321550, 2325750, 2589795, 3585945]
L = 4849845
MODS = [3 * 5 * 7 * 11 * 13, 9 * 5 * 7 * 11, 3 * 25 * 7 * 11, 3 * 5 * 49 * 11, 9 * 25 * 7, 3 * 25 * 49, 27 * 5 * 7, 3 * 125 * 7, 5 * 7 * 11 * 13, 25 * 49 * 11, 3 * 5 * 7 * 13 * 17, 3 * 5 * 7 * 17 * 19, 3 * 5 * 7 * 121, 9 * 5 * 7 * 13, 3 * 25 * 7 * 13, 3 * 5 * 343, 3 * 5 * 49 * 13, 3 * 7 * 11 * 13, 3 * 5 * 11 * 13, 9 * 5 * 49]
def live_levels(B, n, q):
    """dict level -> list of full groups as (sizes largest first, R)"""
    out = {}; a = lib19.factor(n).get(q, 0)
    for i in range(1, a + 1):
        fulls = []
        for g in lib19.classes(B, q ** (i - 1)).values():
            sub = {}
            for t in g: sub.setdefault(B[t] % q ** i, []).append(t)
            if len(sub) == q: fulls.append((tuple(sorted((len(c) for c in sub.values()), reverse=True)), len(B) - len(g)))
        if fulls: out[i] = fulls
    return out
def pieces(B, n, with3=False, j0=None):
    """'N': bad at some divisor prime to 3; q: N_q(B), bad at some e > 1 prime to 3 with all levels live for B and
    largest prime q; 'pure5': level -> bad at 5^i (i live); 'L7': level l' -> bad at some 7^l' 5^k with all levels
    live; 'Lq': for q >= 11, level -> bad at some e with all levels live, largest prime q, q^level || e;
    'all': bad at some divisor of n (only with3)."""
    f = lib19.factor(n); A = lib19.signs(len(B)); Z = np.zeros(A.shape[0], bool)
    live = {q: live_levels(B, n, q) for q in f if q != 3}
    out = {'N': Z.copy(), 'pure5': {}, 'live': live, 'L7': {}, 'Lq': {}, 'all': Z.copy(), 'II': Z.copy(), 'III': Z.copy()}
    for q in live: out[q] = Z.copy()
    n3 = n // 3 ** f.get(3, 0)
    for d in lib19.divisors(n if with3 else n3):
        ix = lib19.bad_at(B, d, A)
        if ix.size == 0: continue
        out['all'][ix] = True
        if d % 3 == 0:
            v3 = f[3] if d % 3 ** f[3] == 0 else max(k for k in range(1, f[3] + 1) if d % 3 ** k == 0)
            if j0 is not None and v3 == j0: out['II'][ix] = True
            if j0 is not None and v3 > j0: out['III'][ix] = True
            continue
        out['N'][ix] = True
        if d == 1: continue
        fd = lib19.factor(d)
        if all(e in live[q] for q, e in fd.items()):
            q = max(fd); out[q][ix] = True
            if len(fd) == 1 and 5 in fd: v = Z.copy(); v[ix] = True; out['pure5'][fd[5]] = v
            if q == 7: out['L7'].setdefault(fd[7], Z.copy())[ix] = True
            if q >= 11: out['Lq'].setdefault((q, fd[q]), Z.copy())[ix] = True
    return out
T5 = {(tuple(sorted(groups)), R): v for (groups, R), v in tab21.T5_21.items()}
def struct5(fulls, mm):
    if any(len({r % 2 for r in s}) > 1 for s, R in fulls): return None
    return (tuple(sorted(s for s, R in fulls)), mm - sum(sum(s) for s, R in fulls))
def setres(B, n, i, q, r):
    m2 = n // q
    B[i] = lib19.crt([r % q, B[i] % m2], [q, m2]) if m2 > 1 else r % q
def single_digits(p, S, big=None):
    """residues modulo p: the elements of S (p - 1 of them) alone in p - 1 classes, the others in one class"""
    cls = rng.sample(range(p), p); res = {t: cls[0] for t in range(m)}
    for k, s in enumerate(S): res[s] = cls[k + 1]
    return res
def comp(total, k, low):
    parts = [low] * k
    for _ in range(total - low * k): parts[rng.randrange(k) if rng.random() < 0.6 else 0] += 1
    return parts
def by_sizes(p, sizes, order=None):
    order = order or rng.sample(range(m), m); cls = rng.sample(range(p), len(sizes)); res = {}; pos = 0; blocks = []
    for c, s in zip(cls, sizes):
        for t in order[pos:pos + s]: res[t] = c
        blocks.append(order[pos:pos + s]); pos += s
    return res, blocks
def gen(fam):
    if fam == 'tree':
        n = rng.choice(MODS); return ref17.random_tree_multiset(rng, m, n, heavy_bias=rng.choice([0.3, 0.6, 0.9])), n
    if fam == 'pic':
        n = 105 * rng.choice([1, 11, 13, 11 * 13, 11 * 13, 11 * 13 * 17, 11 * 17, 13 * 17 * 19, 11 * 13 * 17 * 19]); B = [b % n for b in PIC]
        for _ in range(rng.choice([1, 1, 2, 3])):
            p = rng.choice([3, 5, 7, 7, 5, 3] + [q for q in (11, 13) if n % q == 0]); t = rng.randrange(m)
            setres(B, n, t, p, B[rng.randrange(m)] % p if rng.random() < 0.8 else rng.randrange(p))
        return B, n
    if fam == 'kind':
        ps = [3, 5, 7] + rng.choice([[], [11], [11, 13], [13], [11, 13, 17], [17, 19]]); cols = []
        if rng.random() < 0.15: ps.remove(rng.choice([3, 5, 7]))
        for p in ps:
            r = rng.random()
            if r < 0.55: res = single_digits(p, rng.sample(range(m), p - 1))
            elif r < 0.8 and m - p - 1 >= 1: res, _ = by_sizes(p, [m - p - 1, 3] + [1] * (p - 2))
            elif r < 0.9 and m - p - 3 >= 1: res, _ = by_sizes(p, [m - p - 3, 5] + [1] * (p - 2))
            else: res = {t: rng.randrange(p) for t in range(m)}
            cols.append(res)
        n = 1
        for p in ps: n *= p
        return [lib19.crt([c[t] for c in cols], ps) for t in range(m)], n
    if fam == 'lev7':
        # level 1 of 7: one of six lists of classes; level 2: the class of at least seven is split, the others mostly not
        kind = rng.choice(['9', '74', '72+2', '2^7+7', '83', '733', '9', '74'])
        sizes = {'9': [9, 2, 2, 2, 2, 2, 2], '74': [7, 4, 2, 2, 2, 2, 2], '83': [8, 3, 2, 2, 2, 2, 2], '733': [7, 3, 3, 2, 2, 2, 2]}.get(kind)
        with3 = rng.random() < 0.3; n = 49 * 5 * (3 if with3 else 1); order = rng.sample(range(m), m); r49 = {}; r5 = {}
        if kind == '72+2':
            # modulus 343: modulo 7 one class of 19 and one of 2 (not full); modulo 49 the 19 in (7,2^6); modulo 343 the seven split
            n = 343 * 5; big, two = order[:19], order[19:]; c0, c1 = rng.sample(range(7), 2); d = rng.sample(range(7), 7)
            blocks = [big[:7]] + [big[7 + 2 * j:9 + 2 * j] for j in range(6)]
            for j, bl in enumerate(blocks):
                for t in bl: r49[t] = c0 + 7 * d[j] + 49 * (0 if rng.random() < 0.9 else rng.randrange(7))
            for k, t in enumerate(blocks[0]): r49[t] = c0 + 7 * d[0] + 49 * k
            x = rng.randrange(49)
            for t in two: r49[t] = c1 + 7 * (x if rng.random() < 0.9 else rng.randrange(49))
            blocks.append(two)
        elif kind == '2^7+7':
            n = 343 * 5; big, seven = order[:14], order[14:]; c0, c1 = rng.sample(range(7), 2); d = rng.sample(range(7), 7)
            blocks = [seven] + [big[2 * j:2 * j + 2] for j in range(7)]
            for j in range(7):
                for t in blocks[j + 1]: r49[t] = c0 + 7 * d[j] + 49 * (0 if rng.random() < 0.9 else rng.randrange(7))
            y = rng.randrange(7)
            for k, t in enumerate(seven): r49[t] = c1 + 7 * y + 49 * k
        else:
            cls = rng.sample(range(7), 7); blocks = []; pos = 0
            for c, s in zip(cls, sizes):
                bl = order[pos:pos + s]; pos += s; blocks.append(bl); dg = rng.randrange(7)
                for t in bl: r49[t] = c + 7 * (dg if rng.random() < 0.92 else rng.randrange(7))
            star = blocks[0]; digs = rng.sample(range(7), 7)
            for k, t in enumerate(star): r49[t] = cls[0] + 7 * (digs[k] if k < 7 else digs[0] if rng.random() < 0.8 else rng.randrange(7))
            if kind == '74' and rng.random() < 0.3:
                a, b = rng.sample(range(7), 2)
                for k, t in enumerate(blocks[1]): r49[t] = cls[1] + 7 * (a if k < 2 else b)
        for bl in blocks:
            c5 = rng.randrange(5)
            for t in bl: r5[t] = c5 if rng.random() < 0.93 else rng.randrange(5)
        q7 = n // 5 // (3 if n % 3 == 0 else 1); ms = [q7, 5] + ([3] if n % 3 == 0 else [])
        return [lib19.crt([r49[t], r5[t]] + ([rng.randrange(3)] if n % 3 == 0 else []), ms) for t in range(m)], n
    if fam == 'ns7':
        r = rng.random()
        if r < 0.25:
            n = 49 * 5; order = rng.sample(range(m), m); c0, c1 = rng.sample(range(7), 2); d = rng.sample(range(7), 7); r49 = {}; blocks = []
            for j in range(7):
                bl = order[2 * j:2 * j + 2]; blocks.append(bl)
                for t in bl: r49[t] = c0 + 7 * d[j]
            d2 = rng.sample(range(7), 7)
            for k, t in enumerate(order[14:]): r49[t] = c1 + 7 * d2[k]
            blocks.append(order[14:]); ms = [49, 5]
        else:
            n = 7 * 5 * rng.choice([1, 1, 3]); sizes = [3] * 7 if r < 0.45 else [4, 3, 3, 3, 3, 3, 2] if r < 0.55 else comp(21, 7, 2)
            r49, blocks = by_sizes(7, sizes); ms = [7, 5] + ([3] if n % 3 == 0 else [])
        r5 = {}; allsame = rng.random() < 0.35; c5 = rng.randrange(5)
        for bl in blocks:
            if not allsame: c5 = rng.randrange(5)
            for t in bl: r5[t] = c5 if rng.random() < 0.95 else rng.randrange(5)
        return [lib19.crt([r49[t], r5[t]] + ([rng.randrange(3)] if n % 3 == 0 else []), ms) for t in range(m)], n
    if fam == 'd20':
        # 3-split (19,1,1); heavy at 5; D = B less u_2: modulo 7 classes of even size, or (14,1^6), or (4,4,4,2,2,2,2); 11 at times
        n = 3 * 5 * 7 * rng.choice([1, 1, 11, 13]); order = rng.sample(range(m), m); u1, u2 = order[0], order[1]
        r3 = {t: 0 for t in range(m)}; r3[u1] = 1; r3[u2] = 2
        r5 = single_digits(5, rng.sample(range(m), 4))
        rest = [t for t in order if t != u2]; rng.shuffle(rest); k = rng.random()
        sizes = [14, 1, 1, 1, 1, 1, 1] if k < 0.3 else [4, 4, 4, 2, 2, 2, 2] if k < 0.5 else [2 * x for x in comp(10, 7, 1)] if k < 0.8 else comp(20, 7, 1)
        cls = rng.sample(range(7), 7); r7 = {}; pos = 0
        for c, s in zip(cls, sizes):
            for t in rest[pos:pos + s]: r7[t] = c
            pos += s
        r7[u2] = r7[u1] if rng.random() < 0.5 else rng.randrange(7)
        cols = [r3, r5, r7]; ps = [3, 5, 7]
        for q in (11, 13):
            if n % q == 0:
                cols.append(single_digits(q, rng.sample(range(m), q - 1)) if rng.random() < 0.6 else {t: rng.randrange(q) for t in range(m)}); ps.append(q)
        return [lib19.crt([c[t] for c in cols], ps) for t in range(m)], n
def gen_c133():
    ps = [3, 5, 7] + rng.choice([[], [11], [11, 13], [13], [11, 13, 17], [11, 13, 17, 19], [17], [11, 17]]); n = 1
    for p in ps: n *= p
    order = rng.sample(range(m), m); r7, blocks = by_sizes(7, [13, 3, 1, 1, 1, 1, 1], order)
    pool = blocks[0] if rng.random() < 0.7 else list(range(m)); six = rng.sample(pool, 6)
    if rng.random() < 0.15: six[0] = rng.choice(blocks[1])
    S3, S5 = six[:2], six[2:]
    r3 = {t: 0 for t in range(m)}; r3[S3[0]] = 1; r3[S3[1]] = 2
    cols = [r3, single_digits(5, S5), r7]
    for q in ps[3:]:
        r = rng.random(); avoid = set(S3) | set(S5) if rng.random() < 0.7 else set()
        cand = [t for t in range(m) if t not in avoid]
        if r < 0.75 and len(cand) >= q - 1: cols.append(single_digits(q, rng.sample(cand, q - 1)))
        elif r < 0.9 and m - q - 1 >= 1: cols.append(by_sizes(q, [m - q - 1, 3] + [1] * (q - 2))[0])
        else: cols.append({t: rng.randrange(q) for t in range(m)})
    return [lib19.crt([c[t] for c in cols], ps) for t in range(m)], n
def gen_lev11():
    ps = [121] + rng.choice([[5], [3, 5], [3, 7], [5, 7], [3, 5, 7]]); n = 1
    for p in ps: n *= p
    order = rng.sample(range(m), m); c = rng.sample(range(11), 11); d = rng.sample(range(11), 11); r121 = {}
    for k, t in enumerate(order[:11]): r121[t] = c[0] + 11 * d[k]
    for k, t in enumerate(order[11:]): r121[t] = c[k + 1] + 11 * rng.randrange(11)
    cols = [r121]
    for p in ps[1:]:
        if rng.random() < 0.5: cols.append({t: 0 for t in range(m)} if rng.random() < 0.5 else single_digits(p, rng.sample(range(m), p - 1)))
        else: cols.append({t: rng.randrange(p) if rng.random() < 0.3 else 0 for t in range(m)})
    return [lib19.crt([col[t] for col in cols], ps) for t in range(m)], n
def gen_d20b():
    n = 105; order = rng.sample(range(m), m); u1, u2 = order[0], order[1]; rest = [t for t in order if t != u2]
    r3 = {t: 0 for t in range(m)}; r3[u1] = 1; r3[u2] = 2
    def lay(p, sizes):
        rng.shuffle(rest); res = {}; cls = rng.sample(range(p), p); pos = 0
        for cc, sz in zip(cls, sizes):
            for t in rest[pos:pos + sz]: res[t] = cc
            pos += sz
        res[u2] = res[u1] if rng.random() < 0.8 else rng.randrange(p)
        return res
    r5 = lay(5, rng.choice([[4, 4, 4, 4, 4], [4, 4, 4, 4, 4], [6, 4, 4, 4, 2], [6, 6, 4, 2, 2], [8, 4, 4, 2, 2], [8, 6, 2, 2, 2], [10, 4, 2, 2, 2], [12, 2, 2, 2, 2]]))
    r7 = lay(7, rng.choice([[4, 4, 4, 2, 2, 2, 2], [4, 4, 4, 2, 2, 2, 2], [6, 4, 2, 2, 2, 2, 2], [8, 2, 2, 2, 2, 2, 2]]))
    return [lib19.crt([r3[t], r5[t], r7[t]], [3, 5, 7]) for t in range(m)], n
def gen_picred():
    p = rng.choice([3, 5, 7]); ps = [q for q in (3, 5, 7) if q != p] + [11, 13] + rng.choice([[], [17], [17, 19], [19]]); n = 1
    for q in ps: n *= q
    B = [b % n for b in PIC]
    for _ in range(rng.choice([0, 0, 1, 1, 2])):
        q = rng.choice(ps); t = rng.randrange(m); setres(B, n, t, q, B[rng.randrange(m)] % q if rng.random() < 0.8 else rng.randrange(q))
    return B, n
REF5 = [36008, 42679, 64351, 68845, 159901, 254050, 260001, 408163, 479407, 508060, 561478, 612535, 734839, 750127, 756079, 757792, 769510, 833266, 836878, 878476, 879763]
def gen_ref5():
    n = 969969 // rng.choice([1, 1, 19, 17, 17 * 19]); B = [b % n for b in REF5]
    for _ in range(rng.choice([0, 1, 1, 2])):
        q = rng.choice([p for p in (3, 7, 11, 13, 17, 19) if n % p == 0]); t = rng.randrange(m)
        setres(B, n, t, q, B[rng.randrange(m)] % q if rng.random() < 0.8 else rng.randrange(q))
    return B, n
def gen_h5s7():
    ps = [3, 5, 7] + rng.choice([[], [11], [11, 13], [13], [11, 13, 17]]); n = 1
    for p in ps: n *= p
    sizes = rng.choice([[11, 5, 1, 1, 1, 1, 1]] * 4 + [[9, 7, 1, 1, 1, 1, 1], [11, 3, 3, 1, 1, 1, 1], [9, 5, 3, 1, 1, 1, 1], [7, 7, 3, 1, 1, 1, 1], [12, 4, 1, 1, 1, 1, 1], [10, 6, 1, 1, 1, 1, 1], [9, 3, 3, 3, 1, 1, 1]])
    order = rng.sample(range(m), m); r7, blocks = by_sizes(7, sizes, order)
    pool = blocks[0] if rng.random() < 0.7 else list(range(m)); six = rng.sample(pool, 6); S3, S5 = six[:2], six[2:]
    r3 = {t: 0 for t in range(m)}; r3[S3[0]] = 1; r3[S3[1]] = 2
    cols = [r3, single_digits(5, S5), r7]
    for q in ps[3:]:
        avoid = set(S3) | set(S5) if rng.random() < 0.7 else set(); cand = [t for t in range(m) if t not in avoid]
        cols.append(single_digits(q, rng.sample(cand, q - 1)) if rng.random() < 0.8 and len(cand) >= q - 1 else {t: rng.randrange(q) for t in range(m)})
    return [lib19.crt([c[t] for c in cols], ps) for t in range(m)], n
def gen_r1533():
    if rng.random() < 0.5:
        n = 15 * rng.choice([1, 1, 7]); order = rng.sample(range(m), m); c = rng.randrange(5); others = [j for j in range(5) if j != c]; rng.shuffle(others)
        kc, ks = rng.choice([(1, [4, 4, 4, 2]), (3, [4, 4, 2, 2]), (7, [2, 2, 2, 2]), (5, [4, 2, 2, 2]), (1, [6, 4, 2, 2]), (3, [6, 2, 2, 2])])
        r3 = {t: (0 if k < 15 else 1 if k < 18 else 2) for k, t in enumerate(order)}; r5 = {t: c for t in order}; pos = kc
        for j, sz in zip(others, ks):
            for t in order[pos:pos + sz]: r5[t] = j
            pos += sz
        ms = [3, 5] + ([7] if n % 7 == 0 else [])
        return [lib19.crt([r3[t], r5[t]] + ([0] if n % 7 == 0 else []), ms) for t in range(m)], n
    ps = [3, 5] + rng.choice([[], [7], [7], [7, 11]]); n = 1
    for p in ps: n *= p
    order = rng.sample(range(m), m); r3 = {t: (0 if k < 15 else 1 if k < 18 else 2) for k, t in enumerate(order)}
    e18 = order[:18]; rng.shuffle(e18); sizes = rng.choice([[4, 4, 4, 4, 2], [4, 4, 4, 4, 2], [6, 4, 4, 2, 2], [8, 4, 2, 2, 2], [6, 6, 2, 2, 2]]); cls = rng.sample(range(5), 5); r5 = {}; pos = 0
    for c, sz in zip(cls, sizes):
        for t in e18[pos:pos + sz]: r5[t] = c
        pos += sz
    c5 = rng.randrange(5)
    for t in order[18:]: r5[t] = c5 if rng.random() < 0.9 else rng.randrange(5)
    if rng.random() < 0.3: r5 = {t: rng.randrange(5) for t in range(m)}
    cols = [r3, r5]
    for p in ps[2:]: cols.append({t: (0 if rng.random() < 0.8 else rng.randrange(p)) for t in range(m)} if rng.random() < 0.6 else {t: rng.randrange(p) for t in range(m)})
    return [lib19.crt([c[t] for c in cols], ps) for t in range(m)], n
EXTRA = {'c133': gen_c133, 'lev11': gen_lev11, 'd20b': gen_d20b, 'picred': gen_picred, 'h5s7': gen_h5s7, 'r1533': gen_r1533, 'ref5': gen_ref5}
stat = {'e1_heavy': 0, 'e2': 0, 'e2_1151': 0, 'r1533': 0, 'e3_h7': 0, 'e3_not7': 0, 'e6': 0, 'o3_other': 0, 'c21a_any': 0, 'no3': 0, 'no5': 0, 'no7': 0, 'c133_allb': 0, 'c133': 0, 'h5not7_other': 0, 'all': 0, 'fam': {}, 'split': {}, 'inM': 0, 'heavy5': 0, 'heavy7': 0, 'main': 0, 'not5': 0, 'h5not7': 0, 'twolev7': 0, 'nosingle7': 0, 'deep7': {}, 'deep7_zero_structs': 0, 'twolev11': 0, 'D': 0, 'D_E5': 0, 'twofull7': 0, 'shape333': 0}
mx = {'II_1533': 0, 'cnt_1533': 0, 'ND_no5_h7': 0, 'cnt_no5_not7': 0, 'N7_o3_other': 0, 'cnt_o3_other': 0, 'cnt_no3': 0, 'cnt_no5': 0, 'cnt_no7': 0, 'D7_allb': 0, 'ND_allb': 0, 'II_ratio': (0, None), 'III_ratio': (0, None), 'row_ratio': (0, None), 'cnt_c133': 0, 'cnt_h5not7_other': 0, 'D7_c133': 0, 'ND_c133': 0, 'N': 0, 5: 0, 7: 0, 11: 0, 13: 0, 17: 0, 19: 0, 'not5_N5': 0, 'not7_N7': 0, 'ND': 0, 'ND_E5': 0, 'cnt_other_split': 0, 'cnt_not5': 0, 'cnt_h5not7': 0, 'cnt_inM': 0, 'deep7': {}, 'nosingle7': 0, 'best_outside': (0, None, None)}
TAB = {11: tab21.T11_21, 13: tab21.T13_21, 17: tab21.T17_21, 19: tab21.T19_21}
while time.time() - t0 < SECS:
    fam = rng.choice(FAMS); B, n = EXTRA[fam]() if fam in EXTRA else gen(fam); stat['all'] += 1; stat['fam'][fam] = stat['fam'].get(fam, 0) + 1
    assert len(B) == m
    fs0 = setm19.first_split(B, n, 3) if n % 3 == 0 else None
    pc = pieces(B, n, with3=True, j0=fs0[0] if fs0 else None); exact = pc['all']; cnt = 2 * int(exact.sum())
    assert cnt <= 248462, (B, n, cnt)
    for p, bd in ((3, 62702), (5, 198864), (7, 234708)):          # Corollary P with E1 and E3
        if n % p:
            stat['no%d' % p] += 1; mx['cnt_no%d' % p] = max(mx['cnt_no%d' % p], cnt)
            assert cnt <= bd, ('Corollary P', p, B, n, cnt)
    S3, S5, S7 = (setm19.single_structure(B, n, p) if n % p == 0 else None for p in (3, 5, 7))
    h5 = S5 is not None; h7 = S7 is not None; inM = S3 is not None and h5 and h7
    stat['heavy5'] += h5; stat['heavy7'] += h7; stat['inM'] += inM
    if inM: mx['cnt_inM'] = max(mx['cnt_inM'], cnt)
    else:
        assert cnt <= 245760, ('Theorem O', B, n, cnt)
        if cnt > mx['best_outside'][0]: mx['best_outside'] = (cnt, n, sorted(B))
    # Lemma B21
    nN = 2 * int(pc['N'].sum()); assert nN <= tab21.N21, (B, n); mx['N'] = max(mx['N'], nN)
    assert nN <= 62702, ('E1', B, n, nN)
    un = np.zeros(len(exact), bool)
    for q in pc['live']: un |= pc[q]
    assert (un == pc['N']).all(), ('N is not the union of the N_q', B, n)
    assert all(q in (5, 7, 11, 13, 17, 19) for q in pc['live'] if pc['live'][q]), (B, n)
    if pc['live'].get(5):
        n5 = 2 * int(pc[5].sum()); mx[5] = max(mx[5], n5)
        assert n5 <= (48620 if h5 else 38610), (B, n)
        if h5: assert n5 == 48620
        else: mx['not5_N5'] = max(mx['not5_N5'], n5)
        lev = [i for i, v in pc['pure5'].items() if v.any()]; assert len(lev) <= 1, ('two levels of 5', B, n)
        for i, v in pc['pure5'].items():
            key = struct5(pc['live'][5][i], m)
            assert 2 * int(v.sum()) <= (T5[key] if key is not None else 0), ('first tool', B, n, i)
    if pc['live'].get(7):
        n7 = 2 * int(pc[7].sum()); mx[7] = max(mx[7], n7); l = min(pc['live'][7]); fulls = pc['live'][7][l]
        bound = min(tab21.T7_21[(s, R)] for s, R in fulls)
        assert n7 <= bound, ('second tool at 7', B, n, n7, bound)
        first7 = 2 * int(pc['L7'][l].sum()) if l in pc['L7'] else 0
        assert first7 <= min(tab21.T7_21_first[(s, R)] for s, R in fulls), ('first level of 7', B, n)
        if any(1 not in s for s, R in fulls):
            stat['nosingle7'] += 1; mx['nosingle7'] = max(mx['nosingle7'], first7)
            if any(s == (3,) * 7 for s, R in fulls): stat['shape333'] += 1
        if len(fulls) > 1: stat['twofull7'] += 1
        if len(pc['live'][7]) > 1: stat['twolev7'] += 1
        deep = [c for c, v in pc['L7'].items() if c > l and v.any()]          # Lemma L21
        if deep:
            assert len(fulls) == 1 and fulls[0] in tab21.UPPER7 and len(deep) == 1, ('Lemma L21', B, n, fulls, deep)
            dv = 2 * int(pc['L7'][deep[0]].sum()); assert dv <= tab21.UPPER7[fulls[0]], ('Lemma L21', B, n, dv)
            if fulls[0][1] > 0:      # the elements outside the full group form one class modulo 7^l
                g = [t for t in range(m)]; cl7 = lib19.sizes(B, 7 ** l); assert sorted(cl7) == sorted(fulls[0][0] + (fulls[0][1],)), ('Lemma L21, one class outside', B, n)
            stat['deep7'][fulls[0]] = stat['deep7'].get(fulls[0], 0) + 1; mx['deep7'][fulls[0]] = max(mx['deep7'].get(fulls[0], 0), dv)
        elif len(pc['live'][7]) > 1 and len(fulls) == 1 and fulls[0] in (((8, 3, 2, 2, 2, 2, 2), 0), ((7, 3, 3, 2, 2, 2, 2), 0)): stat['deep7_zero_structs'] += 1
        if not h7: assert n7 <= 10398, (B, n); mx['not7_N7'] = max(mx['not7_N7'], n7)
        if h7 and (h5 or n % 5):          # E1: N_7(B) = E_7(B)
            assert n7 == 12870, ('E1: N_7 = E_7', B, n, n7); stat['e1_heavy'] += 1
        if h5 and len(fulls) == 1 and fulls[0][1] == 0 and 1 in fulls[0][0]:          # E2: N_7(B) = {bad at 7^l}
            assert n7 == tab21d.pure7(fulls[0][0]) == first7, ('E2', B, n, n7, fulls); stat['e2'] += 1
            stat['e2_1151'] += fulls[0][0] == (11, 5, 1, 1, 1, 1, 1)
        if h5 and fulls == [((13, 3, 1, 1, 1, 1, 1), 0)]:          # Lemma C21 (a), whatever the 3-split
            assert n7 == 10296, ('Lemma C21 (a), any 3-split', B, n, n7); stat['c21a_any'] += 1
    for q in (11, 13, 17, 19):
        if pc['live'].get(q):
            nq = 2 * int(pc[q].sum()); mx[q] = max(mx[q], nq); i = min(pc['live'][q]); fulls = pc['live'][q][i]
            assert len(fulls) == 1 and 1 in fulls[0][0], (B, n)
            assert nq <= TAB[q][fulls[0]], ('second tool', q, B, n)
            if len(pc['live'][q]) > 1:
                assert q == 11; stat['twolev11'] += 1
                assert not any(v.any() for (qq, lv), v in pc['Lq'].items() if qq == q and lv > i), ('Remark 6.1 at 11', B, n)
    # the 3-split
    fs = setm19.first_split(B, n, 3) if n % 3 == 0 else None
    split = (m,) if fs is None else tuple(len(c) for c in fs[1])
    stat['split'][split] = stat['split'].get(split, 0) + 1
    if split != (19, 1, 1):
        N, II, III = tab21d.row_d(split)          # E1 and E4
        if split == (15, 3, 3): stat['r1533'] += 1; mx['II_1533'] = max(mx['II_1533'], 2 * int(pc['II'].sum())); mx['cnt_1533'] = max(mx['cnt_1533'], cnt)
        assert cnt <= N + II + III and 2 * int((exact & ~pc['N']).sum()) <= II + III, ('row', split, B, n)
        nII = 2 * int(pc['II'].sum()); nIIo = 2 * int((pc['II'] & ~pc['N']).sum()); nIII = 2 * int(pc['III'].sum())
        assert (exact == (pc['N'] | pc['II'] | pc['III'])).all(), ('Lemma T', B, n)
        assert nIII <= III and (nIIo <= II if len(split) <= 2 else nII <= II), ('columns of the row', split, B, n, nII, nIIo, nIII)
        if II and nII / II > mx['II_ratio'][0]: mx['II_ratio'] = (round(nII / II, 3), split, nII, II)
        if III and nIII / III > mx['III_ratio'][0]: mx['III_ratio'] = (round(nIII / III, 3), split, nIII, III)
        if cnt / (N + II + III) > mx['row_ratio'][0]: mx['row_ratio'] = (round(cnt / (N + II + III), 3), split, cnt, N + II + III)
        mx['cnt_other_split'] = max(mx['cnt_other_split'], cnt)
        continue
    # 3-split (19,1,1): Lemma D21, with T20's Lemma N20 and Lemma C20 for the twenty elements D
    stat['main'] += 1
    j0, cl = fs; u1, u2 = cl[1][0], cl[2][0]
    X = np.zeros(len(exact), bool); X[lib19.bad_at(B, 3 ** j0)] = True; assert 2 * int(X.sum()) == 184756
    D = [B[t] for t in range(m) if t != u2]; pd = pieces(D, n); stat['D'] += 1
    AD = lib19.signs(20); F0 = AD.sum(axis=1) == 0
    nprime = 2 * int((pd['N'] & ~F0).sum()); mx['ND'] = max(mx['ND'], nprime)
    assert nprime <= 2178, ('Lemma N20', B, n)
    if n % 5: assert nprime <= 128, ('Lemma N20 (a)', B, n, nprime)
    if n % 5 and h7:          # E3
        stat['e3_h7'] += 1; mx['ND_no5_h7'] = max(mx['ND_no5_h7'], nprime)
        assert nprime <= 26 and not (pd['live'].get(7) and pd[7].any()), ('E3, heavy at 7', B, n, nprime)
    if n % 5 and not h7:
        stat['e3_not7'] += 1; mx['cnt_no5_not7'] = max(mx['cnt_no5_not7'], cnt); assert cnt <= 196494, ('E3, not heavy at 7', B, n, cnt)
    if n % 7 and h5: assert nprime <= 120, ('Corollary P, prime to 7', B, n, nprime)
    assert cnt <= 184756 + nN + nprime and 2 * int((exact & ~X & ~pc['N']).sum()) <= nprime, ('Lemma D21', B, n)
    if h5:
        stat['D_E5'] += 1; mx['ND_E5'] = max(mx['ND_E5'], nprime)
        assert not (pd['live'].get(5) and pd[5].any()), ('(E5)', B, n)
        assert nprime <= 1052, ('(E5), Lemma C20', B, n)
    if not h5: stat['not5'] += 1; assert cnt <= 239762, (B, n, cnt); mx['cnt_not5'] = max(mx['cnt_not5'], cnt)
    elif not h7:
        stat['h5not7'] += 1; assert cnt <= 246038, (B, n, cnt); mx['cnt_h5not7'] = max(mx['cnt_h5not7'], cnt)
        l7 = min(pc['live'][7]) if pc['live'].get(7) else None
        if l7 is not None and pc['live'][7][l7] == [((13, 3, 1, 1, 1, 1, 1), 0)]:          # Lemma C21 (b)
            stat['c133'] += 1; mx['cnt_c133'] = max(mx['cnt_c133'], cnt)
            assert 2 * int(pc[7].sum()) == 10296, ('Lemma C21: N_7(B)', B, n)
            d7 = 2 * int((pd[7] & ~F0).sum()) if pd['live'].get(7) else 0; mx['D7_c133'] = max(mx['D7_c133'], d7); mx['ND_c133'] = max(mx['ND_c133'], nprime)
            assert d7 <= 756 and nprime <= 876 and cnt <= 245760, ('Lemma C21 (b)', B, n, d7, nprime, cnt)
            if rng.random() < 0.15:          # Lemma C21 (b) for every b
                stat['c133_allb'] += 1; cl13 = [c for c in lib19.classes(B, 7 ** l7).values() if len(c) == 13][0]
                for t in range(m):
                    Dt = [B[u] for u in range(m) if u != t]; pt = pieces(Dt, n)
                    a5 = bool(pt['live'].get(5)) and bool(pt[5].any()); a7 = 2 * int(pt[7].sum()) if pt['live'].get(7) else 0
                    npt = 2 * int((pt['N'] & ~F0).sum())
                    assert not a5 and a7 <= 756 and (a7 == 0 or t in cl13) and npt <= 876, ('Lemma C21 (b), every b', B, n, t, a5, a7, npt)
                    assert a7 == 0 or (t in cl13 and t not in S5 and S5 <= set(cl13)), ('E6', B, n, t, a7); stat['e6'] += a7 > 0
                    mx['D7_allb'] = max(mx['D7_allb'], a7); mx['ND_allb'] = max(mx['ND_allb'], npt)
        else:                                                                               # Lemma C21 (a)
            stat['h5not7_other'] += 1; mx['cnt_h5not7_other'] = max(mx['cnt_h5not7_other'], cnt)
            assert (l7 is None or 2 * int(pc[7].sum()) <= 9320) and cnt <= 244960, ('Lemma C21 (a)', B, n, cnt)
            stat['o3_other'] += 1; mx['cnt_o3_other'] = max(mx['cnt_o3_other'], cnt); mx['N7_o3_other'] = max(mx['N7_o3_other'], 2 * int(pc[7].sum()) if l7 is not None else 0)
            assert (l7 is None or 2 * int(pc[7].sum()) <= 9240) and cnt <= 244880, ('E2', B, n, cnt)
print('seed %s, families %s, %d s: multisets of twenty-one elements counted exactly: %d; by family: %s; by 3-split: %s' % (sys.argv[1], ','.join(FAMS), int(time.time() - t0), stat['all'], sorted(stat['fam'].items()), sorted(stat['split'].items(), key=lambda kv: -kv[1])))
print('  in the setting M: %d; heavy at 5: %d, heavy at 7: %d; 3-split (19,1,1): %d (not heavy at 5: %d; heavy at 5 and not at 7: %d); the twenty elements D counted: %d (with B heavy at 5: %d)' % (stat['inM'], stat['heavy5'], stat['heavy7'], stat['main'], stat['not5'], stat['h5not7'], stat['D'], stat['D_E5']))
print('  a full group of 7 without a single element at the first live level: %d (of shape (3^7): %d); two full groups at the first live level of 7: %d; two live levels of 7: %d; a second level of 7 with signings, by the structure of the first level: %s (the largest numbers of such signings: %s); second level live under (8,3,2^5) or (7,3,3,2^4), no signing there: %d; two live levels of 11: %d' % (stat['nosingle7'], stat['shape333'], stat['twofull7'], stat['twolev7'], stat['deep7'], mx['deep7'], stat['deep7_zero_structs'], stat['twolev11']))
print('  Lemma C21: 3-split (19,1,1), heavy at 5, the first live level of 7 is ((13,3,1^5); 0): %d multisets (asserted in each: |N_7(B)| = 10296, |N_7(D) outside sum 0| <= 756, |N\'(D)| <= 876, count <= 245760; the largest met: count %d, |N_7(D) outside sum 0| %d, |N\'(D)| %d); heavy at 5, not at 7, another structure of 7: %d multisets (asserted in each: |N_7(B)| <= 9320, count <= 244960; the largest count met: %d)' % (stat['c133'], mx['cnt_c133'], mx['D7_c133'], mx['ND_c133'], stat['h5not7_other'], mx['cnt_h5not7_other']))
print('  Lemma C21 (b) for every b: %d multisets of that structure, each with all twenty-one D = B less b (asserted: N_5(D) empty, |N_7(D)| <= 756 and = 0 unless b is in the class of thirteen, |N\'(D)| <= 876); the largest met: |N_7(D)| %d, |N\'(D)| %d' % (stat['c133_allb'], mx['D7_allb'], mx['ND_allb']))
print('  Lemma C21 (a) whatever the 3-split: heavy at 5 and ((13,3,1^5); 0) at the first live level of 7: %d multisets, asserted in each: |N_7(B)| = 10296' % stat['c21a_any'])
print('  Corollary P: moduli prime to 3: %d multisets, the largest count %d (asserted <= 62702); prime to 5: %d, the largest count %d (asserted <= 198864, and |N\'(D)| <= 128 under the 3-split (19,1,1)); prime to 7: %d, the largest count %d (asserted <= 234708, and |N\'(D)| <= 120 under the 3-split (19,1,1) if heavy at 5)' % (stat['no3'], mx['cnt_no3'], stat['no5'], mx['cnt_no5'], stat['no7'], mx['cnt_no7']))
print('  ADDED AFTER THE REPORT, asserted: E1: |N(B)| <= 62702 in every multiset, and |N_7(B)| = 12870 if heavy at 7 and (heavy at 5 or the modulus prime to 5): %d multisets; E2: heavy at 5 and the first live level of 7 one full group with a single element that holds all of B: |N_7(B)| = the number of signings with seven equal sums: %d multisets (%d of them with (11,5,1^5), where it is 9240); (O3) with another structure of 7: |N_7(B)| <= 9240 and count <= 244880: %d multisets, the largest met: |N_7(B)| %d, count %d' % (stat['e1_heavy'], stat['e2'], stat['e2_1151'], stat['o3_other'], mx['N7_o3_other'], mx['cnt_o3_other']))
print('  ADDED AFTER THE REPORT, asserted: E3: moduli prime to 5: count <= 198864; under (19,1,1), heavy at 7: N_7(D) empty and |N\'(D)| <= 26: %d multisets, the largest |N\'(D)| met %d; not heavy at 7: count <= 196494: %d multisets, the largest count met %d; E4 with E1: every row with 62702 for 62838, the row (15,3,3) with II <= 127472 and count <= 208790: %d multisets of that split, the largest met: II %d, count %d; E6: under Lemma C21\'s structure N_7(D) empty unless b lies in the class of thirteen and in T_5 and S_5 lies in the class of thirteen: sets D with N_7(D) not empty met: %d' % (stat['e3_h7'], mx['ND_no5_h7'], stat['e3_not7'], mx['cnt_no5_not7'], stat['r1533'], mx['II_1533'], mx['cnt_1533'], stat['e6']))
print('  the largest met:', {k: v for k, v in mx.items() if k not in ('deep7',)})
print('  ASSERTED in every multiset: count <= 248462; outside the setting M count <= 245760; |N(B)| <= 62838 and N(B) = the union of the N_q(B); |N_5| <= 48620 (= 48620 if heavy at 5, <= 38610 if not), at most one level of 5 with a signing, each level <= the first tool; |N_7| <= the table of the first live level with the second level added (<= 10398 if not heavy at 7); the first live level of 7 alone <= its table; a second level of 7 with signings only under the four structures of Lemma L21, one such level, at most 384, 384, 256, 256; |N_q| <= the table for q = 11, 13, 17, 19, one full group with a single element, no signing at a second live level of 11; for a 3-split other than (19,1,1): count <= its row, |Bad outside N| <= II + III, Bad = N with II and III, |III| <= the column III, |II| <= the column II (|II outside N| = 0 in the rows of at most two classes); for (19,1,1): |X| = 184756, |Bad| <= 184756 + |N(B)| + |N\'(D)|, |Bad outside X and N| <= |N\'(D)|, |N\'(D)| <= 2178, and if B is heavy at 5: N_5(D) empty and |N\'(D)| <= 1052; count <= 239762 if not heavy at 5, <= 246038 if heavy at 5 and not at 7')
