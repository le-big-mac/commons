# Referee: Statement N10+ (ten elements) and Statement N14+ (fourteen elements) against exact counts.
# usage: st1014.py exh10            all multisets of ten elements of Z_35 (up to the symmetries of the count)
#        st1014.py built M SEED SECONDS     M = 10 or 14: built multisets with prescribed structures, and exchanges
import sys, time, random, itertools
import numpy as np
import rlib

one = lambda p: (1,) * p


def check10(B, n):
    """Statement N10+ and Lemma N for a multiset of ten elements; n prime to 3"""
    E, _, _, ssum = rlib.signs(10)
    bad = rlib.badsets(B, n)
    F0 = bad[1]
    Np = np.zeros_like(F0)
    for d in bad:
        if d > 1:
            Np |= bad[d]
    Np &= ~F0
    c = 2 * int(Np.sum())
    fails = []
    if c > 2:
        fails.append('Lemma N: |N\'| = %d' % c)
    s5 = None
    if c:
        a = rlib.factor(n).get(5, 0)
        tr = rlib.tree(B, 5, a) if a else {}
        lv = [i for i in sorted(tr) if tr[i][0]]
        s5 = (tr[lv[0]][0], tr[lv[0]][1]) if lv else None
        const = (np.abs(ssum[Np]) == 10)
        ii = s5 == (((6, 1, 1, 1, 1),), 0)
        i_struct = s5 in ((((2, 2, 2, 2, 2),), 0), ((one(5), one(5)), 0))
        for k in range(int(Np.sum())):
            if not ((const[k] and i_struct) or ii):
                fails.append('N10+: a signing of N\' (ten equal signs: %s) with the structure %s' % (bool(const[k]), s5))
    return c, s5, fails


def check14(B, n):
    """Statement N14+ for a multiset of fourteen elements; n prime to 3"""
    E, _, _, ssum = rlib.signs(14)
    bad = rlib.badsets(B, n)
    F0 = bad[1]
    Np = np.zeros_like(F0)
    for d in bad:
        if d > 1:
            Np |= bad[d]
    Np &= ~F0
    c = 2 * int(Np.sum())
    fails = []
    kinds = set()
    if c > 34:
        fails.append('Lemma N14: |N\'| = %d' % c)
    if not c:
        return c, kinds, fails
    fac = rlib.factor(n)
    live = {}
    trees = {}
    for p, a in fac.items():
        trees[p] = rlib.tree(B, p, a)
        live[p] = [i for i in sorted(trees[p]) if trees[p][i][0]]
    i1 = live[5][0] if live.get(5) else None
    l = live[7][0] if live.get(7) else None
    a11 = live[11][0] if live.get(11) else None
    forms = {}
    if i1:
        forms[5 ** i1] = 'five'
        if l: forms[7 ** l * 5 ** i1] = 'seven'
        if a11: forms[11 ** a11 * 5 ** i1] = 'eleven'
    nonconst = Np & (np.abs(ssum) != 14)
    for d in rlib.divisors(n)[1:]:
        hit = bad[d] & nonconst
        if not hit.any():
            continue
        cover = np.zeros_like(hit)
        for e in forms:
            if d % e == 0:
                cover |= bad[e]
        if (hit & ~cover).any():
            fails.append('N14+: %d signings bad at %d and at no divisor of it of the three forms %s' % (2 * int((hit & ~cover).sum()), d, sorted(forms)))
    for e, name in forms.items():
        if (bad[e] & nonconst).any():
            kinds.add(name)
    if a11 and i1:
        e = 11 ** a11 * 5 ** i1
        hit = bad[e] & nonconst
        if hit.any():
            s5 = (trees[5][i1][0], trees[5][i1][1])
            ok = s5 == (((10, 1, 1, 1, 1),), 0)
            if ok:
                cl = {}
                for idx, b in enumerate(B):
                    cl.setdefault(b % 5 ** i1, []).append(idx)
                ten = [c_ for c_ in cl.values() if len(c_) == 10][0]
                four = [idx for idx in range(14) if idx not in ten]
                Eh = E[hit]
                s10 = Eh[:, ten].sum(axis=1); s4 = Eh[:, four].sum(axis=1)
                ok = bool(((np.abs(s10) == 10) & (np.abs(s4) == 4) & (s10 * s4 < 0)).all())
            if not ok:
                fails.append('N14+: third case with the structure %s or other signs' % (s5,))
    return c, kinds, fails


