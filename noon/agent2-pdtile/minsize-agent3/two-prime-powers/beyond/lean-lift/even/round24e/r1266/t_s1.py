"""R1266: Lemma S1266 and Theorem R1266 against exact counts on multisets of twenty-four SINGLE elements with first split
(12,6,6), over all 2^24 signings.  usage: t_s1.py n COUNT SEED
Exact sets of bad signings by divisor: exactn.Signings.bad_at (the counter of section 37's reader of the numbers; not
mine), for B (2^24 signings) and for the two unions of eighteen elements (2^18).  The same assertions as t_s.py, for
multisets whose classes modulo 5 may have odd sizes: the cover; |E| = 392480; Lemma S1266 (a); a union that is not large
has at most 456 signings in N'; with two large unions: B one full group at their level, FF on the signings equal to the
formula, |S_X| <= FF + 20 (x_XY + x_XZ), N'(union) outside 'five equal sums' at most x, the bound of (c); |S'| <= 13120;
|III deg| <= 64096; |N'(B)| at most N24's number of the list or 17440; the total at most 500624."""
import sys, random
from math import comb
import numpy as np
import lib1266 as L
n, cnt, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
rng = random.Random(seed)
LARGE = {(4, 4, 4, 4, 2): (544, 32), (6, 4, 4, 2, 2): (512, 32), (6, 6, 2, 2, 2): (482, 32), (8, 4, 2, 2, 2): (480, 32), (10, 2, 2, 2, 2): (484, 64)}
NB = {(6, 6, 4, 4, 4): 30928, (8, 4, 4, 4, 4): 30784, (10, 4, 4, 4, 2): 29800, (6, 6, 6, 4, 2): 29056, (8, 6, 4, 4, 2): 28936,
      (12, 4, 4, 2, 2): 28552, (10, 6, 4, 2, 2): 28216, (14, 4, 2, 2, 2): 27616, (16, 2, 2, 2, 2): 26984, (8, 6, 6, 2, 2): 27256,
      (8, 8, 4, 2, 2): 27144, (12, 6, 2, 2, 2): 27096, (10, 8, 2, 2, 2): 26696}
