# Referee's own tests on fourteen elements: T14's Lemma N14 as used, Remark N14' (22), Fact X14, the count 16.
# usage: t14.py SEED SECONDS MODE   (MODE: 'built' = built families, 'climb' = hill climbs for |N'| among multisets that are not large)
import sys, time, random, itertools
import numpy as np
import cyc

seed = int(sys.argv[1]); secs = float(sys.argv[2]); mode = sys.argv[3]
random.seed(seed)
T0 = time.time()
SUBSETS8 = [sum(1 << t for t in c) for c in itertools.combinations(range(14), 8)]
ST = cyc.sums_table(14)
CONST = np.zeros(1 << 14, dtype=bool); CONST[0] = True; CONST[(1 << 14) - 1] = True
stats = dict(n=0, n5pos=0, large=0, notlarge_max=0, n5empty_max=0, max_np=0, x14_asserted=0, x14_with6=0, x14_with6_outside=0,
             count16_sets=0, count16_max30=0, count16_max32=0, count16_max_small=0, n5vals={}, np_notlarge_vals={})
best = []


def classes_mod(A, q):
    c = {}
    for b in A:
        c[b % q] = c.get(b % q, 0) + 1
    return c


def analyse(A, n, do16=True):
    """exact N'(A), N_5(A); asserts what the text takes from T14 and Fact X14; returns (|N'|, |N_5|, large)"""
    by = {}
    acc = np.zeros(1 << 14, dtype=bool)
    for e in cyc.divisors(n):
        if e % 3 == 0:
            continue
        b = cyc.bad20(A, e)
        by[e] = b
        acc |= b
    assert (by[1] == (ST == 0)).all()
    Np = acc & (ST != 0)
    i1, N5 = cyc.n5_small(A, n, by)
    nnp = int(Np.sum()); n5 = int(N5.sum())
    stats['n'] += 1
    stats['max_np'] = max(stats['max_np'], nnp)
    assert nnp <= 34, (A, n, nnp)
    stats['n5vals'][n5] = stats['n5vals'].get(n5, 0) + 1
    assert n5 in (0, 2, 4, 6, 8, 10, 12, 16, 18, 20, 30, 32), (A, n, n5)
    large = n5 > 20
    if n5 > 0:
        stats['n5pos'] += 1
        # N_5 nonempty: N' inside N_5 and the two constant signings (N_7x = N_11 = empty)
        assert not (Np & ~N5 & ~CONST).any(), ('N5 nonempty but N\' outside N5 and constants', A, n)
        assert (ST[N5] != 0).all() and set(np.abs(ST[N5]).tolist()) <= {10}, ('sum of N_5 not +-10', A, n)
    if large:
        stats['large'] += 1
        st = cyc.structure(A, n, 5, i1)
        assert len(st) == 1 and st[0][0] and st[0][1] in ((4, 4, 2, 2, 2), (6, 2, 2, 2, 2)), (A, n, st)
        assert n5 == (32 if st[0][1] == (4, 4, 2, 2, 2) else 30)
    else:
        assert nnp <= 22, ('not large and more than 22', A, n, nnp, n5)
        stats['notlarge_max'] = max(stats['notlarge_max'], nnp)
        stats['np_notlarge_vals'][nnp] = stats['np_notlarge_vals'].get(nnp, 0) + 1
    if n5 == 0:
        assert nnp <= 22, ('N_5 empty and more than 22', A, n, nnp)
        stats['n5empty_max'] = max(stats['n5empty_max'], nnp)
    # Fact X14
    has6 = i1 is not None and max(classes_mod(A, 5 ** i1).values()) >= 6
    if not has6:
        stats['x14_asserted'] += 1
        assert not (Np & ~N5 & ~CONST).any(), ('Fact X14 fails', A, n, i1)
    else:
        stats['x14_with6'] += 1
        if (Np & ~N5 & ~CONST).any():
            stats['x14_with6_outside'] += 1
    # the count 16
    if n5 > 0 and do16:
        idx = np.nonzero(Np)[0]
        mx = 0
        for mask in SUBSETS8:
            r = idx & mask
            u, c = np.unique(r, return_counts=True)
            mx = max(mx, int(c.max()))
        stats['count16_sets'] += len(SUBSETS8)
        assert mx <= 16, ('count 16 fails', A, n, mx)
        if n5 == 32:
            assert mx <= 10, ('count 10 for 32 fails', A, n, mx)
            stats['count16_max32'] = max(stats['count16_max32'], mx)
        elif n5 == 30:
            stats['count16_max30'] = max(stats['count16_max30'], mx)
        else:
            stats['count16_max_small'] = max(stats['count16_max_small'], mx)
    return nnp, n5, large


def crt(res, mods):
    n = 1
    for m in mods:
        n *= m
    x = 0
    for r, m in zip(res, mods):
        M = n // m
        x += r * M * pow(M, -1, m)
    return x % n