if sys.argv[1] == 'exh10':
    t0 = time.time()
    res35 = [[rlib.crt((r, c), (5, 7)) for c in range(7)] for r in range(5)]
    def parts(total, k, mx):
        if k == 0:
            if total == 0: yield ()
            return
        for x in range(min(mx, total), -1, -1):
            for rest in parts(total - x, k - 1, x):
                yield (x,) + rest
    ntab = ncanon = nfail = 0
    hist = {}
    for rows in parts(10, 5, 10):
        perms = [p for p in itertools.permutations(range(5)) if all(rows[p[i]] == rows[i] for i in range(5))]
        def fill(row, blocks, cols):
            if row == 5:
                yield cols
                return
            order = [c for b in blocks for c in b]
            bound = {}
            for b in blocks:
                for i, c in enumerate(b):
                    bound[c] = b[i - 1] if i else None
            def rec(pos, rem, vals):
                if pos == 7:
                    if rem == 0: yield vals
                    return
                c = order[pos]
                mx = rem if bound[c] is None else min(rem, vals[bound[c]])
                for x in range(mx, -1, -1):
                    vals[c] = x
                    yield from rec(pos + 1, rem - x, vals)
                vals[c] = 0
            for vals in rec(0, rows[row], [0] * 7):
                nb = []
                for b in blocks:
                    cur = [b[0]]
                    for c in b[1:]:
                        if vals[c] == vals[cur[0]]: cur.append(c)
                        else:
                            nb.append(cur); cur = [c]
                    nb.append(cur)
                yield from fill(row + 1, nb, [cols[c] + (vals[c],) for c in range(7)])
        for cols in fill(0, [list(range(7))], [()] * 7):
            ntab += 1
            key = tuple(sorted(cols, reverse=True))
            if any(tuple(sorted((tuple(col[p[i]] for i in range(5)) for col in cols), reverse=True)) > key for p in perms):
                continue
            ncanon += 1
            B = [res35[r][c] for c in range(7) for r in range(5) for _ in range(cols[c][r])]
            c, s5, fails = check10(B, 35)
            if c:
                hist[(c, str(s5))] = hist.get((c, str(s5)), 0) + 1
            if fails:
                nfail += 1
                print('FAILURE', fails, sorted(B), flush=True)
    print('ten elements, all multisets of Z_35: tables up to the order of the classes modulo 7: %d; up to all symmetries: %d; seconds %.0f; failures %d' % (ntab, ncanon, time.time() - t0, nfail))
    print('multisets with N\' not empty, by (|N\'|, structure of the first live level of 5):', hist)
    print('false positives of the modular filter:', rlib.FALSEPOS[0])
    sys.exit()

m, seed, secs = int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
rng = random.Random(seed)
t0 = time.time()
if m == 10:
    MOD = [((5, 1), (7, 1)), ((5, 2), (7, 1)), ((5, 2),), ((5, 1), (7, 2)), ((5, 2), (7, 2)), ((5, 3), (7, 1)), ((5, 1), (7, 1), (11, 1))]
    MENU = {5: [((2, 2, 2, 2, 2),), (one(5), one(5)), ((6, 1, 1, 1, 1),), ((4, 3, 1, 1, 1),), ((3, 3, 2, 1, 1),), ((4, 2, 2, 1, 1),), ((5, 2, 1, 1, 1),), ((3, 1, 1, 1, 1),), (one(5),), ((4, 1, 1, 1, 1),)],
            7: [((4,) + one(6),), ((3, 2) + one(5),), ((2, 2, 2) + one(4),), ((2,) + one(6),), (one(7),), ((3,) + one(6),)],
            11: [(one(10),)]}
else:
    MOD = [((5, 1), (7, 1)), ((5, 2), (7, 1)), ((5, 1), (7, 2)), ((5, 2), (7, 2)), ((5, 1), (7, 1), (11, 1)), ((5, 2), (7, 1), (11, 1)), ((5, 1), (11, 1)), ((5, 2), (11, 1)), ((5, 3), (7, 1)), ((5, 1), (7, 1), (11, 1), (13, 1))]
    MENU = {5: [((4, 4, 2, 2, 2),), ((6, 2, 2, 2, 2),), ((10, 1, 1, 1, 1),), ((6, 5, 1, 1, 1),), ((7, 4, 1, 1, 1),), ((8, 3, 1, 1, 1),), ((6, 3, 3, 1, 1),), ((5, 5, 2, 1, 1),),
                ((5, 1, 1, 1, 1), one(5)), ((3, 1, 1, 1, 1), (3, 1, 1, 1, 1)), ((3, 3, 1, 1, 1), one(5)), ((4, 2, 2, 2, 2),), ((3, 1, 1, 1, 1), one(5)), ((2, 2, 2, 2, 2),), (one(5), one(5)), ((8, 2, 2, 1, 1),), ((6, 1, 1, 1, 1),)],
            7: [((8,) + one(6),), ((6, 3) + one(5),), ((5, 4) + one(5),), ((4, 3, 3) + one(4),), ((2,) * 7,), (one(7), one(7)), ((6,) + one(6),), ((4,) + one(6),), (one(7),), ((3,) + one(6),), ((4, 3) + one(5),)],
            11: [((4,) + one(10),), (one(11),), ((3,) + one(10),), ((2, 2, 2) + one(8),)],
            13: [((2,) + one(12),), (one(13),)]}


