# Referee's test of Lemma R1842 and Remark R1842' (i), (ii), (iii) against exact counts (first split (18,4,2)).
import sys, time, random
import numpy as np
from math import comb
from rcount import Full, subset_codes, norm_codes, bad_at, divisors, v3, codes_of

def class_sets(X, n):
    """for a class X by itself: W18's Z(X) from its definition, all bad signings, F_0, N (normalised codes)"""
    m = len(X)
    sets = {}
    for d in divisors(n):
        ia, jb = bad_at(X, d)
        sets[d] = codes_of(m, ia, jb)
    empty = np.zeros(0, dtype=np.int64)
    parts = []
    for d in sets:
        if d % 3 == 0 and len(sets[d]):
            e = d
            while e % 3 == 0:
                e //= 3
            low = np.unique(np.concatenate([sets[g] for g in divisors(e)]))
            parts.append(np.setdiff1d(sets[d], low))
    Z = np.unique(np.concatenate(parts)) if parts else empty
    bad = np.unique(np.concatenate(list(sets.values())))
    N = np.unique(np.concatenate([sets[d] for d in sets if d % 3 != 0]))
    return Z, bad, sets[1], N

def decode(codes, k):
    return (1 - 2 * ((codes[:, None] >> np.arange(k)[None, :]) & 1)).astype(np.int64)

def check(B, n, label, out, fails, quiet=False):
    F = Full(B, n)
    sizes = [len(c) for c in F.classes]
    if sizes != [18, 4, 2]:
        return None
    X, Y, Z = F.classes
    sX, sY, sZ = F.csum
    def bad(cond, what):
        if not cond:
            fails.append((label, n, B, what))
            print('FAILURE', label, n, B, what, flush=True)
    bad(int((F.LOW & ~F.N).sum()) == 0, '(T<)')
    E = (sX == sY) & (sY == sZ) & (sX != 0)
    nE = 2 * int(E.sum())
    bad(nE == 350064 and int((E & ~F.II).sum()) == 0, 'E')
    S = F.II & ~F.F0 & ~E
    nS = 2 * int(S.sum())
    bad(int((S & ((sY != sZ) | (sX == sY))).sum()) == 0, "S': sums of Y and Z equal, of X different")
    BX = [B[i] for i in X]
    BY = [B[i] for i in Y]
    BZ = [B[i] for i in Z]
    prime3 = lambda d: d % 3 != 0
    NXZ = np.setdiff1d(subset_codes(BX + BZ, n, prime3), subset_codes(BX + BZ, n, lambda d: d == 1))
    if len(NXZ):
        D = decode(NXZ, 20)
        eq = (D[:, 18] == D[:, 19])
        a, b = 2 * int(eq.sum()), 2 * int((~eq).sum())
    else:
        a = b = 0
    bad(a + b <= 2178, "N'(X u Z) <= 2178")
    R = F.rows(S)
    if len(R):
        tau = norm_codes(np.concatenate([R[:, X], -R[:, Z]], axis=1))
        bad(bool(np.isin(tau, NXZ).all()), "tau in N'(X u Z)")
    bad(nS <= 4 * a + 6 * b <= 13068, "(i): S' <= 4a + 6b")
    n3 = 3 ** v3(n)
    npr = n // n3
    cong = (BZ[0] - BZ[1]) % npr == 0
    ZX, badX, F0X, NX = class_sets(BX, n)
    nZX = 2 * len(ZX)
    OX = 2 * (len(badX) - len(F0X))
    NpX = 2 * len(np.setdiff1d(NX, F0X))
    bad(NpX <= 544, "N'(X) <= 544")
    if cong:
        bad(b <= 2 * NpX <= 1088 and nS <= 10888, '(ii)')
    III0 = F.III & ~F.F0
    nIII = 2 * int(III0.sum())
    bad(int((III0 & ((sY != 0) | (sZ != 0))).sum()) == 0, 'III: sum 0 on Y and on Z')
    bad(nIII <= 12 * OX <= 107808, 'III <= 12 O(X) <= 107808')
    IIIo = III0 & ~F.Np
    nIIIo = 2 * int(IIIo.sum())
    R = F.rows(IIIo)
    if len(R):
        eta = norm_codes(R[:, X])
        bad(bool(np.isin(eta, ZX).all()), '(iii): the part on X lies in Z(X)')
    bad(nZX <= 8468, '|Z(X)| <= 8468')
    bad(nIIIo <= 12 * nZX, '(iii): at most 12 |Z(X)|')
    nNp = 2 * int(F.Np.sum())
    tot = 2 * int((F.BAD & ~F.F0).sum())
    bad(nNp <= 30928, "N' <= 30928")
    bad(tot <= nE + nS + nIIIo + nNp, 'the cover with III outside N\'')
    bad(tot <= 495676, 'the row at 495676')
    res = dict(label=label, n=n, bad=2 * int(F.BAD.sum()), outside=tot, E=nE, S=nS, a=a, b=b, cong=bool(cong), III=nIII, IIIo=nIIIo,
               ZX=nZX, OX=OX, NpX=NpX, Np=nNp, j0=F.j0)
    out.append(res)
    if not quiet:
        print(res, flush=True)
    return res

