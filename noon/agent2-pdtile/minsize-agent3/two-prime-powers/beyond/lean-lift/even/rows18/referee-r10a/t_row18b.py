# t_row18b.py -- (made from t_row18.py: T(M) for all five structures as in cells2.py, asserted element by element;
# |S'| <= 34, 66, 74, 130, 140; |S' u N'| <= 610)
# t_row18.py -- eighteen elements with the first split (10,4,4) under a heavy structure: exact counts, referee's counter.
# usage: t_row18.py SEED SECONDS [two|five]
# For the two structures on which "closed" hangs, (4,4,4,4,2) and (6,4,4,2,2), asserted ELEMENT BY ELEMENT:
#   every signing of S' other than the two "u on C, -u on Y and Z" lies in T(M), the two-sided necessary set of
#   cells.py (5) for the matrix M of cell sizes; so |S'| <= 2 + |T(M)| <= 34, 66.
# For all five: |S'| <= 82, 122, 140, 130, 140 (Lemma S); |E| = 6960; the cover; |S'| + |N'| <= 634.
import sys, time, random
sys.path.insert(0, '/home/agent3/lean/lift-check/even/rows18/referee-r10a')
import numpy as np
import rfc

seed, secs = int(sys.argv[1]), float(sys.argv[2])
which = sys.argv[3] if len(sys.argv) > 3 else 'two'
rnd = random.Random(seed)
HEAVY = [(4, 4, 4, 4, 2), (6, 4, 4, 2, 2), (6, 6, 2, 2, 2), (8, 4, 2, 2, 2), (10, 2, 2, 2, 2)]
LS = {HEAVY[0]: 82, HEAVY[1]: 122, HEAVY[2]: 140, HEAVY[3]: 130, HEAVY[4]: 140}
SHARP = {HEAVY[0]: 34, HEAVY[1]: 66, HEAVY[2]: 74, HEAVY[3]: 130, HEAVY[4]: 140}
N18 = {HEAVY[0]: 544, HEAVY[1]: 512, HEAVY[2]: 482, HEAVY[3]: 480, HEAVY[4]: 484}
# (3-part, 5-part, others)
MODS = [(3, 5, 7), (3, 5, 7), (3, 25, 7), (3, 5, 49), (3, 5, 7, 11), (3, 5, 7, 13), (3, 5, 11), (3, 5, 13), (9, 5, 7), (3, 5), (3, 25), (9, 5, 7), (3, 25, 11)]
S18 = rfc.signs(18)


def comps(total, parts):
    if parts == 1:
        yield (total,)
        return
    for x in range(total + 1):
        for r in comps(total - x, parts - 1):
            yield (x,) + r


KS = list(comps(4, 5))


def allev(a):
    return min(a) > 0 and all(x % 2 == 0 for x in a)


def listed(s, a):
    if allev(a):
        return True
    return (s, a) in (((6, 4, 4, 2, 2), (6, 3, 3, 1, 1)), ((8, 4, 2, 2, 2), (8, 3, 1, 1, 1)), ((6, 6, 2, 2, 2), (6, 5, 1, 1, 1)),
                      ((6, 6, 2, 2, 2), (5, 6, 1, 1, 1)), ((10, 2, 2, 2, 2), (10, 1, 1, 1, 1))) or \
        (s == (6, 6, 2, 2, 2) and a[:2] == (5, 5) and sorted(a[2:]) == [0, 2, 2]) or (s == (10, 2, 2, 2, 2) and a[0] == 10 and sorted(a[1:]) == [0, 0, 2, 2])


MATS = {}
for s in HEAVY:
    good, rest = [], []
    for ky in KS:
        for kz in KS:
            c = tuple(z - x - y for x, y, z in zip(ky, kz, s))
            if min(c) < 0:
                continue
            a = tuple(z - x for x, z in zip(kz, s))
            a2 = tuple(z - x for x, z in zip(ky, s))
            (good if (listed(s, a) and listed(s, a2)) else rest).append((c, ky, kz))
    MATS[s] = (good, rest)


