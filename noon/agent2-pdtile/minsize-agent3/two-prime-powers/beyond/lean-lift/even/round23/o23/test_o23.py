"""Role O23.  Test of the statements outside the setting M for twenty-three elements (Tool 2''' through the tables,
Lemmas L23, B23, D23, E23, C23, S23, Theorem O23) on multisets counted exactly over all signings (lib19, a copy of
T19's counter by slices; the exact set of bad signings divisor by divisor).  The functions live_levels, pieces,
struct5, setres, single_digits, comp, by_sizes and the form of the loop are O21's (test_o21d.py, there from T19's
test_c19.py), with a line for the pure powers of 7 added to pieces; ref17.random_tree_multiset is T17's.
usage: test_o23.py SEED SECONDS [FAMILIES]
Families: tree (random trees at every prime), pic (the brief's multiset reduced to a divisor of its modulus with one
to three residues changed), kind (single structures or near ones at each prime, level 1; 23 at times), c153 (3-split
(21,1,1), heavy at 5, the classes (15,3,1^5) modulo 7, S_3 and S_5 mostly inside the class of fifteen), h5s7 (the
same with other full groups of 7 with single elements), ns7 (a full group of 7 without a single element: (5,3^6),
(4,4,3^5), random sizes of at least 2; on a modulus with 49: (3^7) and two elements, (4,3^6) and one, (2^7) beside
(1^7) and two elements, (4,2^6) beside (1^7)), lev7 (two live levels of 7 on a modulus with 49), ns11 (11: (3,2^10);
on a modulus with 121: (2^11) and one element, (1^11) twice and one element, (2,1^10) beside (1^11)), lev11 (two
live levels of 11), d22 (3-split (21,1,1), heavy at 5, the twenty-two elements D with classes of even size modulo 7),
d22b (3-split (21,1,1) on Z_105, not heavy at 5: D with classes of even size modulo 5 and modulo 7), r1733 (3-split
(17,3,3) with the class of seventeen and a class of three in classes of even size modulo 5), picred (the brief's
multiset reduced to a modulus without 3, without 5 or without 7, at most two residues changed), d22c (3-split
(21,1,1), not heavy at 5 as a rule: D with two levels of 5 on a modulus with 25, classes modulo 5 among those with
the largest bound of tb, the classes of at least five elements split modulo 25; or D with a full group of 7 without
a single element, (4,3^6) and others, the residues modulo 5 constant on the classes modulo 7 as a rule).
Added with the family d22c: the assertions of Lemma N22c for every D counted (the last print line names them)."""
import sys, time, random
import numpy as np
import lib19, ref17, setm19, tab23, tab23r
rng = random.Random(int(sys.argv[1])); SECS = float(sys.argv[2])
ALLF = ['tree', 'pic', 'kind', 'c153', 'h5s7', 'ns7', 'lev7', 'ns11', 'lev11', 'd22', 'd22b', 'r1733', 'picred', 'd22c', 'h7n5', 'ref43', 'r1553', 'p3r']
FAMS = sys.argv[3].split(',') if len(sys.argv) > 3 else ALLF
ALLB = float(sys.argv[4]) if len(sys.argv) > 4 else 0.0
t0 = time.time(); m = 23
PIC = [60920860, 16166150, 61056996, 93525432, 72645573, 51765714, 95708250, 72722925, 16418535, 42687480, 19702155, 108263265, 18639810, 67301325, 48939345, 76271580, 109783800, 21609000, 109108545, 6933990, 109793970, 81964155, 88174800]
L = 111546435
MODS = [3 * 5 * 7 * 11, 9 * 5 * 7 * 11, 3 * 25 * 7 * 11, 3 * 5 * 49 * 11, 9 * 25 * 7, 3 * 25 * 49, 27 * 5 * 7, 3 * 125 * 7, 5 * 7 * 11 * 13, 25 * 49 * 11, 3 * 5 * 7 * 13, 3 * 5 * 7 * 17, 3 * 5 * 7 * 121, 9 * 5 * 7 * 13, 3 * 25 * 7 * 13, 3 * 5 * 343, 3 * 5 * 49 * 13, 3 * 7 * 11 * 13, 3 * 5 * 11 * 13, 9 * 5 * 49, 3 * 5 * 7 * 23, 5 * 7 * 23]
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
    largest prime q; 'pure5': level -> bad at 5^i (i live); 'pure7': level -> bad at 7^l (l live); 'L7': level l' ->
    bad at some 7^l' 5^k with all levels live; 'Lq': for q >= 11, level -> bad at some e with all levels live,
    largest prime q, q^level || e; 'all': bad at some divisor of n (only with3); 'II', 'III' by the exponent of 3."""
    f = lib19.factor(n); A = lib19.signs(len(B)); Z = np.zeros(A.shape[0], bool)
    live = {q: live_levels(B, n, q) for q in f if q != 3}
    out = {'N': Z.copy(), 'pure5': {}, 'pure7': {}, 'live': live, 'L7': {}, 'Lq': {}, 'all': Z.copy(), 'II': Z.copy(), 'III': Z.copy()}
    for q in live: out[q] = Z.copy()
    n3 = n // 3 ** f.get(3, 0)
    for d in lib19.divisors(n if with3 else n3):
        ix = lib19.bad_at(B, d, A)
        if ix.size == 0: continue
        out['all'][ix] = True
        if d % 3 == 0:
            v3 = max(k for k in range(1, f[3] + 1) if d % 3 ** k == 0)
            if j0 is not None and v3 == j0: out['II'][ix] = True
            if j0 is not None and v3 > j0: out['III'][ix] = True
            continue
        out['N'][ix] = True
        if d == 1: continue
        fd = lib19.factor(d)
        if all(e in live[q] for q, e in fd.items()):
            q = max(fd); out[q][ix] = True
            if len(fd) == 1 and 5 in fd: v = Z.copy(); v[ix] = True; out['pure5'][fd[5]] = v
            if len(fd) == 1 and 7 in fd: v = Z.copy(); v[ix] = True; out['pure7'][fd[7]] = v
            if q == 7: out['L7'].setdefault(fd[7], Z.copy())[ix] = True
            if q >= 11: out['Lq'].setdefault((q, fd[q]), Z.copy())[ix] = True
    return out
T5 = {(tuple(sorted(groups)), R): v for (groups, R), v in tab23.T5_23.items()}
def struct5(fulls, mm):
    if any(len({r % 2 for r in s}) > 1 for s, R in fulls): return None
    return (tuple(sorted(s for s, R in fulls)), mm - sum(sum(s) for s, R in fulls))
def setres(B, n, i, q, r):
    m2 = n // q
    B[i] = lib19.crt([r % q, B[i] % m2], [q, m2]) if m2 > 1 else r % q
def single_digits(p, S):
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
def prod(ps):
    n = 1
    for p in ps: n *= p
    return n
def extra_cols(ps, avoid=()):
    cols = []
    for q in ps:
        r = rng.random(); cand = [t for t in range(m) if t not in avoid] if rng.random() < 0.7 else list(range(m))
        if r < 0.7 and len(cand) >= q - 1: cols.append(single_digits(q, rng.sample(cand, q - 1)))
        elif r < 0.88 and m - q - 1 >= 1: cols.append(by_sizes(q, [m - q - 1, 3] + [1] * (q - 2))[0])
        else: cols.append({t: rng.randrange(q) for t in range(m)})
    return cols
def gen_tree():
    n = rng.choice(MODS); return ref17.random_tree_multiset(rng, m, n, heavy_bias=rng.choice([0.3, 0.6, 0.9])), n
def gen_pic():
    n = 105 * rng.choice([1, 11, 13, 11 * 13, 11 * 17, 13 * 19, 11 * 23, 17 * 23, 11 * 13 * 17]); B = [b % n for b in PIC]
    for _ in range(rng.choice([1, 1, 2, 3])):
        p = rng.choice([3, 5, 7, 7, 5, 3] + [q for q in (11, 13) if n % q == 0]); t = rng.randrange(m)
        setres(B, n, t, p, B[rng.randrange(m)] % p if rng.random() < 0.8 else rng.randrange(p))
    return B, n
def gen_kind():
    ps = [3, 5, 7] + rng.choice([[], [11], [11, 13], [13], [17], [19], [23], [11, 23], [13, 17]]); cols = []
    if rng.random() < 0.15: ps.remove(rng.choice([3, 5, 7]))
    for p in ps:
        r = rng.random()
        if r < 0.55: res = single_digits(p, rng.sample(range(m), p - 1))
        elif r < 0.8 and m - p - 1 >= 1: res, _ = by_sizes(p, [m - p - 1, 3] + [1] * (p - 2))
        elif r < 0.9 and m - p - 3 >= 1: res, _ = by_sizes(p, [m - p - 3, 5] + [1] * (p - 2))
        else: res = {t: rng.randrange(p) for t in range(m)}
        cols.append(res)
    return [lib19.crt([c[t] for c in cols], ps) for t in range(m)], prod(ps)
def gen_full7(sizes_list):
    ps = [3, 5, 7] + rng.choice([[], [], [11], [11, 13], [13], [17], [11, 19]]); n = prod(ps)
    order = rng.sample(range(m), m); r7, blocks = by_sizes(7, rng.choice(sizes_list), order)
    pool = blocks[0] if rng.random() < 0.7 else list(range(m)); six = rng.sample(pool, 6)
    if rng.random() < 0.15: six[0] = rng.choice(blocks[1])
    S3, S5 = six[:2], six[2:]
    if len(set(six)) < 6: S3, S5 = six[1:3], six[3:] + [t for t in range(m) if t not in six][:1]
    r3 = {t: 0 for t in range(m)}; r3[S3[0]] = 1; r3[S3[1]] = 2
    cols = [r3, single_digits(5, S5), r7] + extra_cols(ps[3:], set(S3) | set(S5))
    return [lib19.crt([c[t] for c in cols], ps) for t in range(m)], n
def gen_c153(): return gen_full7([[15, 3, 1, 1, 1, 1, 1]])
def gen_h5s7():
    return gen_full7([[13, 5, 1, 1, 1, 1, 1]] * 4 + [[11, 7, 1, 1, 1, 1, 1], [9, 9, 1, 1, 1, 1, 1], [13, 3, 3, 1, 1, 1, 1], [11, 5, 3, 1, 1, 1, 1], [14, 4, 1, 1, 1, 1, 1], [12, 6, 1, 1, 1, 1, 1], [9, 5, 5, 1, 1, 1, 1], [16, 2, 1, 1, 1, 1, 1]])
def cols5(blocks, n):
    r5 = {}; allsame = rng.random() < 0.35; c5 = rng.randrange(5)
    for bl in blocks:
        if not allsame: c5 = rng.randrange(5)
        for t in bl: r5[t] = c5 if rng.random() < 0.95 else rng.randrange(5)
    return r5
def gen_ns7():
    r = rng.random(); order = rng.sample(range(m), m)
    if r < 0.45:
        # on 49: a class c0 modulo 7 holds a full group at level 2, the other elements lie in other classes modulo 7
        kind = rng.choice(['3^7+2', '43^6+1', '2^7+1^7+2', '42^6+1^7', '32^6+21^6', '2^7+31^6', '1^7x3+2'])
        plan = {'3^7+2': [[3] * 7, [2]], '43^6+1': [[4, 3, 3, 3, 3, 3, 3], [1]], '2^7+1^7+2': [[2] * 7, [1] * 7, [2]], '42^6+1^7': [[4, 2, 2, 2, 2, 2, 2], [1] * 7],
                '32^6+21^6': [[3, 2, 2, 2, 2, 2, 2], [2, 1, 1, 1, 1, 1, 1]], '2^7+31^6': [[2] * 7, [3, 1, 1, 1, 1, 1, 1]], '1^7x3+2': [[1] * 7, [1] * 7, [1] * 7, [2]]}[kind]
        cs = rng.sample(range(7), len(plan)); r49 = {}; blocks = []; pos = 0
        for c, sizes in zip(cs, plan):
            d = rng.sample(range(7), len(sizes)) if len(sizes) > 1 else [rng.randrange(7)]
            for dj, s in zip(d, sizes):
                bl = order[pos:pos + s]; pos += s; blocks.append(bl)
                for t in bl: r49[t] = c + 7 * dj
        n = 49 * 5; ms = [49, 5]
    else:
        n = 7 * 5 * rng.choice([1, 1, 3]); sizes = [5, 3, 3, 3, 3, 3, 3] if r < 0.6 else [4, 4, 3, 3, 3, 3, 3] if r < 0.75 else comp(23, 7, 2)
        r49, blocks = by_sizes(7, sizes, order); ms = [7, 5] + ([3] if n % 3 == 0 else [])
    r5 = cols5(blocks, n)
    return [lib19.crt([r49[t], r5[t]] + ([rng.randrange(3)] if n % 3 == 0 else []), ms) for t in range(m)], n
def gen_lev7():
    sizes = rng.choice([[11, 2, 2, 2, 2, 2, 2], [9, 4, 2, 2, 2, 2, 2], [7, 6, 2, 2, 2, 2, 2], [7, 4, 4, 2, 2, 2, 2], [8, 5, 2, 2, 2, 2, 2], [10, 3, 2, 2, 2, 2, 2], [9, 3, 3, 2, 2, 2, 2], [7, 5, 3, 2, 2, 2, 2], [9, 4, 2, 2, 2, 2, 2], [11, 2, 2, 2, 2, 2, 2]])
    with3 = rng.random() < 0.25; n = 49 * 5 * (3 if with3 else 1); order = rng.sample(range(m), m); r49 = {}
    cls = rng.sample(range(7), 7); blocks = []; pos = 0
    for c, s in zip(cls, sizes):
        bl = order[pos:pos + s]; pos += s; blocks.append(bl); dg = rng.randrange(7)
        for t in bl: r49[t] = c + 7 * (dg if rng.random() < 0.92 else rng.randrange(7))
    star = blocks[0]; digs = rng.sample(range(7), 7); k2 = rng.random()
    for k, t in enumerate(star): r49[t] = cls[0] + 7 * (digs[k] if k < 7 else digs[0] if k2 < 0.5 else digs[(k - 7) // 2] if k2 < 0.8 else rng.randrange(7))
    if rng.random() < 0.3:          # a class of four or more in two subclasses
        a, b = rng.sample(range(7), 2)
        for k, t in enumerate(blocks[1]): r49[t] = cls[1] + 7 * (a if k < 2 else b)
    r5 = {}
    for bl in blocks:
        c5 = rng.randrange(5)
        for t in bl: r5[t] = c5 if rng.random() < 0.93 else rng.randrange(5)
    ms = [49, 5] + ([3] if with3 else [])
    return [lib19.crt([r49[t], r5[t]] + ([rng.randrange(3)] if with3 else []), ms) for t in range(m)], n
def gen_ns11():
    order = rng.sample(range(m), m); kind = rng.choice(['32^10', '32^10', '2^11+1', '1^11x2+1', '21^10+1^11'])
    if kind == '32^10':
        ps = [11] + rng.choice([[5], [5, 7], [7], [3, 5]]); r11, blocks = by_sizes(11, [3] + [2] * 10, order); cols = [r11]
    else:
        ps = [121] + rng.choice([[5], [7], [5, 3]])
        plan = {'2^11+1': [[2] * 11, [1]], '1^11x2+1': [[1] * 11, [1] * 11, [1]], '21^10+1^11': [[2] + [1] * 10, [1] * 11]}[kind]
        cs = rng.sample(range(11), len(plan)); r121 = {}; blocks = []; pos = 0
        for c, sizes in zip(cs, plan):
            d = rng.sample(range(11), len(sizes)) if len(sizes) > 1 else [rng.randrange(11)]
            for dj, s in zip(d, sizes):
                bl = order[pos:pos + s]; pos += s; blocks.append(bl)
                for t in bl: r121[t] = c + 11 * dj
        cols = [r121]
    for p in ps[1:]:
        k = rng.random()
        if k < 0.4: cols.append({t: 0 for t in range(m)})
        elif k < 0.7:
            col = {}
            for bl in blocks:
                c = rng.randrange(p)
                for t in bl: col[t] = c
            cols.append(col)
        else: cols.append({t: rng.randrange(p) if rng.random() < 0.3 else 0 for t in range(m)})
    return [lib19.crt([col[t] for col in cols], ps) for t in range(m)], prod(ps)
def gen_lev11():
    ps = [121] + rng.choice([[5], [3, 5], [7], [5, 7]]); n = prod(ps)
    order = rng.sample(range(m), m); sizes = rng.choice([[13] + [1] * 10, [13] + [1] * 10, [12, 2] + [1] * 9, [11, 3] + [1] * 9, [11, 2, 2] + [1] * 8])
    c = rng.sample(range(11), 11); d = rng.sample(range(11), 11); r121 = {}; pos = 0
    for j, s in enumerate(sizes):
        bl = order[pos:pos + s]; pos += s; x = rng.randrange(11)
        for k, t in enumerate(bl): r121[t] = c[j] + 11 * ((d[k] if k < 11 else d[0] if rng.random() < 0.7 else rng.randrange(11)) if j == 0 else x)
    cols = [r121]
    for p in ps[1:]:
        if rng.random() < 0.5: cols.append({t: 0 for t in range(m)} if rng.random() < 0.5 else single_digits(p, rng.sample(range(m), p - 1)))
        else: cols.append({t: rng.randrange(p) if rng.random() < 0.3 else 0 for t in range(m)})
    return [lib19.crt([col[t] for col in cols], ps) for t in range(m)], n
def lay(rest, u1, u2, p, sizes, same=0.8):
    rng.shuffle(rest); res = {}; cls = rng.sample(range(p), p); pos = 0
    for cc, sz in zip(cls, sizes):
        for t in rest[pos:pos + sz]: res[t] = cc
        pos += sz
    res[u2] = res[u1] if rng.random() < same else rng.randrange(p)
    return res
def gen_d22():
    ps = [3, 5, 7] + rng.choice([[], [], [11], [13]]); n = prod(ps); order = rng.sample(range(m), m); u1, u2 = order[0], order[1]
    r3 = {t: 0 for t in range(m)}; r3[u1] = 1; r3[u2] = 2
    r5 = single_digits(5, rng.sample(range(m), 4)); rest = [t for t in order if t != u2]; k = rng.random()
    sizes = [16, 1, 1, 1, 1, 1, 1] if k < 0.15 else [4, 4, 4, 4, 2, 2, 2] if k < 0.45 else [2 * x for x in comp(11, 7, 1)] if k < 0.8 else comp(22, 7, 1)
    r7 = lay(rest, u1, u2, 7, sizes, 0.5)
    cols = [r3, r5, r7] + extra_cols(ps[3:])
    return [lib19.crt([c[t] for c in cols], ps) for t in range(m)], n
def gen_d22b():
    n = 105; order = rng.sample(range(m), m); u1, u2 = order[0], order[1]; rest = [t for t in order if t != u2]
    r3 = {t: 0 for t in range(m)}; r3[u1] = 1; r3[u2] = 2
    r5 = lay(rest, u1, u2, 5, rng.choice([[6, 4, 4, 4, 4], [6, 4, 4, 4, 4], [6, 6, 4, 4, 2], [8, 4, 4, 4, 2], [6, 6, 6, 2, 2], [10, 4, 4, 2, 2], [14, 2, 2, 2, 2]]))
    r7 = lay(rest, u1, u2, 7, rng.choice([[4, 4, 4, 4, 2, 2, 2], [4, 4, 4, 4, 2, 2, 2], [6, 4, 4, 2, 2, 2, 2], [10, 2, 2, 2, 2, 2, 2]]))
    return [lib19.crt([r3[t], r5[t], r7[t]], [3, 5, 7]) for t in range(m)], n
def gen_r1733():
    order = rng.sample(range(m), m); r3 = {t: (0 if k < 17 else 1 if k < 20 else 2) for k, t in enumerate(order)}
    if rng.random() < 0.5:
        n = 15 * rng.choice([1, 1, 7]); c = rng.randrange(5); others = [j for j in range(5) if j != c]; rng.shuffle(others)
        kc, ks = rng.choice([(1, [4, 4, 4, 4]), (1, [6, 4, 4, 2]), (3, [4, 4, 4, 2]), (5, [4, 4, 2, 2]), (3, [6, 4, 2, 2]), (7, [4, 2, 2, 2]), (9, [2, 2, 2, 2])])
        r5 = {t: c for t in order}; pos = kc
        for j, sz in zip(others, ks):
            for t in order[pos:pos + sz]: r5[t] = j
            pos += sz
        ms = [3, 5] + ([7] if n % 7 == 0 else [])
        return [lib19.crt([r3[t], r5[t]] + ([0] if n % 7 == 0 else []), ms) for t in range(m)], n
    ps = [3, 5] + rng.choice([[], [7], [7], [7, 11]]); n = prod(ps)
    e20 = order[:20]; rng.shuffle(e20); sizes = rng.choice([[4, 4, 4, 4, 4], [4, 4, 4, 4, 4], [6, 4, 4, 4, 2], [8, 4, 4, 2, 2], [6, 6, 4, 2, 2]]); cls = rng.sample(range(5), 5); r5 = {}; pos = 0
    for c, sz in zip(cls, sizes):
        for t in e20[pos:pos + sz]: r5[t] = c
        pos += sz
    c5 = rng.randrange(5)
    for t in order[20:]: r5[t] = c5 if rng.random() < 0.9 else rng.randrange(5)
    if rng.random() < 0.3: r5 = {t: rng.randrange(5) for t in range(m)}
    cols = [r3, r5]
    for p in ps[2:]: cols.append({t: (0 if rng.random() < 0.8 else rng.randrange(p)) for t in range(m)} if rng.random() < 0.6 else {t: rng.randrange(p) for t in range(m)})
    return [lib19.crt([c[t] for c in cols], ps) for t in range(m)], n
def gen_picred():
    p = rng.choice([3, 5, 7]); ps = [q for q in (3, 5, 7) if q != p] + [11] + rng.choice([[], [13], [17], [23], [13, 19]]); n = prod(ps)
    B = [b % n for b in PIC]
    for _ in range(rng.choice([0, 0, 1, 1, 2])):
        q = rng.choice(ps); t = rng.randrange(m); setres(B, n, t, q, B[rng.randrange(m)] % q if rng.random() < 0.8 else rng.randrange(q))
    return B, n
def gen_d22c():
    order = rng.sample(range(m), m); u1, u2 = order[0], order[1]; rest = [t for t in order if t != u2]
    r3 = {t: 0 for t in range(m)}; r3[u1] = 1; r3[u2] = 2
    if rng.random() < 0.5:
        n = 3 * 25 * rng.choice([1, 1, 7]); sizes = rng.choice([[8, 5, 5, 2, 2], [11, 5, 2, 2, 2], [9, 7, 2, 2, 2], [10, 6, 2, 2, 2], [10, 4, 4, 2, 2], [12, 4, 2, 2, 2], [14, 2, 2, 2, 2], [7, 5, 4, 4, 2], [6, 6, 6, 2, 2]])
        rng.shuffle(rest); cls = rng.sample(range(5), 5); r25 = {}; pos = 0
        for cc, sz in zip(cls, sizes):
            bl = rest[pos:pos + sz]; pos += sz; dg = rng.randrange(5)
            if sz >= 5:
                k = rng.random(); sub = comp(sz, 5, 1) if k < 0.4 else [sz - 4, 1, 1, 1, 1] if sz % 2 else [sz - 8, 2, 2, 2, 2] if sz >= 10 else comp(sz, 5, 1)
                digs = rng.sample(range(5), 5); p2 = 0
                for dd, ss in zip(digs, sub):
                    for t in bl[p2:p2 + ss]: r25[t] = cc + 5 * dd
                    p2 += ss
            else:
                for t in bl: r25[t] = cc + 5 * dg
        r25[u2] = r25[u1] if rng.random() < 0.7 else rng.randrange(25)
        cols = [r3, r25]; ms = [3, 25]
        if n % 7 == 0: cols.append({t: (0 if rng.random() < 0.8 else rng.randrange(7)) for t in range(m)}); ms.append(7)
    else:
        n = 105; sizes = rng.choice([[4, 3, 3, 3, 3, 3, 3], [4, 3, 3, 3, 3, 3, 3], [5, 5, 4, 2, 2, 2, 2], [7, 5, 2, 2, 2, 2, 2], [8, 4, 2, 2, 2, 2, 2], [10, 2, 2, 2, 2, 2, 2], [13, 4, 1, 1, 1, 1, 1], [6, 4, 4, 2, 2, 2, 2]])
        r7 = lay(rest, u1, u2, 7, sizes, 0.6); r5 = {}; byc = {}
        for t in rest: byc.setdefault(r7[t], []).append(t)
        allsame = rng.random() < 0.4; c5 = rng.randrange(5)
        for bl in byc.values():
            if not allsame: c5 = rng.randrange(5)
            for t in bl: r5[t] = c5 if rng.random() < 0.95 else rng.randrange(5)
        if sizes[0] == 4 and sizes[1] == 3 and rng.random() < 0.7:
            r0 = rng.randrange(5); oth = [x for x in range(5) if x != r0]
            for bl in byc.values():
                if len(bl) == 4:
                    for x, t in zip(oth, bl): r5[t] = x
                else:
                    rj = rng.choice(oth) if rng.random() < 0.5 else r0
                    r5[bl[0]] = r0; r5[bl[1]] = rj; r5[bl[2]] = rj
        r5[u2] = rng.randrange(5); cols = [r3, r5, r7]; ms = [3, 5, 7]
    return [lib19.crt([c[t] for c in cols], ms) for t in range(m)], n
REF_H7N5 = [4, 4, 4, 9, 11, 11, 11, 11, 14, 18, 18, 19, 24, 25, 25, 25, 25, 29, 32, 32, 32, 32, 34]
REF_D43 = [28, 14, 0, 21, 22, 22, 22, 2, 2, 2, 17, 17, 17, 32, 32, 32, 12, 12, 12, 27, 27, 27]
REF_P3 = [5717712, 6770764, 7599865, 8530555, 11623325, 11783835, 11809270, 12422060, 12713750, 14254075, 17272255, 17287725, 23098075, 23874851, 24863223, 26151125, 26780705, 27064290, 30719360, 33067125, 34744255, 35429680, 35540780]
def gen_h7n5():
    n = 35; B = REF_H7N5[:]
    for _ in range(rng.choice([0, 0, 1, 1, 2])):
        t = rng.randrange(m); setres(B, n, t, 5, B[rng.randrange(m)] % 5 if rng.random() < 0.7 else rng.randrange(5))
    return B, n
def gen_ref43():
    n = 105; D = REF_D43[:]
    if rng.random() < 0.3:
        t = rng.randrange(22); D[t] = lib19.crt([rng.randrange(5), D[t] % 7], [5, 7])
    u1 = rng.randrange(22); x2 = D[rng.randrange(22)] if rng.random() < 0.6 else rng.randrange(35)
    B = [lib19.crt([1 if t == u1 else 0, D[t]], [3, 35]) for t in range(22)] + [lib19.crt([2, x2], [3, 35])]
    return B, n
def gen_r1553():
    order = rng.sample(range(m), m); r3 = {t: (0 if k < 15 else 1 if k < 20 else 2) for k, t in enumerate(order)}
    ps = [3, 5] + rng.choice([[], [], [7]]); n = prod(ps)
    e18 = order[:15] + order[20:]; rng.shuffle(e18); sizes = rng.choice([[4, 4, 4, 4, 2], [4, 4, 4, 4, 2], [6, 4, 4, 2, 2], [8, 4, 2, 2, 2], [6, 6, 2, 2, 2], [10, 2, 2, 2, 2]]); cls = rng.sample(range(5), 5); r5 = {}; pos = 0
    for c, sz in zip(cls, sizes):
        for t in e18[pos:pos + sz]: r5[t] = c
        pos += sz
    c5 = rng.randrange(5)
    for t in order[15:20]: r5[t] = c5 if rng.random() < 0.9 else rng.randrange(5)
    if rng.random() < 0.25: r5 = {t: rng.randrange(5) for t in range(m)}
    cols = [r3, r5]
    for p in ps[2:]: cols.append({t: (0 if rng.random() < 0.8 else rng.randrange(p)) for t in range(m)})
    return [lib19.crt([c[t] for c in cols], ps) for t in range(m)], n
def gen_p3r():
    ps = [5, 7, 11] + rng.choice([[], [13], [13], [17], [13, 19], [23]]); n = prod(ps); B = [b % n for b in REF_P3]
    if rng.random() < 0.5:
        q = rng.choice(ps); t = rng.randrange(m); setres(B, n, t, q, B[rng.randrange(m)] % q if rng.random() < 0.8 else rng.randrange(q))
    return B, n
GEN = {'h7n5': gen_h7n5, 'ref43': gen_ref43, 'r1553': gen_r1553, 'p3r': gen_p3r, 'd22c': gen_d22c, 'tree': gen_tree, 'pic': gen_pic, 'kind': gen_kind, 'c153': gen_c153, 'h5s7': gen_h5s7, 'ns7': gen_ns7, 'lev7': gen_lev7, 'ns11': gen_ns11, 'lev11': gen_lev11, 'd22': gen_d22, 'd22b': gen_d22b, 'r1733': gen_r1733, 'picred': gen_picred}
stat = {k: 0 for k in ('r1553', 'h7not5', 'D43', 'r5', 'r5_above', 'all', 'inM', 'heavy5', 'heavy7', 'main', 'not5', 'h5not7', 'c153', 'o3_other', 'no3', 'e1_heavy', 'e2', 'e2_153', 'e2_135', 'nosingle7', 'twofull7', 'twolev7', 'deep7', 'twolev5', 'nosingle11', 'twofull11', 'twolev11', 'live23', 'D', 'D_E5', 'r1733', 'u2_in_S5', 'D_two5', 'D_nosingle7', 'D_43', 'allb', 'allb_153', 'allb_D7', 'no5', 'no7', 'no5_h7', 'no5_not7', 'no7_h5', 'no7_not5')}
stat.update({'fam': {}, 'split': {}, 'c0': {}, 'deep7_structs': {}})
mx = {k: 0 for k in ('II_1553', 'N7_h7not5', 'D43_level', 'K_rest', 'N', 5, 7, 11, 13, 17, 19, 23, 'not5_N5', 'not7_N7', 'deep7', 'nosingle7', 'ND', 'ND_E5', 'ND_not5', 'D7_E5', 'D7pure_level', 'D7_153', 'ND_153', 'D11', 'D13', 'D17', 'D19', 'cnt_other_split', 'cnt_not5', 'cnt_c153', 'cnt_o3_other', 'N7_o3_other', 'cnt_inM', 'cnt_no3', 'II_1733', 'N_not5', 'D5out', 'D5out_higher', 'D7out_level', 'D7out', 'D7out_nosingle', 'allb_D7', 'allb_ND', 'allb_D7_153', 'allb_ND_153', 'cnt_no5', 'cnt_no7', 'ND_no5_h7', 'ND_no5_not7', 'ND_no7_h5', 'ND_no7_not5')}
mx.update({'II_ratio': (0, None), 'III_ratio': (0, None), 'row_ratio': (0, None), 'best_outside': (0, None, None)})
TAB = {11: tab23.T11_23, 13: tab23.T13_23, 17: tab23.T17_23, 19: tab23.T19_23, 23: tab23.T23_23}
DTAB = {11: tab23.D11, 13: tab23.D13, 17: tab23.D17, 19: tab23.D19}
T5D = {(tuple(sorted(groups)), R): v for (groups, R), v in tab23.T5P_22.items()}
def twice(v): return 2 * int(v.sum())
while time.time() - t0 < SECS:
    fam = rng.choice(FAMS); B, n = GEN[fam](); stat['all'] += 1; stat['fam'][fam] = stat['fam'].get(fam, 0) + 1
    assert len(B) == m
    fs = setm19.first_split(B, n, 3) if n % 3 == 0 else None
    pc = pieces(B, n, with3=True, j0=fs[0] if fs else None); exact = pc['all']; cnt = twice(exact)
    assert cnt <= 947100, (B, n, cnt)
    S3, S5, S7 = (setm19.single_structure(B, n, p) if n % p == 0 else None for p in (3, 5, 7))
    h5 = S5 is not None; h7 = S7 is not None; inM = S3 is not None and h5 and h7
    stat['heavy5'] += h5; stat['heavy7'] += h7; stat['inM'] += inM
    if inM: mx['cnt_inM'] = max(mx['cnt_inM'], cnt)
    elif cnt > mx['best_outside'][0]: mx['best_outside'] = (cnt, n, sorted(B))
    # Lemma B23
    nN = twice(pc['N']); mx['N'] = max(mx['N'], nN)
    assert nN <= (tab23.N23_H5H7 if h5 and h7 else tab23.N23_H5 if h5 else tab23.N23_NOT5), ('Lemma B23, the sum', B, n, nN)
    if not h5: assert nN <= tab23r.N23_NOT5_R, ('R2: |N(B)|, not heavy at 5', B, n, nN)
    for p, bd in ((5, 758974), (7, 895110)):
        if n % p: stat['no%d' % p] += 1; mx['cnt_no%d' % p] = max(mx['cnt_no%d' % p], cnt); assert cnt <= bd, ('Corollary P23, prime to', p, B, n, cnt)
    if n % 3: stat['no3'] += 1; mx['cnt_no3'] = max(mx['cnt_no3'], cnt); assert cnt == nN <= tab23.N23, ('prime to 3', B, n, cnt)
    un = np.zeros(len(exact), bool)
    for q in pc['live']: un |= pc[q]
    assert (un == pc['N']).all(), ('N is not the union of the N_q', B, n)
    assert all(q in (5, 7, 11, 13, 17, 19, 23) for q in pc['live'] if pc['live'][q]), (B, n)
    if pc['live'].get(5):
        n5 = twice(pc[5]); mx[5] = max(mx[5], n5)
        assert n5 <= (184756 if h5 else 145860), ('(B5)', B, n, n5)
        if h5: assert n5 == 184756, ('(B5), heavy', B, n, n5)
        else: mx['not5_N5'] = max(mx['not5_N5'], n5)
        lev = [i for i, v in pc['pure5'].items() if v.any()]; assert len(lev) <= 1, ('two levels of 5', B, n)
        if len(pc['live'][5]) > 1: stat['twolev5'] += 1
        for i, v in pc['pure5'].items():
            key = struct5(pc['live'][5][i], m)
            assert twice(v) <= (T5[key] if key is not None else 0), ('first tool', B, n, i)
    n7 = 0
    if pc['live'].get(7):
        n7 = twice(pc[7]); mx[7] = max(mx[7], n7); lv7 = sorted(pc['live'][7]); l = lv7[0]; fulls = pc['live'][7][l]
        assert n7 <= tab23r.MAX7R, ('R2: |N_7(B)|', B, n, n7)
        if h7 and not h5 and n % 5 == 0: stat['h7not5'] += 1; mx['N7_h7not5'] = max(mx['N7_h7not5'], n7)
        assert n7 <= min(tab23.T7_23[f] for f in fulls), ('(B7): the table', B, n, n7, fulls)
        first7 = twice(pc['L7'][l]) if l in pc['L7'] else 0
        assert first7 <= min(tab23.T7_23_first[f] for f in fulls), ('Tool 2 at the first level of 7', B, n, first7, fulls)
        if any(1 not in s for s, R in fulls):
            stat['nosingle7'] += 1; mx['nosingle7'] = max(mx['nosingle7'], first7)
            for s, R in fulls:
                if 1 not in s and 2 not in s: stat['c0'][(s, R)] = stat['c0'].get((s, R), 0) + 1
        if len(fulls) > 1: stat['twofull7'] += 1
        if len(lv7) > 1: stat['twolev7'] += 1
        deep = [c for c, v in pc['L7'].items() if c > l and v.any()]          # Lemma L23
        if deep:
            assert deep == [lv7[1]], ('Lemma L23: only the second live level', B, n, deep, lv7)
            dv = twice(pc['L7'][deep[0]]); assert dv <= min(tab23.UPPER7[f] for f in fulls), ('Lemma L23: the bound', B, n, dv, fulls)
            assert all(c >= 2 for c in lib19.sizes(B, 7 ** l)), ('Lemma L23: a class of one element', B, n)
            stat['deep7'] += 1; mx['deep7'] = max(mx['deep7'], dv); stat['deep7_structs'][fulls[0]] = max(stat['deep7_structs'].get(fulls[0], 0), dv)
        if not h7: assert n7 <= tab23.SEC7, ('(B7), not heavy', B, n, n7); mx['not7_N7'] = max(mx['not7_N7'], n7)
        if h7 and (h5 or n % 5):          # (B7): N_7(B) = E_7(B)
            assert n7 == 48620, ('(B7): N_7 = E_7', B, n, n7); stat['e1_heavy'] += 1
        if h5 and len(fulls) == 1 and fulls[0][1] == 0 and 1 in fulls[0][0]:          # Lemma C23 (a)
            assert n7 == tab23.pure7(fulls[0][0]) == first7, ('Lemma C23 (a)', B, n, n7, fulls); stat['e2'] += 1
            stat['e2_153'] += fulls[0] == tab23.S153; stat['e2_135'] += fulls[0][0] == (13, 5, 1, 1, 1, 1, 1)
    for q in (11, 13, 17, 19, 23):
        if pc['live'].get(q):
            nq = twice(pc[q]); mx[q] = max(mx[q], nq); i = min(pc['live'][q]); fulls = pc['live'][q][i]
            assert nq <= min(TAB[q][f] for f in fulls), ('Tool 2 at', q, B, n, nq, fulls)
            if q >= 13: assert len(fulls) == 1 and 1 in fulls[0][0], (B, n)
            if q == 11:
                stat['nosingle11'] += any(1 not in s for s, R in fulls); stat['twofull11'] += len(fulls) > 1
                if len(pc['live'][q]) > 1: stat['twolev11'] += 1
            if q == 23: stat['live23'] += 1; assert nq == 2, (B, n)
            assert not any(v.any() for (qq, lv), v in pc['Lq'].items() if qq == q and lv > i), ('a second level of', q, B, n)
    # the 3-split
    split = (m,) if fs is None else tuple(len(c) for c in fs[1])
    stat['split'][split] = stat['split'].get(split, 0) + 1
    if split != (21, 1, 1):
        N, II, III = tab23r.row_r(split)
        assert cnt <= N + II + III and twice(exact & ~pc['N']) <= II + III, ('row', split, B, n, cnt)
        nII = twice(pc['II']); nIIo = twice(pc['II'] & ~pc['N']); nIII = twice(pc['III'])
        assert (exact == (pc['N'] | pc['II'] | pc['III'])).all(), ('Lemma T', B, n)
        assert nIII <= III and (nIIo <= II if len(split) <= 2 else nII <= II), ('columns of the row', split, B, n, nII, nIIo, nIII)
        if split == (17, 3, 3): stat['r1733'] += 1; mx['II_1733'] = max(mx['II_1733'], nII)
        if split == (15, 5, 3): stat['r1553'] += 1; mx['II_1553'] = max(mx['II_1553'], nII); assert nII <= tab23r.II1553, ('R6', B, n, nII)
        if II and nII / II > mx['II_ratio'][0]: mx['II_ratio'] = (round(nII / II, 3), split, nII, II)
        if III and nIII / III > mx['III_ratio'][0]: mx['III_ratio'] = (round(nIII / III, 3), split, nIII, III)
        if cnt / (N + II + III) > mx['row_ratio'][0]: mx['row_ratio'] = (round(cnt / (N + II + III), 3), split, cnt, N + II + III)
        mx['cnt_other_split'] = max(mx['cnt_other_split'], cnt)
        continue
    # 3-split (21,1,1): Lemma D23, and the twenty-two elements D = B less u_2
    stat['main'] += 1
    j0, cl = fs; u1, u2 = cl[1][0], cl[2][0]
    X = np.zeros(len(exact), bool); X[lib19.bad_at(B, 3 ** j0)] = True; assert twice(X) == 705432
    D = [B[t] for t in range(m) if t != u2]; pd = pieces(D, n); stat['D'] += 1
    AD = lib19.signs(22); F0 = AD.sum(axis=1) == 0
    NP = pd['N'] & ~F0; nprime = twice(NP); mx['ND'] = max(mx['ND'], nprime)
    assert cnt <= 705432 + nN + nprime and twice(exact & ~X & ~pc['N']) <= nprime, ('Lemma D23', B, n)
    und = np.zeros(len(F0), bool)
    for q in pd['live']: und |= pd[q]
    assert not (NP & ~und).any() and all(q in (5, 7, 11, 13, 17, 19) for q in pd['live'] if pd['live'][q]), ('N\'(D) is not in the union of the N_q(D)', B, n)
    d7 = twice(pd[7] & ~F0) if pd['live'].get(7) else 0
    # Lemma N22c, for every D
    lev5out = sorted(i for i, v in pd['pure5'].items() if (v & ~F0).any())
    n5out = twice(pd[5] & ~F0) if pd['live'].get(5) else 0; mx['D5out'] = max(mx['D5out'], n5out)
    if lev5out:
        i0 = lev5out[0]; key = struct5(pd['live'][5][i0], 22)
        assert twice(pd['pure5'][i0] & ~F0) <= (T5D[key] if key is not None else 0) <= tab23.PURE5_22, ('Lemma N22c: the lowest level of 5', B, n)
        if len(lev5out) > 1:
            higher = np.zeros(len(F0), bool)
            for i in lev5out[1:]: higher |= pd['pure5'][i] & ~F0
            sz5 = lib19.sizes(D, 5 ** i0); stat['D_two5'] += 1; mx['D5out_higher'] = max(mx['D5out_higher'], twice(higher))
            assert min(sz5) >= 2 and twice(higher) <= tab23.tb(sz5) <= tab23.TMAX_22, ('Lemma N22c: the higher levels of 5', B, n, sz5, twice(higher))
            assert all(c % 2 == 0 for c in sz5) and twice(higher) <= tab23r.TMAX_22R, ('R4: the classes modulo 5^i of even size', B, n, sz5, twice(higher))
    assert n5out <= tab23.N5_22, ('Lemma N22c: N_5(D)', B, n, n5out)
    assert n5out <= tab23r.N5_22R, ('R4: N_5(D)', B, n, n5out)
    assert len(pd['live'].get(7, {})) <= tab23.LIVE7_22
    for a, v in pd['L7'].items():
        ca = twice(v & ~F0); fl = pd['live'][7][a]; sing = [f for f in fl if 1 in f[0]]; mx['D7out_level'] = max(mx['D7out_level'], ca)
        if not sing:
            assert len(fl) == 1; stat['D_nosingle7'] += 1; stat['D_43'] += fl[0][0] == (4, 3, 3, 3, 3, 3, 3); mx['D7out_nosingle'] = max(mx['D7out_nosingle'], ca)
        assert ca <= (min(tab23.T7_22[f] for f in sing) if sing else tab23.T7_22[fl[0]]) <= tab23.PL7_22, ('Lemma N22c: one level of 7', B, n, a, ca, fl)
        assert ca <= (min(tab23r.T7_22R[f] for f in sing) if sing else tab23r.T7_22R[fl[0]]) <= tab23r.PL7_22R, ('R4: one level of 7', B, n, a, ca, fl)
        if not sing and fl[0] == tab23r.S43 and ca: stat['D43'] += 1; mx['D43_level'] = max(mx['D43_level'], ca)
    mx['D7out'] = max(mx['D7out'], d7); assert d7 <= tab23.LIVE7_22 * tab23.PL7_22
    for q in (11, 13, 17, 19):
        if pd['live'].get(q):
            dq = twice(pd[q] & ~F0); mx['D%d' % q] = max(mx['D%d' % q], dq); assert dq <= DTAB[q], ('Lemma N22c at', q, B, n, dq)
    assert nprime <= tab23.N22C, ('Lemma N22c', B, n, nprime)
    assert nprime <= tab23r.N22CR, ('R4', B, n, nprime)
    if n % 5:          # Corollary P23, moduli prime to 5
        if h7:
            stat['no5_h7'] += 1; mx['ND_no5_h7'] = max(mx['ND_no5_h7'], nprime)
            assert not (pd['live'].get(7) and pd[7].any()) and nprime <= 432 and cnt <= 758974, ('Corollary P23: prime to 5, heavy at 7', B, n, nprime, cnt)
        else:
            stat['no5_not7'] += 1; mx['ND_no5_not7'] = max(mx['ND_no5_not7'], nprime)
            assert nprime <= 1968 and cnt <= 750908, ('Corollary P23: prime to 5, not heavy at 7', B, n, nprime, cnt)
    if n % 7:          # Corollary P23, moduli prime to 7
        if h5:
            stat['no7_h5'] += 1; mx['ND_no7_h5'] = max(mx['ND_no7_h5'], nprime); assert nprime <= 432 and cnt <= 895110, ('Corollary P23: prime to 7, heavy at 5', B, n, nprime, cnt)
        else:
            stat['no7_not5'] += 1; mx['ND_no7_not5'] = max(mx['ND_no7_not5'], nprime); assert nprime <= 10364 and cnt <= 866146, ('Corollary P23: prime to 7, not heavy at 5', B, n, nprime, cnt)
    if h5:
        stat['D_E5'] += 1; mx['ND_E5'] = max(mx['ND_E5'], nprime); mx['D7_E5'] = max(mx['D7_E5'], d7); stat['u2_in_S5'] += u2 in S5
        assert not (pd['live'].get(5) and pd[5].any()), ('Lemma E23: N_5(D)', B, n)
        assert len(pd['live'].get(7, {})) <= tab23.LIVE7_22
        pure = np.zeros(len(F0), bool)
        for lvl, v in pd['pure7'].items():
            pl = twice(v & ~F0); mx['D7pure_level'] = max(mx['D7pure_level'], pl); pure |= v
            assert pl <= tab23.PURE7_22, ('Lemma E23: one pure level of 7', B, n, lvl, pl)
        if pd['live'].get(7): assert twice(pd[7] & ~F0 & ~pure) <= (tab23.N7_19 if u2 not in S5 else 0), ('Lemma E23: the part of N_7(D) that is not pure', B, n)
        if pd['live'].get(7): krest = twice(pd[7] & ~F0 & ~pure); mx['K_rest'] = max(mx['K_rest'], krest); assert krest <= tab23r.PURE7_19, ('R3: the part of N_7(D) that is not pure', B, n, krest)
        assert d7 <= tab23.LIVE7_22 * tab23.PURE7_22 + tab23.N7_19, ('Lemma E23: N_7(D)', B, n, d7)
        for q in (11, 13, 17, 19):
            if pd['live'].get(q):
                dq = twice(pd[q] & ~F0); mx['D%d' % q] = max(mx['D%d' % q], dq); assert dq <= DTAB[q], ('Lemma E23 at', q, B, n, dq)
        assert nprime <= tab23.D22_E5, ('Lemma E23: N\'(D)', B, n, nprime)
        assert nprime <= tab23r.D22_E5_R, ('R3: N\'(D)', B, n, nprime)
    if not h5:
        stat['not5'] += 1; mx['cnt_not5'] = max(mx['cnt_not5'], cnt); mx['ND_not5'] = max(mx['ND_not5'], nprime); mx['N_not5'] = max(mx['N_not5'], nN)
        assert nN <= tab23.N23_NOT5 and cnt <= tab23.CASE_NOT5_0 + nprime <= tab23.CASE_NOT5_0 + tab23.N22C == 928450, ('(O2)', B, n, cnt)
        assert cnt <= tab23r.CASE_NOT5_0_R + nprime <= tab23r.CASE_NOT5_0_R + tab23r.N22CR == 923980, ('R2, R4: (O2)', B, n, cnt)
    elif not h7:
        stat['h5not7'] += 1; l7 = min(pc['live'][7]) if pc['live'].get(7) else None
        if l7 is not None and pc['live'][7][l7] == [tab23.S153]:          # Lemma C23 (b)
            stat['c153'] += 1; mx['cnt_c153'] = max(mx['cnt_c153'], cnt); mx['D7_153'] = max(mx['D7_153'], d7); mx['ND_153'] = max(mx['ND_153'], nprime)
            assert n7 == tab23.PURE7_153 == 38610, ('Lemma C23 (a)', B, n, n7)
            assert d7 <= 2772 and nprime <= tab23.D22_153 and cnt <= tab23.CASE_O3_153, ('Lemma C23 (b), (O3)', B, n, d7, nprime, cnt)
            T7r = set([c for c in lib19.classes(B, 7 ** l7).values() if len(c) == 15][0]); stat['r5'] += 1
            if cnt > tab23r.CASE_153_EMPTY: stat['r5_above'] += 1; assert S3 <= T7r and not (S3 & S5) and S5 <= T7r, ('R5', B, n, cnt)
            else: pass
        else:
            stat['o3_other'] += 1; mx['cnt_o3_other'] = max(mx['cnt_o3_other'], cnt); mx['N7_o3_other'] = max(mx['N7_o3_other'], n7)
            assert n7 <= tab23.THIRD7H and cnt <= tab23.CASE_O3_OTHER, ('(O3), another structure of 7', B, n, n7, cnt)
            assert cnt <= tab23r.CASE_O3_OTHER_R, ('R3: (O3), another structure of 7', B, n, cnt)
        if rng.random() < ALLB:          # Lemma E23 and Lemma C23 (b) for every b
            is153 = l7 is not None and pc['live'][7][l7] == [tab23.S153]; stat['allb'] += 1; stat['allb_153'] += is153
            T7 = set([c for c in lib19.classes(B, 7 ** l7).values() if len(c) == 15][0]) if is153 else None
            for t in range(m):
                Dt = [B[u] for u in range(m) if u != t]; pt = pieces(Dt, n)
                a5 = bool(pt['live'].get(5)) and bool(pt[5].any()); a7all = twice(pt[7]) if pt['live'].get(7) else 0
                a7 = twice(pt[7] & ~F0) if pt['live'].get(7) else 0; npt = twice(pt['N'] & ~F0)
                pure = np.zeros(len(F0), bool)
                for lvl, v in pt['pure7'].items():
                    pure |= v; assert twice(v & ~F0) <= tab23.PURE7_22, ('Lemma E23 (c), every b', B, n, t)
                rest7 = twice(pt[7] & ~F0 & ~pure) if pt['live'].get(7) else 0
                assert not a5 and rest7 <= (tab23.N7_19 if t not in S5 else 0) and a7 <= 5002 and npt <= tab23.D22_E5, ('Lemma E23, every b', B, n, t, a5, a7, npt)
                for q in (11, 13, 17, 19):
                    if pt['live'].get(q): assert twice(pt[q] & ~F0) <= DTAB[q], ('Lemma E23 (d), every b', q, B, n, t)
                mx['allb_D7'] = max(mx['allb_D7'], a7); mx['allb_ND'] = max(mx['allb_ND'], npt)
                if is153:
                    assert a7all <= 2772 and npt <= tab23.D22_153, ('Lemma C23 (b), every b', B, n, t, a7all, npt)
                    assert a7all == 0 or (t in T7 and t not in S5 and S5 <= T7), ('Lemma C23 (b): where N_7(D) is not empty', B, n, t, a7all)
                    stat['allb_D7'] += a7all > 0; mx['allb_D7_153'] = max(mx['allb_D7_153'], a7all); mx['allb_ND_153'] = max(mx['allb_ND_153'], npt)
print('seed %s, families %s, %d s: multisets of twenty-three elements counted exactly: %d; by family: %s; by 3-split: %s' % (sys.argv[1], ','.join(FAMS), int(time.time() - t0), stat['all'], sorted(stat['fam'].items()), sorted(stat['split'].items(), key=lambda kv: -kv[1])))
print('  in the setting M: %d; heavy at 5: %d, heavy at 7: %d; moduli prime to 3: %d; 3-split (21,1,1): %d (not heavy at 5: %d; heavy at 5 and not at 7: %d, of them with ((15,3,1^5); 0) at 7: %d, with another structure of 7: %d); the twenty-two elements D counted: %d (with B heavy at 5: %d, of them with u_2 in S_5: %d)' % (stat['inM'], stat['heavy5'], stat['heavy7'], stat['no3'], stat['main'], stat['not5'], stat['h5not7'], stat['c153'], stat['o3_other'], stat['D'], stat['D_E5'], stat['u2_in_S5']))
print('  7: a full group without a single element at the first live level: %d (shapes without a subclass of two: %s); two full groups at the first live level: %d; two live levels: %d; a second live level with signings: %d (the largest number of such signings by the structure of the first level: %s); two live levels of 5: %d' % (stat['nosingle7'], stat['c0'], stat['twofull7'], stat['twolev7'], stat['deep7'], stat['deep7_structs'], stat['twolev5']))
print('  11: a full group without a single element: %d; two full groups at one level: %d; two live levels: %d; 23 live: %d' % (stat['nosingle11'], stat['twofull11'], stat['twolev11'], stat['live23']))
print('  (B7) N_7 = E_7 (heavy at 7 and (heavy at 5 or the modulus prime to 5)): %d multisets; Lemma C23 (a) (heavy at 5, the first live level of 7 one full group with a single element holding all of B: N_7 = seven equal sums): %d multisets (%d with (15,3,1^5), %d with (13,5,1^5)); the row (17,3,3): %d multisets' % (stat['e1_heavy'], stat['e2'], stat['e2_153'], stat['e2_135'], stat['r1733']))
print('  Lemma N22c (every D counted): two levels of 5 with signings outside sum 0: %d multisets D; a level of 7 with signings where no full group has a single element: %d (of them (4,3^6): %d)' % (stat['D_two5'], stat['D_nosingle7'], stat['D_43']))
print('  Lemma E23 for every b (all twenty-three D = B less b; B with the 3-split (21,1,1), heavy at 5, not at 7): %d multisets (asserted for each b: N_5(D) empty, each pure level of 7 at most 512 outside sum 0, the rest of N_7(D) outside sum 0 at most 3466 and none if b is in S_5, |N_q(D) outside sum 0| <= 330, 92, 8, 2, |N\'(D)| <= 5434); of them with ((15,3,1^5); 0) at 7: %d (asserted for each b: |N_7(D)| <= 2772, N_7(D) empty unless b is in T_7 and in T_5 and S_5 lies in T_7, |N\'(D)| <= 3204; sets D with N_7(D) not empty met: %d)' % (stat['allb'], stat['allb_153'], stat['allb_D7']))
print('  Corollary P23: moduli prime to 5: %d multisets, the largest count %d (asserted <= 758974; under the 3-split (21,1,1): heavy at 7 (%d multisets): N_7(D) empty and |N\'(D)| <= 432; not heavy at 7 (%d): |N\'(D)| <= 1968 and count <= 750908); prime to 7: %d multisets, the largest count %d (asserted <= 895110; under (21,1,1): heavy at 5 (%d): |N\'(D)| <= 432; not heavy at 5 (%d): |N\'(D)| <= 10364 and count <= 866146)' % (stat['no5'], mx['cnt_no5'], stat['no5_h7'], stat['no5_not7'], stat['no7'], mx['cnt_no7'], stat['no7_h5'], stat['no7_not5']))
print('  ADDED AFTER THE REPORT, asserted in every multiset: R2: |N_7(B)| <= 49132, and |N(B)| <= 199482 if not heavy at 5 (heavy at 7, not heavy at 5, 5 in the modulus: %d multisets, the largest |N_7(B)| met %d); R3: B heavy at 5: the part of N_7(D) that is not pure <= 3432 (the largest met %d) and |N\'(D)| <= 5400; (O3) with another structure of 7: count <= 934398; R4 (every D counted): each level of 7 outside sum 0 <= the number of its structure with 1458 at (4,3^6) (<= 3466; D with signings at (4,3^6): %d, the largest number met %d); the higher levels of 5: all classes modulo 5^i of even size and at most 544; |N_5(D) outside sum 0| <= 8236; |N\'(D)| <= 19066; (O2): count <= 904914 + |N\'(D)| and <= 923980; R5: ((15,3,1^5); 0) with a count above 933720 (%d of %d multisets of that structure): S_3 in T_7 and in T_5, S_5 in T_7; R6: the row (15,5,3) (%d multisets): |II| <= 441590 (the largest met %d), the count <= 753920' % (stat['h7not5'], mx['N7_h7not5'], mx['K_rest'], stat['D43'], mx['D43_level'], stat['r5_above'], stat['r5'], stat['r1553'], mx['II_1553']))
print('  the largest met:', mx)
print('  ASSERTED in every multiset: count <= 947100; |N(B)| <= 237866 (heavy at 5 and at 7), 228264 (heavy at 5, not at 7), 199514 (not heavy at 5); N(B) = the union of the N_q(B), q in 5, ..., 23; on moduli prime to 3 count = |N(B)|; |N_5| <= 184756 (= 184756 if heavy at 5, <= 145860 if not), at most one level of 5 with a signing, each level <= the first tool; |N_7| <= the table of the first live level with the bound of the second level added, for every full group of the first live level (<= 39018 if not heavy at 7; = 48620 if heavy at 7 and (heavy at 5 or the modulus prime to 5)); the first live level of 7 alone <= its table; a level of 7 above the first with signings is the second live level, has at most the bound of upper7, and then no class modulo 7^l has one element; Lemma C23 (a); |N_q| <= the table for q = 11, 13, 17, 19, 23 (for every full group), one full group with a single element for q >= 13, no signing above the first live level; for a 3-split other than (21,1,1): count <= its row, |Bad outside N| <= II + III, Bad = N with II and III, |III| <= the column III, |II| <= the column II (|II outside N| = 0 in the rows of at most two classes); for (21,1,1): |X| = 705432, |Bad| <= 705432 + |N(B)| + |N\'(D)|, |Bad outside X and N| <= |N\'(D)|, N\'(D) in the union of the N_q(D), q <= 19; if B is heavy at 5: N_5(D) empty, each pure level of 7 of D has at most 512 signings outside sum 0, the rest of N_7(D) at most 3466 (none if u_2 is in S_5), |N_q(D) outside sum 0| <= 330, 92, 8, 2 for q = 11, 13, 17, 19, |N\'(D)| <= 5434; not heavy at 5: count <= 904946 + |N\'(D)|; heavy at 5, not at 7: ((15,3,1^5); 0): |N_7(B)| = 38610, |N_7(D) outside sum 0| <= 2772, |N\'(D)| <= 3204, count <= 936492; another structure of 7: |N_7(B)| <= 34320, count <= 934432; Lemma N22c for every D counted: the lowest level of 5 with a signing outside sum 0 has at most the number of Tool 1 for its structure (<= 7692), the higher levels together at most tb of the classes modulo 5^i (<= 2240), and then no class has one element; |N_5(D) outside sum 0| <= 9932; each level of 7 outside sum 0 at most the number of its structure (<= 4380), at most three live levels; |N_q(D) outside sum 0| <= 330, 92, 8, 2; |N\'(D)| <= 23504; (O2): count <= 928450')
