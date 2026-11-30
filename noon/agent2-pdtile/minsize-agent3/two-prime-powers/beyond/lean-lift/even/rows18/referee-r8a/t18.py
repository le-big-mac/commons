# Referee's test of Lemma E864 (2), (3): multisets of eighteen elements with first split (8,6,4) that are one
# full group (4,4,4,4,2) or (6,4,4,2,2) at level 1 or 2 of 5, with EVERY deal of the five classes to X, Y, Z.
# All signings of the whole multiset, every divisor of the modulus, exact arithmetic (rc.py).
# usage: t18.py STRUCT(4 or 6) SEED SECONDS PHASE(deals|mix)
import sys, time, random, itertools
import numpy as np
import rc

which = sys.argv[1]; seed = int(sys.argv[2]); secs = float(sys.argv[3]); phase = sys.argv[4]
s = (4, 4, 4, 4, 2) if which == '4' else (6, 4, 4, 2, 2)
rnd = random.Random(seed)
t0 = time.time()

def vectors(total, cap):
    return [v for v in itertools.product(*[range(c + 1) for c in cap]) if sum(v) == total]
DEALS = []
for kx in vectors(8, s):
    rest = tuple(a - b for a, b in zip(s, kx))
    for ky in vectors(6, rest):
        kz = tuple(a - b for a, b in zip(rest, ky))
        assert sum(kz) == 4
        DEALS.append((kx, ky, kz))
print('structure %s: %d deals (k_X, k_Y, k_Z)' % (s, len(DEALS)), flush=True)

def crt_build(m, parts):
    # parts: list of (modulus, residues list); returns elements modulo prod
    out = []
    n = len(parts[0][1])
    for j in range(n):
        x = 0; M = 1
        for q, rs in parts:
            r = rs[j] % q
            while x % q != r:
                x += M
            M *= q
        out.append(x)
    return out

SX = rc.signs(18)
def analyse(B, n):
    """B on Z_n, n = 3m, 3 does not divide m.  Everything from the definition."""
    m = n // 3
    assert n % 3 == 0 and m % 3 != 0
    cls = {}
    for idx, b in enumerate(B):
        cls.setdefault(b % 3, []).append(idx)
    parts = sorted(cls.values(), key=len, reverse=True)
    assert [len(p) for p in parts] == [8, 6, 4]
    X, Y, Z = parts
    divs = rc.divisors(n)
    bm = rc.bad_masks(B, divs)
    tot = SX.sum(axis=1)
    F0 = (tot == 0)
    assert np.array_equal(F0, bm[1])
    N = np.zeros(len(tot), dtype=bool); II = np.zeros(len(tot), dtype=bool)
    for d in divs:
        if d % 3:
            N |= bm[d]
        else:
            II |= bm[d]
    sx = SX[:, X].sum(axis=1); sy = SX[:, Y].sum(axis=1); sz = SX[:, Z].sum(axis=1)
    eq = (sx == sy) & (sy == sz)
    E = eq & (sx != 0)
    assert 2 * int(E.sum()) == 7056 and not np.any(E & ~II)
    Sp = II & ~F0 & ~eq
    Np = N & ~F0
    bad_out = (N | II) & ~F0
    assert np.array_equal(bad_out, E | Sp | Np)
    TX = Sp & (sx != sy) & (sx != sz); TY = Sp & (sy != sx) & (sy != sz); TZ = Sp & (sz != sx) & (sz != sy)
    assert np.array_equal(Sp, TX | TY | TZ)
    # how many signings of S' have three different sums (they lie in T_X, T_Y and T_Z)
    all3 = Sp & (sx != sy) & (sx != sz) & (sy != sz)
    r = dict(all3=2 * int(all3.sum()), X=X, Y=Y, Z=Z, Sp=2 * int(Sp.sum()), Np=2 * int(Np.sum()), SN=2 * int((Sp | Np).sum()),
             TX=2 * int(TX.sum()), TY=2 * int(TY.sum()), TZ=2 * int(TZ.sum()), badout=2 * int(bad_out.sum()),
             sx=sx, sy=sy, TXmask=TX, m=m)
    return r

def sub(B, idxs):
    return [B[i] for i in idxs]

stat = {}
def inc(k, v=1):
    stat[k] = stat.get(k, 0) + v