def from_sizes(sizes, q):
    """residues modulo q (a prime or its square) with the given class sizes modulo the prime (random lifts)"""
    p = 5 if q % 5 == 0 else (7 if q % 7 == 0 else (11 if q % 11 == 0 else 13))
    cl = random.sample(range(p), len(sizes))
    out = []
    for c, s in zip(cl, sizes):
        lift = random.randrange(q // p)
        for _ in range(s):
            if q > p and random.random() < 0.3:
                out.append(c + p * random.randrange(q // p))
            else:
                out.append(c + p * lift)
    return out


S5 = [(4, 4, 2, 2, 2), (6, 2, 2, 2, 2), (5, 1, 1, 1, 1, 1, 1, 1, 1, 1), (3, 1, 1, 1, 1, 3, 1, 1, 1, 1), (3, 3, 1, 1, 1, 1, 1, 1, 1, 1),
      (4, 2, 2, 2, 2, 2), (2, 2, 2, 2, 2, 4), (10, 1, 1, 1, 1), (6, 2, 2, 2, 2), (4, 4, 2, 2, 2), (6, 4, 2, 2), (8, 2, 2, 2), (7, 4, 1, 1, 1),
      (6, 5, 1, 1, 1), (9, 2, 1, 1, 1), (6, 3, 3, 1, 1), (8, 3, 1, 1, 1), (7, 2, 2, 2, 1), (6, 6, 2), (10, 4), (14,), (6, 4, 4), (9, 5), (5, 5, 2, 1, 1), (9, 1, 1, 1, 1, 1)]
S7 = [(2, 2, 2, 2, 2, 2, 2), (8, 1, 1, 1, 1, 1, 1), (5, 4, 1, 1, 1, 1, 1), (6, 3, 1, 1, 1, 1, 1), (4, 3, 3, 1, 1, 1, 1), (6, 1, 1, 1, 1, 1, 1, 2),
      (4, 1, 1, 1, 1, 1, 1, 4), (3, 1, 1, 1, 1, 1, 1, 5), (1, 1, 1, 1, 1, 1, 1, 7), (4, 3, 1, 1, 1, 1, 1, 2), (14,), (7, 7), (4, 4, 2, 2, 2), (1,) * 14, (12, 2), (10, 4)]
S11 = [(4, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1), (14,), (14,), (14,), (12, 2), (10, 4)]


def sizes_to_classes(sizes, p):
    """class labels: a list of sizes may run over more than p classes: then further groups are other classes modulo p
    (the labels wrap around: they are taken modulo p with a second level if the modulus has one)"""
    return sizes


def built(n, mods):
    cols = []
    for q in mods:
        p = 5 if q % 5 == 0 else (7 if q % 7 == 0 else (11 if q % 11 == 0 else 13))
        lst = {5: S5, 7: S7, 11: S11, 13: [(14,), (12, 2), (2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1)]}[p]
        sizes = random.choice(lst)
        if len(sizes) > p:
            if q == p:
                sizes = sizes[:p - 1] + (sum(sizes[p - 1:]),)
                col = from_sizes(sizes, q)
            else:
                # first group: p classes modulo p^2 inside one class modulo p; the rest in other classes modulo p
                c0 = random.randrange(p)
                col = []
                subs = random.sample(range(p), p)
                for s, sub in zip(sizes[:p], subs):
                    col += [c0 + p * sub] * s
                rest = sizes[p:]
                c1 = (c0 + 1 + random.randrange(p - 1)) % p
                subs = random.sample(range(p), min(p, len(rest)))
                for s, sub in zip(rest, subs):
                    col += [c1 + p * sub] * s
                col = (col + [c1] * 14)[:14]
        else:
            col = from_sizes(sizes, q)
        r = random.random()
        if r < 0.5:
            random.shuffle(col)
        elif r < 0.75:
            k = random.randrange(1, 7)
            col = col[k:] + col[:k]
        cols.append(col)
    return [crt([c[t] for c in cols], mods) for t in range(14)]


MODSETS = [(35, (5, 7)), (175, (25, 7)), (245, (5, 49)), (385, (5, 7, 11)), (55, (5, 11)), (5, (5,)), (25, (25,)), (65, (5, 13)), (1225, (25, 49)), (77, (7, 11))]

# the referee's multiset of T14's Remark N14' (22 with N_5 empty), and the text's example with 20
a, b, c = analyse([1, 75, 78, 105, 135, 150, 170, 230, 232, 275, 305, 309, 310, 345], 385)
print('T14 Remark N14\' multiset on Z_385: |N\'| =', a, ' |N_5| =', b)
a, b, c = analyse([0, 0, 0, 0, 5, 7, 10, 14, 15, 20, 21, 25, 28, 30], 35)
print('the text\'s [0,0,0,0,5,7,10,14,15,20,21,25,28,30] on Z_35: |N\'| =', a, ' |N_5| =', b)

if mode == 'built':
    while time.time() - T0 < secs:
        n, mods = random.choice(MODSETS)
        A = built(n, mods)
        analyse(A, n)
else:
    # hill climbs: maximise |N'| among multisets that are not large
    while time.time() - T0 < secs:
        n, mods = random.choice(MODSETS[:5] + MODSETS[7:])
        A = built(n, mods)
        nnp, n5, large = analyse(A, n, do16=False)
        cur = -1 if large else nnp
        for step in range(400):
            if time.time() - T0 > secs:
                break
            A2 = list(A)
            t = random.randrange(14)
            q = random.choice(mods)
            r = random.random()
            if r < 0.5:
                u = random.randrange(14)
                newr = A[u] % q
            else:
                newr = random.randrange(q)
            # change the residue of element t modulo q, keep the others
            res = [newr if m == q else A[t] % m for m in mods]
            A2[t] = crt(res, mods)
            nnp2, n52, large2 = analyse(A2, n, do16=False)
            val = -1 if large2 else nnp2
            if val >= cur:
                if val > cur and val >= 20:
                    best.append((val, n52, n, sorted(A2)))
                A, cur = A2, val
print('mode', mode, 'seed', seed, 'seconds', round(time.time() - T0))
for k, v in stats.items():
    print(k, v if not isinstance(v, dict) else dict(sorted(v.items())))
best.sort(reverse=True)
print('climb records (|N\'|, |N_5|, modulus, multiset), at most ten:')
for bb in best[:10]:
    print(bb)
