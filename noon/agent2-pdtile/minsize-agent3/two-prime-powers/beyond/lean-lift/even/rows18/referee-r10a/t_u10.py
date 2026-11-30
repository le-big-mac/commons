# t_u10.py -- second look: Remark U for (10,2,2,2,2).  Multisets with first split (10,4,4) and classes (10,2,2,2,2)
# modulo 5, by the kind of the pair (k_Z, k_Y) of Remark U's list: EE, EX, XE, EK, KE, XX, KK, and "other" (a vector not
# of Lemma H on one side).  Exact counts (rfc).  Asserted: |S' \ N'(B)| <= 68; by kind <= 2 + 66, 2 + 30, 2 + 22, 2 + 32,
# and <= 2 for "other"; |S'| <= 140; |N'| <= 484; |S' u N'| <= 552.
# usage: t_u10.py SEED SECONDS
import sys, time, random
sys.path.insert(0, '/home/agent3/lean/lift-check/even/rows18/referee-r10a')
import rfc

seed, secs = int(sys.argv[1]), float(sys.argv[2])
rnd = random.Random(seed)
S = (10, 2, 2, 2, 2)
E = (4, 0, 0, 0, 0)
X = (0, 1, 1, 1, 1)
KS = [(0, 2, 2, 0, 0), (0, 2, 0, 2, 0), (0, 2, 0, 0, 2), (0, 0, 2, 2, 0), (0, 0, 2, 0, 2), (0, 0, 0, 2, 2)]
BOUND = {'EE': 68, 'EX': 32, 'XE': 32, 'EK': 32, 'KE': 32, 'XX': 24, 'KK': 34, 'other': 2}


def comps(total, parts):
    if parts == 1:
        yield (total,)
        return
    for x in range(total + 1):
        for r in comps(total - x, parts - 1):
            yield (x,) + r


ALL = [k for k in comps(4, 5)]
OTHERS = []
for kz in ALL:
    for ky in ALL:
        if all(a + b <= c for a, b, c in zip(kz, ky, S)):
            lz = kz == E or kz == X or kz in KS
            ly = ky == E or ky == X or ky in KS
            if not (lz and ly):
                OTHERS.append((kz, ky))


def pick(kind):
    if kind == 'EE':
        return E, E
    if kind == 'EX':
        return E, X
    if kind == 'XE':
        return X, E
    if kind == 'EK':
        return E, rnd.choice(KS)
    if kind == 'KE':
        return rnd.choice(KS), E
    if kind == 'XX':
        return X, X
    if kind == 'KK':
        k = rnd.choice(KS)
        return k, tuple(0 if t == 0 else 2 - k[t] for t in range(5))
    return rnd.choice(OTHERS)


