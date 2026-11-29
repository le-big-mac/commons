# The test copy: Theorem A14's table against exact counts (ex14.analyse, from the definition), on fourteen-element
# multisets built with each first split and annealed inside the split for three objectives in turn.
# usage: rows14.py SEED SECONDS OUTFILE FAILFILE
import sys, math, random, time
import ex14

TABLE = {  # split: (II \ F_0 [for two classes the number "in itself"], III \ F_0, Bad \ F_0)
    (14,): (0, 0, 34), (13, 1): (0, 0, 34), (12, 2): (16, 308, 342), (12, 1, 1): (330, 0, 364),
    (11, 3): (0, 468, 502), (11, 2, 1): (0, 0, 34), (10, 4): (12, 240, 274), (10, 3, 1): (276, 0, 310),
    (10, 2, 2): (436, 160, 614), (9, 5): (52, 570, 604), (9, 4, 1): (254, 0, 288), (9, 3, 2): (176, 252, 462),
    (8, 6): (0, 316, 350), (8, 5, 1): (260, 0, 294), (8, 4, 2): (460, 96, 590), (8, 3, 3): (276, 172, 482),
    (7, 7): (64, 462, 496), (7, 6, 1): (280, 0, 314), (7, 5, 2): (104, 256, 394), (7, 4, 3): (312, 216, 562),
    (6, 6, 2): (450, 120, 604), (6, 5, 3): (260, 232, 526), (6, 4, 4): (494, 72, 600), (5, 5, 4): (338, 192, 564),
}
PRIORITY = [(6, 6, 2), (9, 5), (6, 4, 4), (8, 4, 2), (7, 4, 3), (5, 5, 4), (7, 7), (11, 3)]
MODULI = [45] * 3 + [135] * 8 + [315] * 3 + [405] * 2 + [189] * 2 + [225] + [105] + [945] + [675] + [567]
SHAPES5 = [(4, 4, 2, 2, 2), (6, 2, 2, 2, 2), (10, 1, 1, 1, 1), (14,), (7, 7), (8, 6), (12, 2), (10, 4), (5, 5, 4),
           (3, 3, 3, 3, 2), (6, 5, 1, 1, 1), (8, 2, 2, 1, 1), (5, 3, 2, 2, 2), (4, 4, 4, 2), (6, 4, 4), (8, 4, 2)]
SHAPES7 = [(2,) * 7, (14,), (8, 1, 1, 1, 1, 1, 1), (7, 7), (6, 3, 1, 1, 1, 1, 1), (4, 4, 2, 2, 2), (12, 2), (10, 4),
           (3, 3, 2, 2, 2, 1, 1), (4, 3, 3, 1, 1, 1, 1), (5, 4, 1, 1, 1, 1, 1), (6, 6, 2), (8, 6)]


def factor(n):
    f = {}
    p = 3
    while n > 1:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
        p += 2
    return f


def crt(res):  # list of (residue, modulus), pairwise coprime
    x, M = 0, 1
    for r, q in res:
        t = ((r - x) * pow(M, -1, q)) % q
        x += M * t
        M *= q
    return x % M


def composition(sz, rng):
    c = [0, 0, 0]
    kind = rng.random()
    if kind < 0.5:      # as even as possible, or by pairs
        parts = rng.choice([1, 2, 3, 3])
        for i in range(sz):
            c[i % parts] += 1
        if rng.random() < 0.3 and sz >= 4 and parts == 3:
            c = [sz - 2, 1, 1]
    else:
        for i in range(sz):
            c[rng.randrange(3)] += 1
    rng.shuffle(c)
    return c