def res_q(q, cellof, s, c, ky, kz):
    """residues modulo the prime power q (7, 49, 11 or 13) for the eighteen elements; cellof[i] = (row, column)"""
    p = 7 if q % 7 == 0 else q
    r0 = rnd.randrange(q)
    mode = rnd.choice(['special', 'cells', 'bpat', 'rand', 'cols', 'pairs'])
    n = len(cellof)
    out = [None] * n
    if mode == 'special' and p == 7:
        u = rnd.sample(range(7), 7)
        yz = [u[0], u[0], u[1], u[1]]
        cres = [u[2 + j // 2] for j in range(10)]
        rnd.shuffle(cres)
        yy = yz[:]
        zz = yz[:]
        rnd.shuffle(yy)
        rnd.shuffle(zz)
        lift = (lambda r: r + 7 * rnd.randrange(q // 7)) if rnd.random() < 0.5 else (lambda r: r)
        for i, (r, t) in enumerate(cellof):
            out[i] = lift((cres if r == 0 else (yy if r == 1 else zz)).pop())
        return out
    if mode in ('bpat', 'cols'):
        # by the column sizes of A = C u Y (or of B): six distinct, a triple {r0, r, r}, singles r0
        side = rnd.choice([1, 2, 3])
        for t in range(5):
            idx = [i for i, (r, tt) in enumerate(cellof) if tt == t and (side == 3 or r in (0, side))]
            rest = [i for i, (r, tt) in enumerate(cellof) if tt == t and i not in idx]
            rnd.shuffle(idx)
            k = len(idx)
            if k >= 6:
                pool = [x for x in range(p) if x != r0 % p]
                rnd.shuffle(pool)
                vals = [r0] * (k - 6) + pool[:6]
            elif k in (3, 5):
                x = rnd.randrange(q)
                vals = [r0] + [x] * (k - 1)
            elif k == 1:
                vals = [r0]
            else:
                x = rnd.randrange(q)
                y = rnd.randrange(q)
                vals = [x, x, y, y][:k] if rnd.random() < 0.7 else [rnd.randrange(q) for _ in range(k)]
            for i, v in zip(idx, vals):
                out[i] = v
            for i in rest:
                out[i] = rnd.choice([r0, rnd.randrange(q), rnd.randrange(q)])
        return out
    if mode == 'cells':
        cells = sorted(set(cellof))
        for cell in cells:
            idx = [i for i, cc in enumerate(cellof) if cc == cell]
            m2 = rnd.choice(['same', 'r0', 'distinct', 'pairs', 'rand'])
            if m2 == 'same':
                x = rnd.randrange(q)
                vals = [x] * len(idx)
            elif m2 == 'r0':
                vals = [r0] * len(idx)
            elif m2 == 'distinct':
                pool = list(range(p))
                rnd.shuffle(pool)
                vals = [pool[j % p] for j in range(len(idx))]
            elif m2 == 'pairs':
                vals = []
                while len(vals) < len(idx):
                    x = rnd.randrange(q)
                    vals += [x, x]
                vals = vals[:len(idx)]
            else:
                vals = [rnd.randrange(q) for _ in idx]
            for i, v in zip(idx, vals):
                out[i] = v
        return out
    if mode == 'pairs':
        pool = [rnd.randrange(q) for _ in range(rnd.choice([2, 3, 4, 7]))]
        return [rnd.choice(pool) for _ in range(n)]
    return [rnd.randrange(q) for _ in range(n)]


def tmask(s, c, ky, kz, cellidx):
    sig = {}
    for key, idx in cellidx.items():
        sig[key] = S18[:, idx].sum(axis=1) if idx else np.zeros(S18.shape[0], dtype=np.int64)

    def hset(other):
        a = tuple(c[t] + (ky[t] if other == 1 else kz[t]) for t in range(5))
        D = [sig[(0, t)] - sig[(other, t)] for t in range(5)]
        ok = np.zeros(S18.shape[0], dtype=bool)
        if allev(a):
            for u in (2, -2):
                m = np.ones(S18.shape[0], dtype=bool)
                for t in range(5):
                    m &= (D[t] == u)
                ok |= m
        else:
            def eq(vals):
                m = np.ones(S18.shape[0], dtype=bool)
                for t, v in enumerate(vals):
                    if v is not None:
                        m &= (D[t] == v)
                return m
            if (s, a) in (((6, 4, 4, 2, 2), (6, 3, 3, 1, 1)), ((6, 6, 2, 2, 2), (6, 5, 1, 1, 1))):
                ok = eq([-6, 1, 1, 1, 1]) | eq([6, -1, -1, -1, -1])
            elif (s, a) == ((6, 6, 2, 2, 2), (5, 6, 1, 1, 1)):
                ok = eq([1, -6, 1, 1, 1]) | eq([-1, 6, -1, -1, -1])
            elif (s, a) == ((8, 4, 2, 2, 2), (8, 3, 1, 1, 1)):
                ok = eq([8, 1, 1, 1, 1]) | eq([-6, 1, 1, 1, 1]) | eq([-8, -1, -1, -1, -1]) | eq([6, -1, -1, -1, -1])
            elif (s, a) == ((10, 2, 2, 2, 2), (10, 1, 1, 1, 1)):
                for v in (1, -1):
                    for x in (8, -6, -10):
                        ok |= eq([x * v, v, v, v, v])
            elif s == (6, 6, 2, 2, 2) and a[:2] == (5, 5) and sorted(a[2:]) == [0, 2, 2]:
                ok = eq([5, 5] + [0 if x else None for x in a[2:]]) | eq([-5, -5] + [0 if x else None for x in a[2:]])
            elif s == (10, 2, 2, 2, 2) and a[0] == 10 and sorted(a[1:]) == [0, 0, 2, 2]:
                for x in (10, -10, 2, -2):
                    ok |= eq([x] + [0 if y else None for y in a[1:]])
        return ok
    sY = sum(sig[(1, t)] for t in range(5))
    sZ = sum(sig[(2, t)] for t in range(5))
    sC = sum(sig[(0, t)] for t in range(5))
    special = ((sC == 10) & (sY == -4) & (sZ == -4)) | ((sC == -10) & (sY == 4) & (sZ == 4))
    return hset(1) & hset(2) & (sY == sZ), special


t0 = time.time()
stats = {s: dict(n=0, S=0, N=0, SN=0, out=0, argS=None, argSN=None, spec=0, byT={}) for s in HEAVY}
fails = 0
total = 0
bymod = {}
structs = HEAVY[:2] if which == 'two' else HEAVY
while time.time() - t0 < secs:
    s = rnd.choice(structs)
    good, rest = MATS[s]
    c, ky, kz = rnd.choice(good) if rnd.random() < 0.7 else rnd.choice(rest)
    mods = rnd.choice(MODS)
    q3, q5 = mods[0], mods[1]
    # the elements, ordered by column then row
    cellof = []
    cellidx = {}
    for t in range(5):
        for r, cnt in enumerate((c[t], ky[t], kz[t])):
            cellidx[(r, t)] = list(range(len(cellof), len(cellof) + cnt))
            cellof += [(r, t)] * cnt
    comp = []
    comp.append([(q3 // 3) * r for (r, t) in cellof])           # split level 1 (q3 = 3) or 2 (q3 = 9)
    if q5 == 5:
        comp.append([t for (r, t) in cellof])
    else:
        lev2 = rnd.random() < 0.4
        dm = rnd.choice(['zero', 'rand', 'cells', 'pairs'])
        col5 = []
        cellval = {}
        for (r, t) in cellof:
            if dm == 'zero':
                d = 0
            elif dm == 'rand':
                d = rnd.randrange(5)
            elif dm == 'cells':
                d = cellval.setdefault((r, t), rnd.randrange(5))
            else:
                d = cellval.setdefault(t, rnd.randrange(5)) if rnd.random() < 0.8 else rnd.randrange(5)
            col5.append((5 * t) % 25 if lev2 else (t + 5 * d))
        comp.append(col5)
    for q in mods[2:]:
        comp.append(res_q(q, cellof, s, c, ky, kz))
    n = 1
    for q in mods:
        n *= q
    B = [rfc.crt([cc[i] for cc in comp], list(mods)) for i in range(18)]
    r = rfc.pieces(B, n)
    assert r['split'] == (10, 4, 4), r
    cls = r['_cls']
    assert sorted(cls[0]) == sorted(i for i, (rr, t) in enumerate(cellof) if rr == 0)
    total += 1
    bymod[n] = bymod.get(n, 0) + 1
    st = stats[s]
    st['n'] += 1
    ok = r['cover'] and r['E'] == 6960 and r['EinII'] == 6960 and r['S1'] <= LS[s] and r['N1'] <= N18[s] and r['S1'] + r['N1'] <= 634
    T, special = tmask(s, c, ky, kz, cellidx)
    Sm = r['_Smask']
    nspec = 2 * int((Sm & special).sum())
    inside = bool((Sm & ~special <= T).all())
    ok = ok and inside and r['S1'] <= SHARP[s] and r['S1uN1'] <= 610
    tsize = 2 * int(T.sum())
    key = tsize
    st['byT'][key] = max(st['byT'].get(key, 0), r['S1'])
    st['spec'] = max(st['spec'], nspec)
    if r['S1'] > st['S']:
        st['S'], st['argS'] = r['S1'], (n, sorted(B), c, ky, kz, r['N1'])
    st['N'] = max(st['N'], r['N1'])
    if r['S1'] + r['N1'] > st['SN']:
        st['SN'], st['argSN'] = r['S1'] + r['N1'], (n, sorted(B), c, ky, kz, r['S1'], r['N1'], r['S1uN1'])
    st['out'] = max(st['out'], r['out'])
    st['U'] = max(st.get('U', 0), r['S1uN1'])
    if not ok:
        fails += 1
        print('FAILURE', s, n, sorted(B), c, ky, kz, {k: v for k, v in r.items() if not k.startswith('_')}, 'T', tsize, flush=True)
print('eighteen elements, first split (10,4,4), heavy structure held (referee): seed %d, %d seconds, %d multisets, by modulus %s; failures %d' % (seed, secs, total, dict(sorted(bymod.items())), fails))
for s in structs:
    st = stats[s]
    print(' ', s, ': %d multisets; largest |S\'| %d, |N\'| %d, |S\'| + |N\'| %d, Bad outside F_0 %d; the two special signings met: %d; largest |S\' u N\'| %d' % (st['n'], st['S'], st['N'], st['SN'], st['out'], st['spec'], st.get('U', 0)))
    print('      largest |S\'| by |T(M)|:', dict(sorted(st['byT'].items())))
    print('      at largest |S\'|:', st['argS'])
    print('      at largest |S\'| + |N\'|:', st['argSN'])
print('all assertions passed' if not fails else 'FAILURES: %d' % fails)
