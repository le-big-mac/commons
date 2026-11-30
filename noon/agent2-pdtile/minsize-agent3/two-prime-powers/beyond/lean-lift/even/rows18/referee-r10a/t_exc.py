# t_exc.py -- the matrices of cell sizes for which BOTH C u Y and C u Z have an exceptional vector of Lemma H (b), (c):
# built so that the exceptional signings are really bad (residues modulo 7 aligned on both sides; a deeper level of 5
# for (c)), then perturbed.  Exact counts (rfc).  Asserted: every signing of S' other than the two special ones
# satisfies the two-sided sum conditions of cells2.py; |S'| <= 34, 66, 74, 130, 140; |S' u N'| <= 610.
# usage: t_exc.py SEED SECONDS
import sys, time, random
sys.path.insert(0, '/home/agent3/lean/lift-check/even/rows18/referee-r10a')
import numpy as np
import rfc

seed, secs = int(sys.argv[1]), float(sys.argv[2])
rnd = random.Random(seed)
S18 = rfc.signs(18)
NS = S18.shape[0]
SHARP = {(4, 4, 4, 4, 2): 34, (6, 4, 4, 2, 2): 66, (6, 6, 2, 2, 2): 74, (8, 4, 2, 2, 2): 130, (10, 2, 2, 2, 2): 140}
# (s, C, Y, Z, kind)
CASES = [
    ((6, 4, 4, 2, 2), (6, 2, 2, 0, 0), (0, 1, 1, 1, 1), (0, 1, 1, 1, 1), 'b'),
    ((8, 4, 2, 2, 2), (8, 2, 0, 0, 0), (0, 1, 1, 1, 1), (0, 1, 1, 1, 1), 'b'),
    ((6, 6, 2, 2, 2), (6, 4, 0, 0, 0), (0, 1, 1, 1, 1), (0, 1, 1, 1, 1), 'b'),
    ((6, 6, 2, 2, 2), (5, 5, 0, 0, 0), (0, 1, 1, 1, 1), (1, 0, 1, 1, 1), 'b'),
    ((10, 2, 2, 2, 2), (10, 0, 0, 0, 0), (0, 1, 1, 1, 1), (0, 1, 1, 1, 1), 'b'),
    ((10, 2, 2, 2, 2), (10, 0, 0, 0, 0), (0, 2, 2, 0, 0), (0, 0, 0, 2, 2), 'c'),
    ((6, 6, 2, 2, 2), (4, 4, 2, 0, 0), (1, 1, 0, 2, 0), (1, 1, 0, 0, 2), 'c'),
]


for _s, _c, _y, _z, _k in CASES:
    assert tuple(x + y + z for x, y, z in zip(_c, _y, _z)) == _s, (_s, _c, _y, _z)


def allowed(s, a, D):
    def eq(vals):
        m = np.ones(NS, dtype=bool)
        for t, v in enumerate(vals):
            if v is not None:
                m &= (D[t] == v)
        return m
    if min(a) > 0 and all(x % 2 == 0 for x in a):
        return eq([2] * 5) | eq([-2] * 5)
    if (s, a) in (((6, 4, 4, 2, 2), (6, 3, 3, 1, 1)), ((6, 6, 2, 2, 2), (6, 5, 1, 1, 1))):
        return eq([-6, 1, 1, 1, 1]) | eq([6, -1, -1, -1, -1])
    if (s, a) == ((6, 6, 2, 2, 2), (5, 6, 1, 1, 1)):
        return eq([1, -6, 1, 1, 1]) | eq([-1, 6, -1, -1, -1])
    if (s, a) == ((8, 4, 2, 2, 2), (8, 3, 1, 1, 1)):
        return eq([8, 1, 1, 1, 1]) | eq([-6, 1, 1, 1, 1]) | eq([-8, -1, -1, -1, -1]) | eq([6, -1, -1, -1, -1])
    if (s, a) == ((10, 2, 2, 2, 2), (10, 1, 1, 1, 1)):
        m = np.zeros(NS, dtype=bool)
        for v in (1, -1):
            for x in (8, -6, -10):
                m |= eq([x * v, v, v, v, v])
        return m
    if s == (6, 6, 2, 2, 2) and a[:2] == (5, 5) and sorted(a[2:]) == [0, 2, 2]:
        return eq([5, 5] + [0 if x else None for x in a[2:]]) | eq([-5, -5] + [0 if x else None for x in a[2:]])
    if s == (10, 2, 2, 2, 2) and a[0] == 10 and sorted(a[1:]) == [0, 0, 2, 2]:
        m = np.zeros(NS, dtype=bool)
        for x in (10, -10, 2, -2):
            m |= eq([x] + [0 if y else None for y in a[1:]])
        return m
    return np.zeros(NS, dtype=bool)