t0 = time.time()
stats = {}
fails = 0
total = 0
bymod = {}
while time.time() - t0 < secs:
    kind = rnd.choice(['EE', 'EE', 'EX', 'XE', 'EK', 'KE', 'XX', 'XX', 'KK', 'KK', 'other'])
    kz, ky = pick(kind)
    c = tuple(s - a - b for s, a, b in zip(S, kz, ky))
    cellof = []
    cellidx = {}
    for t in range(5):
        for r, cnt in enumerate((c[t], ky[t], kz[t])):
            cellidx[(r, t)] = list(range(len(cellof), len(cellof) + cnt))
            cellof += [(r, t)] * cnt
    mods = rnd.choice([(3, 5, 7), (3, 5, 7), (3, 25, 7), (3, 125, 7), (3, 5, 7, 11), (3, 25), (3, 125), (3, 5, 11), (9, 5, 7), (3, 5, 49)])
    q3, q5 = mods[0], mods[1]
    comp = [[(q3 // 3) * r for (r, t) in cellof]]
    # the 5-part: class t at level 1; deeper digits by a form for the class of ten
    res5 = [t for (r, t) in cellof]
    if q5 > 5:
        ten = [i for i, (r, t) in enumerate(cellof) if t == 0]
        form = rnd.choice(['2^5', '6,1^4', 'two fives', 'same', 'rand'])
        # order the ten: C first (so that with C = c_1 the forms fall on C), shuffled inside the rows half of the time
        if rnd.random() < 0.5:
            rnd.shuffle(ten)
        if form == '2^5':
            digs = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4]
        elif form == '6,1^4':
            digs = [0] * 6 + [1, 2, 3, 4]
        elif form == 'two fives':
            digs = [0, 5, 10, 15, 20, 1, 6, 11, 16, 21] if q5 == 125 else [0, 1, 2, 3, 4, 0, 1, 2, 3, 4]
        elif form == 'same':
            digs = [rnd.randrange(q5 // 5)] * 10
        else:
            digs = [rnd.randrange(q5 // 5) for _ in range(10)]
        for i, d in zip(ten, digs):
            res5[i] = (5 * d) % q5
        for t in range(1, 5):
            idx = [i for i, (r, tt) in enumerate(cellof) if tt == t]
            d = rnd.randrange(q5 // 5)
            for i in idx:
                res5[i] = (t + 5 * (d if rnd.random() < 0.85 else rnd.randrange(q5 // 5))) % q5
    comp.append(res5)
    for q in mods[2:]:
        p = 7 if q % 7 == 0 else q
        mode = rnd.choice(['special', 'aligned', 'aligned', 'pairs', 'rand', 'few'])
        col = [None] * 18
        if mode == 'special' and p == 7:
            u = rnd.sample(range(7), 7)
            pools = {0: [u[2 + j // 2] for j in range(10)], 1: [u[0], u[0], u[1], u[1]], 2: [u[0], u[0], u[1], u[1]]}
            for r in pools:
                rnd.shuffle(pools[r])
            for i, (r, t) in enumerate(cellof):
                col[i] = pools[r].pop()
        elif mode == 'aligned':
            # the single elements and Y, Z at r0; the ten: copies of r0 and distinct others (p = 7: (5,1^6) or (3,1^6)
            # with a single element; p = 11: all distinct, eleven with a single element)
            r0 = rnd.randrange(p)
            ten = [i for i, (r, t) in enumerate(cellof) if t == 0]
            rnd.shuffle(ten)
            others = [x for x in range(p) if x != r0]
            rnd.shuffle(others)
            if p == 7:
                vals = [r0] * 4 + others[:6]
            else:
                vals = others[:10]
            for i, v in zip(ten, vals):
                col[i] = v
            for i in range(18):
                if col[i] is None:
                    col[i] = r0 if rnd.random() < 0.9 else rnd.randrange(p)
            # pairs of one row in one class share the residue
            for t in range(1, 5):
                for r in (0, 1, 2):
                    ids = cellidx[(r, t)]
                    if len(ids) == 2:
                        col[ids[1]] = col[ids[0]]
        elif mode == 'pairs':
            for key, ids in cellidx.items():
                for j in range(0, len(ids), 2):
                    x = rnd.randrange(q)
                    for i in ids[j:j + 2]:
                        col[i] = x
        elif mode == 'few':
            pool = [rnd.randrange(q) for _ in range(rnd.choice([2, 3, 4]))]
            col = [rnd.choice(pool) for _ in range(18)]
        else:
            col = [rnd.randrange(q) for _ in range(18)]
        col = [x if x is not None else rnd.randrange(q) for x in col]
        comp.append(col)
    n = 1
    for q in mods:
        n *= q
    B = [rfc.crt([cc[i] for cc in comp], list(mods)) for i in range(18)]
    r = rfc.pieces(B, n)
    assert r['split'] == (10, 4, 4)
    cl5 = tuple(sorted((sum(1 for b in B if b % 5 == t) for t in range(5)), reverse=True))
    assert cl5 == S
    out = r['S1'] - r['S1nN1']
    total += 1
    bymod[n] = bymod.get(n, 0) + 1
    st = stats.setdefault(kind, dict(n=0, out=0, S=0, N=0, U=0, arg=None))
    st['n'] += 1
    st['S'] = max(st['S'], r['S1'])
    st['N'] = max(st['N'], r['N1'])
    if r['S1uN1'] > st['U']:
        st['argU'] = (n, sorted(B), r['S1'], r['N1'], r['S1uN1'], r['bad'])
    st['U'] = max(st['U'], r['S1uN1'])
    if out > st['out']:
        st['out'], st['arg'] = out, (n, sorted(B), r['S1'], r['N1'], r['S1uN1'])
    ok = out <= BOUND[kind] and out <= 68 and r['S1'] <= 140 and r['N1'] <= 484 and r['S1uN1'] <= 552 and r['cover'] and r['E'] == 6960
    if not ok:
        fails += 1
        print('FAILURE', kind, kz, ky, n, sorted(B), {k: v for k, v in r.items() if not k.startswith('_')}, flush=True)
print('Remark U under (10,2,2,2,2) (referee, second look): seed %d, %d seconds, %d multisets, by modulus %s; failures %d' % (seed, secs, total, dict(sorted(bymod.items())), fails))
for kind in ['EE', 'EX', 'XE', 'EK', 'KE', 'XX', 'KK', 'other']:
    st = stats.get(kind)
    if st:
        print('  %-5s: %d multisets; largest |S\' outside N\'| %d (asserted <= %d); largest |S\'| %d, |N\'| %d, |S\' u N\'| %d; at the largest: %s' % (kind, st['n'], st['out'], BOUND[kind], st['S'], st['N'], st['U'], st['arg']))
for kind in ['EE', 'XX', 'KK']:
    if kind in stats and 'argU' in stats[kind]:
        print('  %s: at the largest union: %s' % (kind, stats[kind]['argU']))
print('all assertions passed' if not fails else 'FAILURES: %d' % fails)