def build(split, n, j0, rng):
    f = factor(n)
    a = f.get(3, 0)
    m = 14
    # the 3-part
    if split == (14,):
        c = rng.randrange(3 ** a)
        three = [c] * m
        cls = [0] * m
    else:
        digs = [0, 1, 2]
        rng.shuffle(digs)
        c = rng.randrange(3 ** (j0 - 1))
        three, cls = [], []
        rest = a - j0
        for ci, (sz, t) in enumerate(zip(split, digs)):
            base = c + t * 3 ** (j0 - 1)
            if rest == 0:
                vals = [0] * sz
            else:
                mode = rng.random()
                if mode < 0.45:
                    comp = composition(sz, rng)
                    vals = []
                    for u, cnt in enumerate(comp):
                        pool = [rng.randrange(3 ** (rest - 1)) for _ in range(rng.choice([1, 1, 2, 3]))] if rest > 1 else [0]
                        vals += [u + 3 * rng.choice(pool) for _ in range(cnt)]
                elif mode < 0.8:
                    pool = [rng.randrange(3 ** rest) for _ in range(rng.choice([1, 2, 3, 4]))]
                    vals = [rng.choice(pool) for _ in range(sz)]
                else:
                    vals = [rng.randrange(3 ** rest) for _ in range(sz)]
            three += [base + 3 ** j0 * v for v in vals]
            cls += [ci] * sz
    parts = [[(three[i], 3 ** a)] for i in range(m)]
    for q, k in f.items():
        if q == 3:
            continue
        mode = rng.random()
        shapes = SHAPES5 if q == 5 else SHAPES7 if q == 7 else [(14,), (4, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1), (7, 7)]
        if mode < 0.6:
            sh = list(rng.choice(shapes))
            vals = rng.sample(range(q), len(sh)) if len(sh) <= q else [rng.randrange(q) for _ in sh]
            low = []
            for v, cnt in zip(vals, sh):
                low += [v] * cnt
            if rng.random() < 0.5:
                rng.shuffle(low)
        elif mode < 0.85:
            pool = [rng.randrange(q) for _ in range(rng.choice([1, 2, 3, 5]))]
            low = [rng.choice(pool) for _ in range(m)]
        else:
            low = [rng.randrange(q) for _ in range(m)]
        if k > 1:
            hp = [rng.randrange(q ** (k - 1)) for _ in range(rng.choice([1, 1, 2, 3]))]
            low = [l + q * rng.choice(hp) for l in low]
        for i in range(m):
            parts[i].append((low[i], q ** k))
    B = [crt(p) for p in parts]
    if rng.random() < 0.45:      # pairs of equal elements inside the classes
        byc = {}
        for i in range(m):
            byc.setdefault(cls[i], []).append(i)
        for ci, idx in byc.items():
            rng.shuffle(idx)
            for t in range(0, len(idx) - 1, 2):
                if rng.random() < 0.85:
                    B[idx[t + 1]] = B[idx[t]]
    return sorted(B)