def mx(k, v, what=None):
    if v > stat.get(k, (-1, None))[0]:
        stat[k] = (v, what)
fails = []
def need(cond, name, B, n, extra=None):
    if not cond:
        fails.append((name, n, sorted(B), extra))

def structure_of(B, m):
    """(i, labels) if B is one full group at level i of 5, labels: element index -> class modulo 5^i"""
    for i in range(1, rc.vp(m, 5) + 1):
        if len(set(b % 5 ** (i - 1) for b in B)) == 1 and len(set(b % 5 ** i for b in B)) == 5:
            return i
    return None

def check(B, n, tag):
    r = analyse(B, n)
    m = r['m']
    i = structure_of(B, m)
    assert i is not None
    q = 5 ** i
    sizes = rc.class_sizes(B, q)
    assert tuple(sorted(sizes.values(), reverse=True)) == s
    # order the classes: by size descending (ties by residue)
    order = sorted(sizes, key=lambda c: (-sizes[c], c))
    X, Y, Z = r['X'], r['Y'], r['Z']
    def vec(idxs):
        return tuple(sum(1 for j in idxs if B[j] % q == c) for c in order)
    kX, kY, kZ = vec(X), vec(Y), vec(Z)
    AX = sub(B, Y + Z); AY = sub(B, X + Z); AZ = sub(B, X + Y)
    mkX, bX = rc.nprime_mask([b % m for b in AX], m)
    mkY, bY = rc.nprime_mask([b % m for b in AY], m)
    mkZ, bZ = rc.nprime_mask([b % m for b in AZ], m)
    nX, nY, nZ = 2 * int(mkX.sum()), 2 * int(mkY.sum()), 2 * int(mkZ.sum())
    inc('multisets, ' + tag)
    inc('multisets')
    # (1) and the general numbers
    need(nX <= 2 and nY in (0, 4, 6, 8) and nZ <= 34, 'numbers 2, 8, 34', B, n, (nX, nY, nZ))
    need(r['TX'] <= nY * nZ // 2 and r['TY'] <= nX * nZ // 2 and r['TZ'] <= nX * nY // 2, '(1)', B, n, (r['TX'], r['TY'], r['TZ'], nX, nY, nZ))
    need(r['Sp'] + r['Np'] <= 662, '(4): 662', B, n, (r['Sp'], r['Np']))
    # REFEREE: a signing of S' with three different sums needs n_X, n_Y, n_Z all not 0
    need(r['all3'] == 0 or (nX and nY and nZ), 'REFEREE: three different sums need all three n_C', B, n, (r['all3'], nX, nY, nZ))
    mx('largest number of signings of S-prime with three different sums', r['all3'], (n, sorted(B)))
    mx('largest S-prime + N-prime', r['Sp'] + r['Np'], (r['Sp'], r['Np'], n, sorted(B)))
    mx('largest N-prime of B', r['Np'], None)
    mx('largest S-prime', r['Sp'], (kX, kY, kZ, (nX, nY, nZ), n, sorted(B)))
    mx('largest n_X', nX); mx('largest n_Y', nY); mx('largest n_Z', nZ)
    if nX: inc('n_X not 0')
    if nY: inc('n_Y = %d' % nY)
    if nZ > 2: inc('n_Z > 2')
    if nX and nY and nZ: inc('n_X, n_Y, n_Z all not 0')
    # sums on the classes for the sub-multisets
    def class_sums(A):
        SA = rc.signs(len(A))
        ind = np.array([[1.0 if a % q == c else 0.0 for c in order] for a in A])
        return SA, SA @ ind
    if s == (4, 4, 4, 4, 2):
        need(r['Np'] <= 544, 'N18: 544', B, n, r['Np'])
        # (A)
        need((nX == 0) or kX == (2, 2, 2, 2, 0), '(A)', B, n, (kX, nX))
        if kX == (2, 2, 2, 2, 0): inc('k_X = (2,2,2,2,0)'); mx('n_X when k_X = (2,2,2,2,0)', nX)
        # (B)
        formB = (kY[4] == 0 and sorted(kY[:4]) == [0, 2, 2, 2])
        need((nY == 0) or formB, '(B) vector', B, n, (kY, nY))
        if formB:
            inc('k_Y of the form of (B)')
            need(nY == 8, '(B) then n_Y = 8', B, n, (kY, nY))
            SA, cs = class_sums(AY)
            five = np.all(cs == 2, axis=1) | np.all(cs == -2, axis=1)
            need(np.array_equal(five, mkY), '(B) the set', B, n, kY)
        # (C)
        SA, cs = class_sums(AZ)
        five = np.all(cs == cs[:, :1], axis=1) & (cs[:, 0] != 0)
        same = np.zeros(len(five), dtype=bool); same[0] = True
        need(not np.any(mkZ & ~five & ~same), '(C) the set', B, n, (kZ, nZ))
        formC = (kZ[4] == 0 and sorted(kZ[:4]) == [0, 0, 2, 2])
        need(nZ <= 2 or formC, '(C) vector', B, n, (kZ, nZ))
        if nZ in (2, 34) and mkZ[0]: inc('fourteen equal signs in N-prime of X u Y')
        # the bounds
        need(r['Sp'] <= 34, '(2): 34', B, n, r['Sp'])
        if nX == 0:
            need(r['Sp'] <= 20, '(2): 20 if n_X = 0', B, n, r['Sp'])
            mx('largest S-prime, n_X = 0', r['Sp'], (kX, kY, kZ, (nX, nY, nZ), n, sorted(B)))
            if nY == 8 and nZ > 2:
                # the two configurations of the count: p in {a, b} or not
                p = [t for t in range(4) if kY[t] == 0][0]
                ab = [t for t in range(4) if kZ[t] == 2]
                conf = 'p in {a,b}' if p in ab else 'p not in {a,b}'
                inc('n_X = 0, n_Y = 8, n_Z > 2, ' + conf)
                mx('largest T_X, ' + conf, r['TX'], (kX, kY, kZ, (nX, nY, nZ), n, sorted(B)))
                # signings of T_X whose eta = (eps|X, -eps|Y) has fourteen equal signs
                eq14 = r['TXmask'] & (np.abs(r['sx'] - r['sy']) == 14)
                mx('signings of T_X with eta of fourteen equal signs, ' + conf, 2 * int(eq14.sum()), (n, sorted(B)))
        elif nY != 0:
            need(r['Sp'] <= 18, '(2): 18 if n_X, n_Y not 0', B, n, r['Sp'])
            mx('largest S-prime, n_X not 0, n_Y not 0', r['Sp'], (kX, kY, kZ, (nX, nY, nZ), n, sorted(B)))
        else:
            mx('largest S-prime, n_X not 0, n_Y = 0', r['Sp'], (kX, kY, kZ, (nX, nY, nZ), n, sorted(B)))
            need(r['Sp'] <= 10, 'REFEREE: 10 if n_X not 0 and n_Y = 0', B, n, r['Sp'])
        need(r['Sp'] <= 136, 'the reduction: 136', B, n, r['Sp'])
        # the referee's sharper numbers (its section E): 16 if n_X = 0; 8 if n_X not 0 and n_Y = 0; 4 if both not 0
        need(r['Sp'] <= (16 if nX == 0 else 8 if nY == 0 else 4), 'REFEREE: 16 / 8 / 4', B, n, (r['Sp'], nX, nY, nZ))
        for v in (16, 8, 4):
            if r['Sp'] == v: inc('S-prime = %d met, with (n_X != 0, n_Y != 0) = %s' % (v, (nX != 0, nY != 0)))
    else:
        need(r['Np'] <= 512, 'N18: 512', B, n, r['Np'])
        # (A')
        need(nX == 0 or kX in ((4, 2, 2, 0, 0), (0, 3, 3, 1, 1)), "(A')", B, n, (kX, nX))
        if nX: inc('n_X not 0 with k_X = %s' % (kX,))
        # (B')
        need(nY != 8 or kY in ((2, 2, 2, 0, 0), (4, 0, 2, 0, 0), (4, 2, 0, 0, 0)), "(B')", B, n, (kY, nY))
        if nY == 8: inc('n_Y = 8 with k_Y = %s' % (kY,))
        if nY in (4, 6): inc('n_Y = %d with k_Y = %s' % (nY, kY))
        # (C')
        if nX and nY == 8:
            inc("the case (C'): n_X not 0 and n_Y = 8")
            need(kX == (4, 2, 2, 0, 0) and kY == (2, 2, 2, 0, 0) and kZ == (0, 0, 0, 2, 2), "(C') vectors", B, n, (kX, kY, kZ))
            need(nZ <= 2, "(C') n_Z <= 2", B, n, nZ)
            need(r['Sp'] <= 18, "(3): 18", B, n, r['Sp'])
            mx("largest S-prime in the case (C')", r['Sp'], (kX, kY, kZ, (nX, nY, nZ), n, sorted(B)))
        if kX == (4, 2, 2, 0, 0) and kY == (2, 2, 2, 0, 0):
            inc("vectors of (C')")
            mx("largest n_Z with the vectors of (C')", nZ, (n, sorted(B)))
        need(r['Sp'] <= 142, '(3): 142', B, n, r['Sp'])
        if nX == 0:
            need(r['Sp'] <= 136, '(3): 136 if n_X = 0', B, n, r['Sp'])
            mx('largest S-prime, n_X = 0', r['Sp'], (kX, kY, kZ, (nX, nY, nZ), n, sorted(B)))
        elif nY != 8:
            if nY in (4, 6): inc('n_X not 0 and n_Y = 4 or 6')
            mx('largest S-prime, n_X not 0, n_Y <= 6', r['Sp'], (kX, kY, kZ, (nX, nY, nZ), n, sorted(B)))
        need(r['Sp'] <= 168, 'the reduction: 168', B, n, r['Sp'])
        # the referee's sharper statements (its section E): n_X not 0 => S' <= 34; n_X not 0 and n_Y = 4 or 6 only
        # for the one deal ((4,2,2,0,0), (0,2,2,1,1), (2,0,0,1,1)) and then n_Z <= 2; n_C = 0 => the two other sums equal
        if nX:
            need(r['Sp'] <= 34, 'REFEREE: 34 if n_X not 0', B, n, (r['Sp'], nX, nY, nZ))
            mx('largest S-prime, n_X not 0', r['Sp'], (kX, kY, kZ, (nX, nY, nZ), n, sorted(B)))
            if nY in (4, 6):
                need(kX == (4, 2, 2, 0, 0) and kY == (0, 2, 2, 1, 1) and nZ <= 2, 'REFEREE: the one deal', B, n, (kX, kY, kZ, nZ))
    return r, (nX, nY, nZ)

def slots(deal):
    # list of (part, class t): X first (8), Y (6), Z (4)
    out = []
    for part, k in zip('XYZ', deal):
        for t in range(5):
            out += [(part, t)] * k[t]
    return out

def seven_residues(sl, mode, deal):
    n = len(sl)
    if mode == 'zero':
        return [0] * n
    if mode == 'few':
        pool = rnd.sample(range(7), rnd.choice([2, 3, 4, 7]))
        return [rnd.choice(pool) for _ in range(n)]
    if mode == 'pairs14':
        # X u Y in seven pairs, matched inside the classes of 5 where possible or at random; Z random or by class
        idx = [j for j in range(n) if sl[j][0] in 'XY']
        if rnd.random() < 0.5:
            idx.sort(key=lambda j: (sl[j][1], rnd.random()))
        else:
            rnd.shuffle(idx)
        res = [None] * n
        lab = list(range(7)); rnd.shuffle(lab)
        for a in range(7):
            res[idx[2 * a]] = lab[a]; res[idx[2 * a + 1]] = lab[a]
        zmode = rnd.random()
        for j in range(n):
            if res[j] is None:
                res[j] = lab[0] if zmode < 0.4 else (rnd.randrange(7) if zmode < 0.7 else lab[sl[j][1]])
        return res
    if mode == 'target':
        # a sub-multiset A (ten, twelve or fourteen): single elements of its largest class of 5 in different
        # classes of 7; the rest of A in one or two further classes; the other elements at random or in one class
        leave = rnd.choice('XYZ')
        A = [j for j in range(n) if sl[j][0] != leave]
        cnt = {}
        for j in A:
            cnt[sl[j][1]] = cnt.get(sl[j][1], 0) + 1
        best = max(cnt.values())
        c0 = rnd.choice([t for t in cnt if cnt[t] == best])
        inc0 = [j for j in A if sl[j][1] == c0]
        rnd.shuffle(inc0)
        nsing = min(len(inc0), rnd.choice([4, 5, 6, 6, 6, 7]))
        res = [None] * n
        lab = list(range(7)); rnd.shuffle(lab)
        for a in range(nsing):
            res[inc0[a]] = lab[a]
        restA = [j for j in A if res[j] is None]
        rnd.shuffle(restA)
        free = lab[nsing:] if nsing < 7 else lab[:1]
        if len(free) == 1 or rnd.random() < 0.5:
            for j in restA:
                res[j] = free[0]
        else:
            cut = rnd.randrange(len(restA) + 1)
            for a, j in enumerate(restA):
                res[j] = free[0] if a < cut else free[1 % len(free)]
        omode = rnd.random()
        for j in range(n):
            if res[j] is None:
                res[j] = free[0] if omode < 0.4 else (rnd.randrange(7) if omode < 0.7 else rnd.choice(lab[:nsing]))
        return res
    raise ValueError(mode)

def build(deal, cfg):
    sl = slots(deal)
    n = len(sl)
    lev, m5, m7, m11, smode = cfg
    perm = list(range(5)); rnd.shuffle(perm)
    parts = [(3, [dict(X=0, Y=1, Z=2)[p] for p, t in sl])]
    if m5 == 5:
        parts.append((5, [perm[t] for p, t in sl]))
    else:
        if lev == 2:
            g = rnd.randrange(5)
            parts.append((25, [g + 5 * perm[t] for p, t in sl]))
        else:
            r2 = rnd.random()
            d2 = []
            seen = {}
            for p, t in sl:
                if r2 < 0.5:
                    # the elements of each class get second digits 0, 1, 2, ... in turn (a full group at level 2
                    # inside a class of five or six)
                    k = seen.get(t, 0); seen[t] = k + 1
                    d2.append(k % 5 if t == 0 or rnd.random() < 0.5 else 0)
                elif r2 < 0.75:
                    d2.append(rnd.randrange(5))
                else:
                    d2.append(rnd.randrange(2))
            if r2 < 0.5:
                # shuffle which elements of a class get which digit
                byt = {}
                for j, (p, t) in enumerate(sl):
                    byt.setdefault(t, []).append(j)
                for t, js in byt.items():
                    vals = [d2[j] for j in js]; rnd.shuffle(vals)
                    for j, v in zip(js, vals):
                        d2[j] = v
            parts.append((25, [perm[t] + 5 * d for (p, t), d in zip(sl, d2)]))
    if m7 > 1:
        r7 = seven_residues(sl, smode, deal)
        if m7 == 49:
            r2 = rnd.random()
            r7 = [a + 7 * (0 if r2 < 0.5 else rnd.randrange(7) if r2 < 0.75 else rnd.randrange(2)) for a in r7]
            if rnd.random() < 0.3:
                # the structure one level down
                r7 = [3 + 7 * (a % 7) for a in r7]
        parts.append((m7, r7))
    if m11 > 1:
        r = rnd.random()
        if r < 0.5:
            pool = rnd.sample(range(11), 2)
            r11 = [rnd.choice(pool) for _ in range(n)]
        else:
            r11 = [rnd.randrange(11) for _ in range(n)]
        parts.append((11, r11))
    mod = 1
    for qq, _ in parts:
        mod *= qq
    return crt_build(mod, parts), mod

def pots(deal):
    """how many of A^X, A^Y, A^Z can have N' not empty (more than the two signings of equal signs for A^Z) by the vectors"""
    kx, ky, kz = deal
    ax = tuple(a - b for a, b in zip(s, kx)); ay = tuple(a - b for a, b in zip(s, ky)); az = tuple(a - b for a, b in zip(s, kz))
    if s == (4, 4, 4, 4, 2):
        px = (kx == (2, 2, 2, 2, 0)); py = (ky[4] == 0 and sorted(ky[:4]) == [0, 2, 2, 2]); pz = (kz[4] == 0 and sorted(kz[:4]) == [0, 0, 2, 2])
    else:
        px = kx in ((4, 2, 2, 0, 0), (0, 3, 3, 1, 1))
        py = sorted(ay) == [2, 2, 2, 2, 4] or (ky[0] == 0 and min(ay) > 0)
        pz = sorted(az) in ([2, 2, 2, 4, 4], [2, 2, 2, 2, 6]) or (kz[0] == 0 and min(az) > 0)
    return int(px) + int(py) + int(pz)

if phase == 'deals':
    # every deal: once on Z_15 (level 1, nothing else), once on Z_75 at level 2, once on Z_105 with X u Y in pairs
    for cfg, tag in (((1, 5, 1, 1, 'zero'), 'every deal, Z_15, level 1'), ((2, 25, 1, 1, 'zero'), 'every deal, Z_75, level 2'),
                     ((1, 5, 7, 1, 'pairs14'), 'every deal, Z_105, X u Y in seven pairs')):
        done = 0
        for deal in DEALS:
            if time.time() - t0 > secs:
                break
            B, mod = build(deal, cfg)
            check(B, mod, tag)
            done += 1
        print('%s: %d of %d deals' % (tag, done, len(DEALS)), flush=True)
elif phase == 'rare':
    # (6,4,4,2,2) only: the rare cases.  Deals with k_X = (0,3,3,1,1) (the ten elements Y u Z are (6,1,1,1,1)),
    # deals with k_Y = 0 at the class of six and Y u ... X u Z meeting all classes (n_Y = 4 or 6 possible),
    # and the deal of (C'); the residues modulo 7 always by the builder 'target'
    assert s == (6, 4, 4, 2, 2)
    L1 = [d for d in DEALS if d[0] == (0, 3, 3, 1, 1)]
    L2 = [d for d in DEALS if d[1][0] == 0 and min(a - b for a, b in zip(s, d[1])) > 0]
    L3 = [d for d in DEALS if d[0] == (4, 2, 2, 0, 0) and d[1] == (2, 2, 2, 0, 0)]
    L4 = [d for d in DEALS if d[0] == (4, 2, 2, 0, 0) and d[1] == (0, 2, 2, 1, 1)]
    print('rare: %d deals with k_X = (0,3,3,1,1); %d with k_Y = 0 at the class of six and X u Z in all five classes; %d of (C\'); %d the one deal of the referee'
          % (len(L1), len(L2), len(L3), len(L4)), flush=True)
    CFGS = [(1, 5, 7, 1), (1, 5, 7, 1), (1, 5, 7, 1), (1, 25, 7, 1), (2, 25, 7, 1), (1, 5, 49, 1), (1, 5, 7, 11)]
    while time.time() - t0 < secs and len(fails) < 20:
        u = rnd.random()
        deal = rnd.choice(L1) if u < 0.5 else rnd.choice(L2) if u < 0.75 else rnd.choice(L3) if u < 0.9 else rnd.choice(L4)
        c = rnd.choice(CFGS)
        B, mod = build(deal, c + ('target',))
        check(B, mod, 'rare, Z_%d%s' % (mod, ', level 2 of 5' if c[0] == 2 else ''))
else:
    INT = [d for d in DEALS if pots(d) >= 1]
    INT2 = [d for d in DEALS if pots(d) >= 2]
    print('deals in which one, two of A^X, A^Y, A^Z can have N-prime not empty by the vectors: %d, %d' % (len(INT), len(INT2)), flush=True)
    CFGS = [((1, 5, 7, 1), 5), ((1, 25, 7, 1), 2), ((2, 25, 7, 1), 2), ((1, 5, 49, 1), 2), ((1, 5, 7, 11), 1), ((1, 25, 1, 1), 1), ((1, 5, 1, 11), 1)]
    wts = [w for c, w in CFGS]
    while time.time() - t0 < secs and len(fails) < 20:
        u = rnd.random()
        deal = rnd.choice(INT2) if u < 0.55 else rnd.choice(INT) if u < 0.85 else rnd.choice(DEALS)
        c = rnd.choices([c for c, w in CFGS], weights=wts)[0]
        smode = rnd.choice(['few', 'pairs14', 'target', 'target', 'target', 'zero'])
        B, mod = build(deal, c + (smode,))
        check(B, mod, 'mix, Z_%d%s' % (mod, ', level 2 of 5' if c[0] == 2 else ''))

print('t18.py: structure %s, phase %s, seed %d, %.0f seconds' % (s, phase, seed, time.time() - t0))
for k in sorted(stat):
    print('   %s: %s' % (k, stat[k]))
print('   FAILURES: %d' % len(fails))
for f in fails[:20]:
    print('   FAIL', f)