def p(k, s):
    if (k + s) % 2 or abs(s) > k: return 0
    return comb(k, (k + s) // 2)
def group5(A):
    i = 1
    while n % 5 ** i == 0:
        cls = {}
        for x in A: cls[x % 5 ** i] = cls.get(x % 5 ** i, 0) + 1
        if len(cls) > 1: return (i, cls) if len(cls) == 5 else None
        i += 1
    return None
DS = L.divisors(n); DS0 = [d for d in DS if d % 3]
S24 = L.exactn.Signings(24); S18 = L.exactn.Signings(18)
AR = np.arange(1 << 24, dtype=np.int32)
def sgm(idxs, ar=AR):
    s = np.zeros(len(ar), dtype=np.int8)
    for i in idxs: s += (1 - 2 * ((ar >> i) & 1)).astype(np.int8)
    return s
AR18 = np.arange(1 << 18, dtype=np.int32)
SX = sgm(range(0, 12)); SY = sgm(range(12, 18)); SZ = sgm(range(18, 24)); TOT = SX + SY + SZ
def npr18(A):
    a = np.zeros(1 << 18, dtype=bool)
    for d in DS0:
        idx = S18.bad_at(A, d)
        if len(idx): a[idx] = True
    a &= (sgm(range(18), AR18) != 0)
    return int(a.sum()), a
stats = dict(N=0, large2=0, heavy=0, maxS=0, maxSN=0, maxn=0, maxout=0, maxx=0, odd=0)
def one(B):
    X, Y, Z = B[0:12], B[12:18], B[18:24]
    N = 1 << 24
    Np = np.zeros(N, dtype=bool); II = np.zeros(N, dtype=bool); III = np.zeros(N, dtype=bool); bad = np.zeros(N, dtype=bool)
    for d in DS:
        idx = S24.bad_at(B, d)
        if len(idx) == 0: continue
        bad[idx] = True
        if d % 3: Np[idx] = True
        elif L.v3(d) == 1: II[idx] = True
        else: III[idx] = True
    F0 = TOT == 0
    Np &= ~F0
    eq = (SX == SY) & (SY == SZ)
    E = II & ~F0 & eq; Sp = II & ~F0 & ~eq
    sx = Sp & (SY == SZ); sy = Sp & (SX == SZ); sz = Sp & (SX == SY); dd = Sp & ~(SY == SZ) & ~(SX == SZ) & ~(SX == SY)
    IIIo = III & ~F0 & ~Np
    c = lambda a: int(a.sum())
    assert c(E) == 392480
    assert not ((bad & ~F0) ^ (E | Sp | IIIo | Np)).any()          # the cover, as an equality of sets
    nS, nN, nIII = c(Sp), c(Np), c(IIIo)
    nXY, aXY = npr18(X + Y); nXZ, aXZ = npr18(X + Z)
    assert c(sx) <= 20 * min(nXY, nXZ) and c(sy | dd) <= 4 * nXY and c(sz | dd) <= 4 * nXZ, (B,)
    assert nS <= 13120 and nIII <= 64096, (B, nS, nIII)
    gB = group5(B); gXY = group5(X + Y); gXZ = group5(X + Z)
    key = lambda g: tuple(sorted(g[1].values(), reverse=True))
    lXY = gXY is not None and key(gXY) in LARGE; lXZ = gXZ is not None and key(gXZ) in LARGE
    s = key(gB) if gB is not None else None
    heavy = s in NB; nb = NB[s] if heavy else 17440
    assert nN <= nb, (B, nN, nb)
    for l, nn in ((lXY, nXY), (lXZ, nXZ)):
        if not l:
            assert nn <= 456, (B, nn); stats['maxn'] = max(stats['maxn'], nn)
    if lXY and lXZ:
        stats['large2'] += 1
        assert gB is not None and gXY[0] == gXZ[0] == gB[0]
        i = gB[0]; res = sorted(gB[1])
        kX = [sum(1 for x in X if x % 5 ** i == r) for r in res]; kY = [sum(1 for x in Y if x % 5 ** i == r) for r in res]; kZ = [sum(1 for x in Z if x % 5 ** i == r) for r in res]
        ff = 0
        for u in (1, -1):
            t = 1
            for q in range(5): t *= sum(p(kX[q], v) * p(kY[q], v - 2 * u) * p(kZ[q], v - 2 * u) for v in range(-kX[q], kX[q] + 1))
            ff += t
        okf = np.ones(N, dtype=bool); d0 = d1 = None
        for r in res:
            cx = sgm([j for j in range(0, 12) if B[j] % 5 ** i == r]); cy = sgm([j for j in range(12, 18) if B[j] % 5 ** i == r]); cz = sgm([j for j in range(18, 24) if B[j] % 5 ** i == r])
            a0 = cx - cy; a1 = cx - cz
            if d0 is None: d0, d1 = a0, a1; okf &= (np.abs(a0) == 2) & (np.abs(a1) == 2)
            else: okf &= (a0 == d0) & (a1 == d1)
        assert c(okf) == ff, (B, c(okf), ff)
        xXY, xXZ = LARGE[key(gXY)][1], LARGE[key(gXZ)][1]
        assert c(sx & ~okf) <= 20 * (xXY + xXZ) and c(sx) <= ff + 20 * (xXY + xXZ), (B, c(sx), ff)
        stats['maxout'] = max(stats['maxout'], c(sx & ~okf))
        assert nXY <= LARGE[key(gXY)][0] and nXZ <= LARGE[key(gXZ)][0]
        for A, aA, xA in ((X + Y, aXY, xXY), (X + Z, aXZ, xXZ)):
            pure = np.ones(1 << 18, dtype=bool); d0 = None
            for r in res:
                cs = sgm([j for j in range(18) if A[j] % 5 ** i == r], AR18)
                if d0 is None: d0 = cs; pure &= (cs != 0)
                else: pure &= (cs == d0)
            out = int((aA & ~pure).sum()); assert out <= xA, (B, out, xA); stats['maxx'] = max(stats['maxx'], out)
        bound = ff + 20 * (xXY + xXZ) + 4 * (LARGE[key(gXY)][0] + LARGE[key(gXZ)][0])
        assert nS <= bound and nS + nN <= bound + nb <= 45378, (B, nS, nN, bound)
    else:
        assert nS + nN <= 13120 + nb
    tot = c(E | Sp | IIIo | Np)
    assert tot <= 500624
    stats['N'] += 1; stats['heavy'] += heavy; stats['maxS'] = max(stats['maxS'], nS); stats['maxSN'] = max(stats['maxSN'], nS + nN)
    stats['odd'] += any(v % 2 for v in (gB[1].values() if gB else [1]))
m3 = 3 ** L.v3(n); me = n // m3; assert m3 == 3
print("Lemma S1266 / Theorem R1266 on SINGLE elements, Z_%d, seed %d" % (n, seed), flush=True)
for it in range(cnt):
    f = L.exactn.factor(me); r = [0] * 24; M = 1
    for q, ex in f.items():
        for lev in range(1, ex + 1):
            pool = list(range(q)) if rng.random() < 0.7 else rng.sample(range(q), rng.choice([2, 3]))
            for t in range(24): r[t] += rng.choice(pool) * M * q ** (lev - 1)
        M *= q ** ex
    style = rng.random()
    if style < 0.75:
        # force both unions large at 5: k_X + k_Y and k_X + k_Z orders of the five lists (single elements: any k_X)
        while True:
            kX = [0] * 5
            for _ in range(12): kX[rng.randrange(5)] += 1
            cands = []
            for lst in LARGE:
                for perm in set(__import__('itertools').permutations(lst)):
                    kY = [a - b for a, b in zip(perm, kX)]
                    if min(kY) >= 0 and sum(kY) == 6: cands.append(kY)
            if cands: break
        kY = rng.choice(cands); kZ = rng.choice(cands)
        if style < 0.2:
            kZ = [0] * 5
            for _ in range(6): kZ[rng.randrange(5)] += 1
        cl = [q for q in range(5) for _ in range(kX[q])] + [q for q in range(5) for _ in range(kY[q])] + [q for q in range(5) for _ in range(kZ[q])]
        for t in range(24): r[t] = r[t] - (r[t] % 5) + cl[t]
    r3 = [0] * 12 + [1] * 6 + [2] * 6
    B = [L.crt(a, x, m3, me) for a, x in zip(r3, r)]
    one(B)
print("   %d multisets (heavy: %d; some class of B modulo the first power of 5 of odd size or not one full group: %d; both unions large: %d): every clause ASSERTED for each" % (stats['N'], stats['heavy'], stats['odd'], stats['large2']))
print("   largest |S'| = %d; largest |S'| + |N'(B)| = %d; largest |N'| of a union that is not large: %d; with both large: most signings of S_X outside FF: %d, most signings of N'(union) outside 'five equal sums': %d" % (stats['maxS'], stats['maxSN'], stats['maxn'], stats['maxout'], stats['maxx']))