PAIRS = (8505, [1, 1, 1, 1, 747, 747, 978, 978, 3975, 3975, 4376, 4376, 4890, 4890, 5028, 5028, 5355, 5355, 5589, 5589, 5889, 5889, 8022, 8022])
W18T = (1215, [1, 1, 1, 1, 2, 2, 48, 258, 279, 291, 339, 420, 420, 423, 480, 480, 501, 522, 582, 666, 669, 912, 945, 945])

def family(seed, seconds, out, fails):
    rnd = random.Random(seed)
    t0 = time.time()
    cnt = 0
    while time.time() - t0 < seconds:
        n, B = rnd.choice([PAIRS, PAIRS, W18T])
        X = [v for v in B if v % 3 == 0]
        assert len(X) == 18
        qs = [q for q in (5, 7, 9, 27) if n % q == 0 and (n // q) % 3 == 0]
        for _ in range(rnd.choice([0, 0, 0, 1, 1, 2])):
            i = rnd.randrange(18)
            q = rnd.choice(qs)
            X[i] = (X[i] + (n // q) * rnd.randrange(1, q)) % n
        gs = [d for d in divisors(n) if d % 9 == 0]
        def near(v):
            r = rnd.random()
            if r < 0.4:
                return v
            g = rnd.choice(gs) if r < 0.9 else 3
            return (v + g * rnd.randrange(n // g)) % n
        y1 = 1 + 3 * rnd.randrange(n // 3)
        y2 = y1 if rnd.random() < 0.5 else 1 + 3 * rnd.randrange(n // 3)
        z = 2 + 3 * rnd.randrange(n // 3)
        if rnd.random() < 0.3:
            y1, y2, z = 1, 1, 2
        Y = [y1, near(y1), y2, near(y2)]
        Z = [z, near(z)]
        BB = X + Y + Z
        nn = n
        if rnd.random() < 0.15:          # the split level 2: all of B in the class 1 modulo 3
            BB = [(3 * v + 1) % (3 * n) for v in BB]
            nn = 3 * n
        r = check(BB, nn, 'family seed %d' % seed, out, fails, quiet=True)
        if r is not None:
            cnt += 1
    return cnt

def crt(rs, ms):
    n = 1
    for m in ms:
        n *= m
    x = 0
    for r, m in zip(rs, ms):
        q = n // m
        x += r * q * pow(q, -1, m)
    return x % n

def family2(seed, seconds, out, fails):
    """the class of eighteen in classes of even sizes at 5 and at 7 (signings in N'(X)), the small classes equal or in pairs"""
    rnd = random.Random(seed)
    t0 = time.time()
    cnt = 0
    while time.time() - t0 < seconds:
        a = rnd.choice([1, 2, 2, 3])
        ms = rnd.choice([[5], [5, 7], [5, 7], [7]])
        n = 3 ** a
        for q in ms:
            n *= q
        cols = []
        for p in ms:
            parts = [0] * p
            for _ in range(9):
                parts[rnd.randrange(p)] += 2
            rx = []
            for k, c in enumerate(parts):
                rx += [k] * c
            rnd.shuffle(rx)
            k = rnd.random()
            if k < 0.5:
                c = rnd.randrange(p)
                ry = [c] * 4
            elif k < 0.8:
                c1, c2 = rnd.randrange(p), rnd.randrange(p)
                ry = [c1, c1, c2, c2]
            else:
                ry = [rnd.randrange(p) for _ in range(4)]
            if rnd.random() < 0.6:
                c = rnd.randrange(p)
                rz = [c, c]
            else:
                rz = [rnd.randrange(p), rnd.randrange(p)]
            cols.append(rx + ry + rz)
        r3 = [(3 * rnd.choice([0, 0, 1, 2])) % 3 ** a for _ in range(18)] + [(1 + 3 * rnd.choice([0, 0, 1])) % 3 ** a for _ in range(4)] \
            + [(2 + 3 * rnd.choice([0, 0, 1])) % 3 ** a for _ in range(2)]
        B = [crt([r3[i]] + [c[i] for c in cols], [3 ** a] + ms) for i in range(24)]
        if rnd.random() < 0.3:
            i = rnd.randrange(18)
            q = rnd.choice(ms)
            B[i] = (B[i] + (n // q) * rnd.randrange(1, q)) % n
        r = check(B, n, 'family2 seed %d' % seed, out, fails, quiet=True)
        if r is not None:
            cnt += 1
    return cnt

if __name__ == '__main__':
    out, fails = [], []
    t0 = time.time()
    if sys.argv[1] == 'named':
        check(PAIRS[1], PAIRS[0], 'the best multiset of pairs known, Z_8505', out, fails)
        check(W18T[1], W18T[0], "three times W18's class with four 1 and two 2, Z_1215", out, fails)
        check([(3 * v + 1) % 3645 for v in W18T[1]], 3645, 'the same lifted to the split level 2, Z_3645', out, fails)
        B = list(W18T[1])
        B[4], B[5] = 2, 2 + 3 * 5
        check(B, 1215, 'the same with the class of two congruent modulo 15 only', out, fails)
        B = list(PAIRS[1])
        B[0:4] = [1, 1, 1 + 243, 1 + 243]
        check(B, 8505, 'the pairs with the class of four as two pairs congruent modulo 243', out, fails)
        B = list(PAIRS[1])
        B[0:4] = [1, 1 + 81 * 5, 1 + 27 * 7, 1 + 27 * 7 + 81 * 5 * 2]
        check(B, 8505, 'the pairs with a class of four of four different elements', out, fails)
    else:
        seed, secs = int(sys.argv[2]), float(sys.argv[3])
        c = (family2 if sys.argv[1] == 'family2' else family)(seed, secs, out, fails)
        print('family, seed %d: %d multisets with first split (18,4,2) in %.0f seconds' % (seed, c, time.time() - t0))
        print('  with a signing in S\':', sum(1 for r in out if r['S'] > 0), '; with a signing of III outside F_0 and N\':', sum(1 for r in out if r['IIIo'] > 0),
              '; with III outside F_0 larger than III outside N\' too:', sum(1 for r in out if r['III'] > r['IIIo']),
              '; with the class of two congruent modulo the part prime to 3:', sum(1 for r in out if r['cong']),
              '; with split level 2:', sum(1 for r in out if r['j0'] == 2))
        print('  with b > 0:', sum(1 for r in out if r['b'] > 0), '; with b > 0 and the class of two congruent:', sum(1 for r in out if r['b'] > 0 and r['cong']),
              '; with b > 0 and S\' > 0:', sum(1 for r in out if r['b'] > 0 and r['S'] > 0), '; with S\' = 4a + 6b > 0:', sum(1 for r in out if r['S'] == 4 * r['a'] + 6 * r['b'] > 0),
              '; with N\'(X) not empty:', sum(1 for r in out if r['NpX'] > 0), '; with O(X) > |Z(X)|:', sum(1 for r in out if r['OX'] > r['ZX']),
              '; with III outside F_0 and N\' > 0 and O(X) > |Z(X)|:', sum(1 for r in out if r['IIIo'] > 0 and r['OX'] > r['ZX']))
        print('  largest outside F_0:', max(out, key=lambda r: r['outside']))
        print('  largest III outside N\':', max(out, key=lambda r: r['IIIo']))
        print('  largest S\':', max(out, key=lambda r: r['S']))
        print('  largest b:', max(out, key=lambda r: r['b']))
        print('  III outside N\' nearest to 12 |Z(X)| with |Z(X)| > 0:', min((r for r in out if r['ZX'] > 0), key=lambda r: 12 * r['ZX'] - r['IIIo']))
    print('failures:', len(fails), '; multisets checked:', len(out), '; %.0f s' % (time.time() - t0))