def profile(p, a, full):
    tot = sum(sum(g) for g in full)
    R = m - tot
    if len(full) == 1 and R == 0 and (a < 2 or rng.random() < 0.6):
        cls = list(range(p)); rng.shuffle(cls)
        res = [c for c, s in zip(cls, full[0]) for _ in range(s)]
        lev = 1
    else:
        if a < 2:
            vals = [rng.randrange(p) for _ in range(rng.randrange(1, 4))]
            return [rng.choice(vals) for _ in range(m)]
        cls = list(range(p)); rng.shuffle(cls)
        res = []
        for t, sizes in enumerate(full):
            digs = list(range(p)); rng.shuffle(digs)
            for dg, s in zip(digs, sizes):
                res += [cls[t] + p * dg] * s
        avail = cls[len(full):p - 1]
        used = {}
        while R:
            x = min(R, rng.choice([R, R, 2, 4, 5, 7, 1, 3]))
            c = rng.choice(avail)
            free = [dg for dg in range(p) if dg not in used.get(c, set())]
            if len(free) <= 1:
                continue
            dg = rng.choice(free); used.setdefault(c, set()).add(dg)
            res += [c + p * dg] * x
            R -= x
        lev = 2
    if a > lev:
        style = rng.randrange(3)
        res = [r + p ** lev * (0 if style == 0 else rng.randrange(2) if style == 1 else rng.randrange(p ** (a - lev))) for r in res]
    return res


seen = set()
count = nfail = 0
hist = {}
kindsmet = {}
starts = 0
check = check10 if m == 10 else check14
while time.time() - t0 < secs:
    mods = rng.choice(MOD)
    n = 1
    for p, a in mods:
        n *= p ** a
    qs = [p ** a for p, a in mods]
    comps = {}
    for p, a in mods:
        pr = profile(p, a, rng.choice(MENU[p]))
        if rng.random() < 0.5:
            pr = sorted(pr); k = rng.randrange(m); pr = pr[k:] + pr[:k]
        else:
            rng.shuffle(pr)
        comps[p] = pr
    starts += 1
    cur = -1
    for step in range(150):
        new = {p: list(v) for p, v in comps.items()}
        if step:
            p, a = rng.choice(mods)
            i, j = rng.sample(range(m), 2)
            if new[p][i] == new[p][j]:
                continue
            if rng.random() < 0.85:
                new[p][i], new[p][j] = new[p][j], new[p][i]
            else:
                new[p][i] = new[p][j]
        B = [rlib.crt([new[p][i] for p, a in mods], qs) for i in range(m)]
        c, extra, fails = check(B, n)
        key = (n, tuple(sorted(B)))
        if key not in seen:
            seen.add(key)
            count += 1
            hist[c] = hist.get(c, 0) + 1
            if m == 14:
                kk = tuple(sorted(extra))
                kindsmet[kk] = kindsmet.get(kk, 0) + 1
            elif c:
                kindsmet[str(extra)] = kindsmet.get(str(extra), 0) + 1
            if fails:
                nfail += 1
                if nfail <= 5:
                    print('FAILURE', fails, 'Z_%d' % n, sorted(B), flush=True)
        if c >= cur or rng.random() < 0.03:
            comps, cur = new, c
print('%d elements, built multisets with exchanges, seed %d: %d starts, %d different multisets, %.0f seconds, failures %d' % (m, seed, starts, count, time.time() - t0, nfail))
print('number of multisets by |N\'|:', dict(sorted(hist.items())))
if m == 14:
    print('multisets by the forms of divisor at which some signing of N\' without fourteen equal signs is bad:', kindsmet)
else:
    print('multisets with N\' not empty by the structure of the first live level of 5:', kindsmet)
print('false positives of the modular filter:', rlib.FALSEPOS[0])