t0 = time.time()
stats = {}
fails = 0
total = 0
while time.time() - t0 < secs:
    ci = rnd.randrange(len(CASES))
    s, c, ky, kz, kind = CASES[ci]
    cellof = []
    cellidx = {}
    for t in range(5):
        for r, cnt in enumerate((c[t], ky[t], kz[t])):
            cellidx[(r, t)] = list(range(len(cellof), len(cellof) + cnt))
            cellof += [(r, t)] * cnt
    r0 = 0
    use7 = True
    q5 = 5
    res5 = [t for (r, t) in cellof]
    res7 = [None] * 18
    if kind == 'b':
        for t in range(5):
            ci_ = cellidx[(0, t)]
            others = cellidx[(1, t)] + cellidx[(2, t)]
            for i in others:
                res7[i] = 0
            k = len(ci_)
            if k >= 6:
                pool = [1, 2, 3, 4, 5, 6]
                rnd.shuffle(pool)
                vals = [0] * (k - 6) + pool
            elif k == 5:      # with the single element of the other class: six elements, sum 0 at 7
                x, y = rnd.randrange(7), rnd.randrange(7)
                vals = [0, x, x, y, y]
            elif k == 4:
                x, y = rnd.randrange(7), rnd.randrange(7)
                vals = [x, x, y, y]
            elif k == 2:
                x = rnd.randrange(7)
                vals = [x, x]
            else:
                vals = [rnd.randrange(7) for _ in range(k)]
            for i, v in zip(ci_, vals):
                res7[i] = v
    else:
        # a level of 5 below level 1: modulus 25 (or 125); the pairs are one subclass each; the class of ten (or the
        # two fives) splits one level further down
        q5 = rnd.choice([25, 25, 125])
        form = rnd.choice(['2^5', '6,1^4', 'two fives']) if s == (10, 2, 2, 2, 2) else 'fives'
        for t in range(5):
            idx = [i for i, (r, tt) in enumerate(cellof) if tt == t]
            if len(idx) == 10:
                if form == '2^5':
                    digs = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4]
                elif form == '6,1^4':
                    digs = [0] * 6 + [1, 2, 3, 4]
                    pool = [1, 2, 3, 4, 5, 6]
                    rnd.shuffle(pool)
                    for i, v in zip(idx, pool + [0, 0, 0, 0]):
                        res7[i] = v
                else:
                    digs = [0, 5, 10, 15, 20, 1, 6, 11, 16, 21] if q5 == 125 else [0, 0, 1, 1, 2, 2, 3, 3, 4, 4]
                for i, d in zip(idx, digs):
                    res5[i] = (t + 5 * d) % q5
            elif len(idx) >= 5:
                # the five elements of C u Y (and of C u Z) in this class: distinct digits; the sixth shares one
                order = cellidx[(0, t)] + cellidx[(1, t)] + cellidx[(2, t)]
                digs = [0, 1, 2, 3, 4, 4] if len(cellidx[(0, t)]) == 4 else [0, 1, 2, 3, 4, rnd.randrange(5)]
                for i, d in zip(order, digs):
                    res5[i] = (t + 5 * d) % q5
            else:
                d = rnd.randrange(q5 // 5)
                for i in idx:
                    res5[i] = (t + 5 * d) % q5
        for i in range(18):
            if res7[i] is None:
                res7[i] = 0 if rnd.random() < 0.6 else rnd.randrange(7)
        # pairs share the residue modulo 7
        for t in range(5):
            for r in (1, 2):
                ids = cellidx[(r, t)]
                if len(ids) == 2:
                    res7[ids[1]] = res7[ids[0]]
    # perturb
    pert = rnd.random()
    if pert < 0.25:
        i = rnd.randrange(18)
        res7[i] = rnd.randrange(7)
    elif pert < 0.35:
        mult = rnd.randrange(1, 7)
        sh = rnd.randrange(7)
        res7 = [(mult * v + sh) % 7 for v in res7]
    mods = [3, q5, 7]
    comp = [[r for (r, t) in cellof], res5, res7]
    n = 3 * q5 * 7
    B = [rfc.crt([cc[i] for cc in comp], mods) for i in range(18)]
    res = rfc.pieces(B, n)
    assert res['split'] == (10, 4, 4)
    sig = {key: (S18[:, idx].sum(axis=1) if idx else np.zeros(NS, dtype=np.int64)) for key, idx in cellidx.items()}
    a = tuple(c[t] + ky[t] for t in range(5))
    a2 = tuple(c[t] + kz[t] for t in range(5))
    m1 = allowed(s, a, [sig[(0, t)] - sig[(1, t)] for t in range(5)])
    m2 = allowed(s, a2, [sig[(0, t)] - sig[(2, t)] for t in range(5)])
    sC = sum(sig[(0, t)] for t in range(5))
    sY = sum(sig[(1, t)] for t in range(5))
    sZ = sum(sig[(2, t)] for t in range(5))
    special = ((sC == 10) & (sY == -4) & (sZ == -4)) | ((sC == -10) & (sY == 4) & (sZ == 4))
    T = m1 & m2 & (sY == sZ)
    Sm = res['_Smask']
    ok = bool((Sm & ~special <= T).all()) and res['S1'] <= SHARP[s] and res['S1uN1'] <= 610 and res['cover'] and res['E'] == 6960
    total += 1
    st = stats.setdefault(ci, [0, 0, 0, 0, None])
    st[0] += 1
    if res['S1'] > st[1]:
        st[1], st[4] = res['S1'], (n, sorted(B), res['N1'], res['S1uN1'])
    st[2] = max(st[2], res['N1'])
    st[3] = max(st[3], res['S1uN1'])
    if not ok:
        fails += 1
        print('FAILURE', s, c, ky, kz, n, sorted(B), {k: v for k, v in res.items() if not k.startswith('_')}, flush=True)
print('exceptional vectors on both sides (referee): seed %d, %d seconds, %d multisets; failures %d' % (seed, secs, total, fails))
for ci, (s, c, ky, kz, kind) in enumerate(CASES):
    st = stats.get(ci, [0, 0, 0, 0, None])
    print('  s = %s, C %s, Y %s, Z %s (case %s): %d multisets; largest |S\'| %d, |N\'| %d, |S\' u N\'| %d; at largest |S\'|: %s' % (s, c, ky, kz, kind, st[0], st[1], st[2], st[3], st[4]))
print('all assertions passed' if not fails else 'FAILURES: %d' % fails)