def move(B, n, j0, rng, f, a):
    B = list(B)
    m = len(B)
    i = rng.randrange(m)
    mates = [j for j in range(m) if j != i and B[j] == B[i]]
    old = B[i]
    kind = rng.random()
    P3 = 3 ** a
    r = n // P3
    if kind < 0.25:
        p = rng.choice(list(f))
        new = (old + rng.randrange(1, p) * (n // p)) % n
    elif kind < 0.45:
        j = rng.randrange(m)
        new = B[j]
    elif kind < 0.65:
        step = 3 ** (j0 if j0 else a)
        new = (old + step * rng.randrange(n // step)) % n
    elif kind < 0.85:
        j = rng.randrange(m)
        new = crt([(old % P3, P3), (B[j] % r, r)]) if r > 1 else old
    else:
        j = rng.randrange(m)
        new = crt([(B[j] % P3, P3), (old % r, r)]) if r > 1 else B[j]
    B[i] = new
    if mates and rng.random() < 0.6:
        B[mates[0]] = new
    return sorted(B)


def main():
    seed, seconds, outname, failname = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3], sys.argv[4]
    rng = random.Random(seed)
    out = open(outname, 'w')
    stats = {s: dict(analysed=0, starts=0, beyond=0, II0=0, III0=0, Np=0, total=0, best=None, lvl2=0) for s in TABLE}
    nfail = 0
    t00 = time.time()

    def check(st, B, n):
        nonlocal nfail
        s = st['split']
        row = TABLE[s]
        errs = []
        if st['II0'] > row[0]:
            errs.append('II %d > %d' % (st['II0'], row[0]))
        if st['III0'] > row[1]:
            errs.append('III %d > %d' % (st['III0'], row[1]))
        if st['Np'] > 34:
            errs.append("N' %d > 34" % st['Np'])
        if st['beyond'] > row[2]:
            errs.append('Bad outside F_0 %d > %d' % (st['beyond'], row[2]))
        if st['total'] > 4046:
            errs.append('TOTAL %d > 4046' % st['total'])
        if len(s) == 2 and st['IInotN'] > 0:
            errs.append("two classes: II outside F_0 and N' has %d" % st['IInotN'])
        if st['lowNotN'] > 0:
            errs.append('Lemma T: bad below the split level but not at a divisor prime to 3: %d' % st['lowNotN'])
        if s == (10, 2, 2) and (st['IIx'] > 428 or st['IIIx'] > 152):
            errs.append("(10,2,2): II outside N' %d, III outside N' %d" % (st['IIx'], st['IIIx']))
        if errs:
            nfail += 1
            fc = ex14.floatcount(B, n)
            with open(failname, 'a') as ff:
                ff.write('FAILURE split %s level %s Z_%d %s: %s ; counts %s ; floating-point recount %d\n'
                         % (s, st['j0'], n, B, errs, st, fc[0]))
        d = stats[s]
        d['analysed'] += 1
        if st['j0'] == 2:
            d['lvl2'] += 1
        for k in ('II0', 'III0', 'Np', 'total'):
            d[k] = max(d[k], st[k])
        if st['beyond'] > d['beyond']:
            d['beyond'] = st['beyond']
            d['best'] = (n, list(B), st['II0'], st['III0'], st['Np'])

    # second variant: only the rows near 614 and the rows with odd classes, longer annealings
    order = PRIORITY + [(7, 5, 2), (6, 5, 3), (9, 3, 2), (8, 3, 3)]
    weight = {s: (2.0 if s in PRIORITY else 1.0) for s in order}
    W = sum(weight.values())
    objs = ['beyond', 'III0', 'II0']
    for s in order:
        tslice = seconds * weight[s] / W
        t0 = time.time()
        run = 0
        while time.time() - t0 < tslice:
            n = rng.choice(MODULI)
            f = factor(n)
            a = f.get(3, 0)
            j0 = 2 if (a >= 3 and rng.random() < 0.2) else 1
            obj = objs[run % 3] if len(s) > 1 else 'Np'
            if s == (14,):
                obj = 'Np'
            if obj == 'III0' and (a <= j0 or TABLE[s][1] == 0):
                obj = 'beyond'
            run += 1
            B = build(s, n, j0, rng)
            st = ex14.analyse(B, n)
            if st['split'] != s:
                continue
            want = (st['j0'], s)
            stats[s]['starts'] += 1
            check(st, B, n)
            val = st[obj]
            steps = 300 if n <= 135 else 140 if n <= 405 else 50
            for it in range(steps):
                if time.time() - t0 > tslice:
                    break
                C = move(B, n, st['j0'], rng, f, a)
                if C == B:
                    continue
                st2 = ex14.analyse(C, n)
                if (st2['j0'], st2['split']) != want:
                    continue
                check(st2, C, n)
                v2 = st2[obj]
                T = 4.0 * (1 - it / steps) + 0.4
                if v2 >= val or rng.random() < math.exp((v2 - val) / T):
                    B, val = C, v2
        d = stats[s]
        row = TABLE[s]
        out.write('split %s: starts %d, multisets analysed %d (split at level 2: %d); largest met: II\\F0 %d (row %d), '
                  'III\\F0 %d (row %d), N\' %d, Bad\\F0 %d (row %d), bad signings %d; best: %s\n'
                  % (s, d['starts'], d['analysed'], d['lvl2'], d['II0'], row[0], d['III0'], row[1], d['Np'], d['beyond'],
                     row[2], d['total'], d['best']))
        out.flush()
    out.write('seed %d: multisets analysed exactly %d, starts %d, failures %d, seconds %d\n'
              % (seed, sum(d['analysed'] for d in stats.values()), sum(d['starts'] for d in stats.values()), nfail,
                 time.time() - t00))
    out.close()


main()
