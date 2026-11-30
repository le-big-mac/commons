"""R866: tests of Fact X14, of Lemma S866 and of the trade |S'| + |N'(B)| <= 2652, on multisets of twenty elements with
3-split (8,6,6) built by their structure of 5 (and of 7, 11), on moduli 3m (III is empty there; S' and N' depend only on
B modulo 3^(j_0) m).  Every count is exact, over all signings, from the definition (fast20.bad_sets).
usage: test_s866.py SEED SECONDS FAMILY   (FAMILY: iv = the vector triples of case (IV); heavy; rand)"""
import sys, time, random, itertools
import numpy as np
from collections import Counter
import lib20, fast20, caseiv, pieces, list2
seed, secs, fam = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3]; rng = random.Random(seed)
def v5part(m):
    k = 0
    while m % 5 == 0: m //= 5; k += 1
    return k
def first_live5(A, m):
    """(i, groups): the first level i of 5 with a full group of A, and the Counter of classes modulo 5^i by group"""
    for i in range(1, v5part(m) + 1):
        g = {}
        for b in A: g.setdefault(b % 5 ** (i - 1), Counter())[b % 5 ** i] += 1
        if any(len(c) == 5 for c in g.values()): return i, g
    return None, None
def Nprime(A, m):
    """N'(A) as a boolean vector over the signings with first sign +, the vector 'bad at 5^(i_1) outside F_0', the level i_1"""
    bs = fast20.bad_sets(A, m); F0 = bs[1]; N = np.zeros(len(F0), dtype=bool)
    for d, s in bs.items(): N |= s
    i1, g = first_live5(A, m)
    N5 = (bs[5 ** i1] & ~F0) if i1 else np.zeros(len(F0), dtype=bool)
    return N & ~F0, N5, i1, g
def onegroup(A, m):
    """the class vector (as a dict residue modulo 5^i -> size) if A is one full group at its first live level of 5"""
    i1, g = first_live5(A, m)
    if i1 and len(g) == 1: return i1, list(g.values())[0]
    return None, None
def nb(B, m):
    i1 = None
    for i in range(1, v5part(m) + 1):
        c = Counter(b % 5 ** i for b in B)
        if len(c) > 1:
            if len(c) == 5: return caseiv.NB(tuple(c.values())), tuple(sorted(c.values(), reverse=True))
            break
    return 2076, None
def build(m, kX, kY, kZ, mode):
    """twenty elements modulo 3m: X = 0, Y = 1, Z = 2 modulo 3; class c modulo 5 holds kX[c], kY[c], kZ[c] of them"""
    m5 = 5 ** v5part(m); rest = m // m5; B = []
    pool = [rng.randrange(rest) for _ in range(rng.choice([1, 2, 3, 4, 7]))] if rest > 1 else [0]
    seven = None
    if rest % 7 == 0 and mode == 'seven': seven = rng.sample([0, 0, 0, 0, 1, 1, 1, 1, 2, 2, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6], 20)
    deep = [rng.randrange(m5 // 5) for _ in range(3)]
    idx = 0
    for r, k in ((0, kX), (1, kY), (2, kZ)):
        for c in range(5):
            last = None
            for t in range(k[c]):
                if mode == 'pairs' and last is not None and t % 2 == 1: x5, xr = last
                else:
                    x5 = c + 5 * (rng.choice(deep) if rng.random() < 0.3 else deep[0]); xr = rng.choice(pool)
                    if seven: xr = (seven[idx] * (rest // 7) + rng.choice(pool) * 7) % rest
                last = (x5, xr); idx += 1
                a = [r, x5, xr]; mods = [3, m5, rest]
                b = 0
                for ai, mi in zip(a, mods):
                    if mi > 1: M = 3 * m // mi; b += ai * M * pow(M, -1, mi)
                B.append(b % (3 * m))
    return B
def randvec(total, cap=None):
    while True:
        v = [0] * 5
        for _ in range(total): v[rng.randrange(5) if rng.random() < 0.8 else 0] += 1
        if cap is None or all(a <= b for a, b in zip(v, cap)): return tuple(v)
TRI = caseiv.all_triples(); HEAVY = list(caseiv.HEAVY)
ONE = []
if fam == 'one':
    import itertools
    P4 = sorted(set(itertools.permutations((4, 2, 2, 2, 2)))); LARGE = set(caseiv.P)
    for pi in caseiv.P:
        for kZ in caseiv.vecs(6, pi):
            kX = tuple(a - b for a, b in zip(pi, kZ))
            for pj in P4:
                kY = tuple(a - b for a, b in zip(pj, kZ))
                if min(kY) >= 0 and tuple(a + b for a, b in zip(kX, kY)) not in LARGE: ONE.append((kX, kY, kZ))
st = Counter(); t0 = time.time(); mx = Counter(); nB = 0; best1 = None
MS = [5, 35, 25, 55, 175, 35, 5, 65]
while time.time() - t0 < secs:
    m = rng.choice(MS)
    if fam == 'iv': kX, kY, kZ = rng.choice(TRI)
    elif fam == 'one': kX, kY, kZ = rng.choice(ONE)
    elif fam == 'heavy':
        s = list(rng.choice(HEAVY)); rng.shuffle(s)
        while True:
            kX = randvec(8, s); rem = [a - b for a, b in zip(s, kX)]; kY = randvec(6, rem)
            kZ = tuple(a - b for a, b in zip(rem, kY))
            if min(kZ) >= 0: break
        if rng.random() < 0.5:
            ev = [(kx, ky, kz) for (kx, ky, kz) in TRI if tuple(sorted(a + b + c for a, b, c in zip(kx, ky, kz)))[::-1] == tuple(sorted(s))[::-1]]
            if ev: kX, kY, kZ = rng.choice(ev)
    else: kX, kY, kZ = randvec(8), randvec(6), randvec(6)
    mode = rng.choice(['pairs', 'pairs', 'free', 'seven'])
    if fam == 'n7x':
        # X: one class modulo 7 (eight elements), Y and Z: one element in each other class modulo 7; modulo 5: X as (4,1,1,1,1)
        # or (3,2,1,1,1) or (8), Y and Z each in one class (the class of four of X, mostly): the unions X u Y, X u Z can have
        # the structures ((8,1^6); 0) of 7 with twenty signings of N_7x each; then one to three elements are moved at random
        m = rng.choice([35, 35, 35, 385]); c0 = rng.randrange(5)
        x5 = rng.choice([[c0] * 4 + [(c0 + t) % 5 for t in (1, 2, 3, 4)], [c0] * 3 + [(c0 + 1) % 5] * 2 + [(c0 + t) % 5 for t in (2, 3, 4)], [c0] * 8, [c0] * 4 + [(c0 + 1) % 5] * 4])
        cy = c0 if rng.random() < 0.8 else rng.randrange(5); cz = c0 if rng.random() < 0.8 else rng.randrange(5)
        r5 = x5 + [cy] * 6 + [cz] * 6; r7 = [0] * 8 + [1, 2, 3, 4, 5, 6] * 2; r3 = [0] * 8 + [1] * 6 + [2] * 6
        for _ in range(rng.choice([0, 0, 1, 2, 3])):
            q = rng.randrange(20)
            if rng.random() < 0.5: r5[q] = rng.randrange(5)
            else: r7[q] = rng.randrange(7)
        B = []
        for q in range(20):
            res = [(r3[q], 3), (r5[q], 5), (r7[q], 7)] + ([(rng.randrange(m // 35), m // 35)] if m > 35 else [])
            b = 0
            for ai, mi in res: M = 3 * m // mi; b += ai * M * pow(M, -1, mi)
            B.append(b % (3 * m))
    elif fam == 's12':
        m = rng.choice([35, 35, 175, 5, 25, 385, 245]); m5 = 5 ** v5part(m); rest = m // m5; c12 = rng.randrange(5); oth = [c for c in range(5) if c != c12]
        c5 = [oth[q // 2] for q in range(8)] + [c12] * 12; r3 = [0] * 8 + [1] * 6 + [2] * 6
        kind7 = rng.choice(['c7', 'c7', 'c7near', 'rand', 'one'])
        if kind7 in ('c7', 'c7near'):       # modulo 7: X twice in four classes, Y and Z twice in the three others: the constant signings of both unions are bad at 7
            x7 = [0, 0, 1, 1, 2, 2, 3, 3]; rng.shuffle(x7); r7 = x7 + [4, 4, 5, 5, 6, 6] * 2
            if kind7 == 'c7near':
                for _ in range(rng.choice([1, 2])): r7[rng.randrange(20)] = rng.randrange(7)
        elif kind7 == 'rand': r7 = [rng.randrange(7) for _ in range(20)]
        else: r7 = [0] * 20
        deep = [rng.randrange(max(1, m5 // 5)) for _ in range(20)] if rng.random() < 0.5 else [0] * 20
        if rng.random() < 0.5: deep = [deep[q // 2 * 2] for q in range(20)]
        B = []
        for q in range(20):
            res = [(r3[q], 3), ((c5[q] + 5 * deep[q]) % m5, m5)]
            if rest % 7 == 0: res.append(((r7[q] + 7 * rng.choice([0, 0, 1, 3])) % 49 if rest % 49 == 0 else r7[q], 49 if rest % 49 == 0 else 7))
            if rest % 11 == 0: res.append((rng.choice([0, 0, 0, rng.randrange(11)]), 11))
            b = 0
            for ai, mi in res: M = 3 * m // mi; b += ai * M * pow(M, -1, mi)
            B.append(b % (3 * m))
    else: B = build(m, kX, kY, kZ, mode)
    n = 3 * m; nB += 1
    r = pieces.pieces(B, n, want_sets=True); assert r['classes'] == (8, 6, 6) and r['j0'] == 1 and r['III'] == 0
    S = r['sets']; sums = S['sums']; Sp = S['Sp']; A = S['A']
    X, Y, Z = [[b for b in B if b % 3 == c] for c in (0, 1, 2)]
    sX, sY, sZ = sums
    TX = Sp & (sX != sY) & (sX != sZ); TY = Sp & (sY != sX) & (sY != sZ); TZ = Sp & (sZ != sX) & (sZ != sY)
    assert not np.any(Sp & ~(TX | TY | TZ))
    tX, tY, tZ = [2 * int(t.sum()) for t in (TX, TY, TZ)]
    info = {}
    for name, Aset in (('XY', X + Y), ('XZ', X + Z), ('YZ', Y + Z)):
        Np, N5, i1, g = Nprime([b % m for b in Aset], m)
        nn = 2 * int(Np.sum()); n5 = 2 * int(N5.sum()); info[name] = (nn, n5, i1, g)
        if len(Aset) == 14:
            assert nn <= 34; st['fourteen: N\' counted'] += 1
            if n5 == 0: assert nn <= 22, ('Remark N14\' fails', Aset, m); mx['N\' of fourteen with N_5 empty'] = max(mx['N\' of fourteen with N_5 empty'], nn)
            else: assert nn <= n5 + 2
            big = i1 is not None and max(max(c.values()) for c in g.values()) >= 6
            if not big:
                sg = fast20.signsf(14); const = np.abs(sg.sum(axis=1)) == 14
                assert not np.any(Np & ~N5 & ~const), ('Fact X14 fails', Aset, m); st['Fact X14: no class of six, N\' inside N_5 and the constant signings (asserted)'] += 1
                st['Fact X14: of these with N\' not empty'] += nn > 0
            if n5 > 20:
                i_, vec = onegroup([b % m for b in Aset], m); assert vec is not None and sorted(vec.values()) in ([2, 2, 2, 4, 4], [2, 2, 2, 2, 6]), ('more than 20 without one group', Aset, m)
        else: assert nn <= 8
    nXY, nXZ, nYZ = info['XY'][0], info['XZ'][0], info['YZ'][0]
    assert tX <= nXY * nXZ // 2 and tY <= nXY * nYZ // 2 and tZ <= nXZ * nYZ // 2
    Np = r['Np']; sp = r['Sp']; NBv, heavy = nb([b % m for b in B], m)
    assert Np <= NBv, ('Lemma N20 fails', B, n, Np, NBv)
    iv = info['XY'][1] > 20 and info['XZ'][1] > 20
    if iv:
        iB = info['XY'][2]; assert iB == info['XZ'][2]
        res = sorted(set(b % 5 ** iB for b in B)); assert len(res) == 5 and len(set(b % 5 ** (iB - 1) for b in B)) == 1
        vx, vy, vz = [tuple(sum(1 for b in K if b % 5 ** iB == c) for c in res) for K in (X, Y, Z)]
        bound = caseiv.TXbound(vx, vy, vz); assert tX <= bound, ('case (IV): TX above its bound', B, n, tX, bound)
        ff = caseiv.FF(vx, vy, vz); assert tX <= ff + 2, ('E2b fails: TX above FF + 2', B, n, tX, ff)
        b2 = ff + 2 + min(4 * nXY, 8 * list2.part(vx, vy)) + min(4 * nXZ, 8 * list2.part(vx, vz))
        assert tY <= 8 * list2.part(vx, vy) and tZ <= 8 * list2.part(vx, vz) and sp <= b2, ('E2b fails: the count by a part', B, n)
        st['case (IV): TX = FF + 2'] += tX == ff + 2; st['case (IV): TX = FF'] += tX == ff; st['case (IV): TX above FF'] += tX > ff
        assert sp <= bound + (nXY + nXZ) * nYZ // 2
        st['case (IV)'] += 1; mx['case (IV): TX'] = max(mx['case (IV): TX'], tX); mx['case (IV): bound - TX, least'] = min(mx.get('case (IV): bound - TX, least', 10 ** 9), bound - tX)
        st['case (IV): TX equal to FF + FC + CF + 2'] += tX == bound
        if heavy == (4, 4, 4, 4, 4): mx['(4,4,4,4,4), case (IV): S\''] = max(mx['(4,4,4,4,4), case (IV): S\''], sp)
    else:
        assert sp <= 576, ('S\' above 576 outside case (IV)', B, n, sp)
        if (info['XY'][1] > 20) != (info['XZ'][1] > 20):
            assert sp <= 448, ('E1b fails: S\' above 448 with exactly one large union', B, n, sp)
            st['exactly one large'] += 1; mx['exactly one large: S\''] = max(mx['exactly one large: S\''], sp)
            if sp == mx['exactly one large: S\'']: best1 = (sp, r['Np'], n, sorted(B))
        if info['XY'][1] == 0 and info['XZ'][1] == 0: assert sp <= 418; st['case (I)'] += 1; mx['case (I): S\''] = max(mx['case (I): S\''], sp)
        else: st['cases (II), (III\')'] += 1; mx['cases (II), (III\'): S\''] = max(mx['cases (II), (III\'): S\''], sp)
        if heavy == (4, 4, 4, 4, 4): assert sp <= 178; mx['(4,4,4,4,4), not case (IV): S\''] = max(mx['(4,4,4,4,4), not case (IV): S\''], sp)
    assert sp + Np <= 2652, ('the trade fails', B, n, sp, Np)
    assert sp <= 468 and sp + Np <= 2524, ('E4b fails', B, n, sp, Np)
    assert sp <= 452, ('Remark S1 fails: S\' above 452', B, n, sp)
    if heavy == (12, 2, 2, 2, 2):
        st['(12,2,2,2,2)'] += 1; mx['(12,2,2,2,2): S\''] = max(mx['(12,2,2,2,2): S\''], sp); mx['(12,2,2,2,2): S\' + N\''] = max(mx['(12,2,2,2,2): S\' + N\''], sp + Np)
        assert Np <= 1840, ('T20 Remark R2 fails', B, n, Np); mx['(12,2,2,2,2): N\''] = max(mx['(12,2,2,2,2): N\''], Np)
        if iv:
            assert tY == 0 and tZ == 0 and sp == tX, ('Remark S1 fails: T_Y or T_Z not empty', B, n, tY, tZ)
            st['(12,2,2,2,2), both unions large: T_Y and T_Z empty (asserted)'] += 1; st['(12,2,2,2,2), both large: S\' = 452'] += sp == 452; st['(12,2,2,2,2), both large: S\' = 450'] += sp == 450
    elif heavy != (4, 4, 4, 4, 4): assert Np <= 2048, ('T20 Remark R1 (i) fails', B, n, Np)
    if heavy == (4, 4, 4, 4, 4):
        i5 = next(i for i in range(1, 9) if len(set(b % 5 ** i for b in B)) > 1); res5 = sorted(set(b % 5 ** i5 for b in B))
        wx, wy, wz = [tuple(sum(1 for b in K if b % 5 ** i5 == c) for c in res5) for K in (X, Y, Z)]
        b66 = caseiv.FF(wx, wy, wz) + 2 + caseiv.FF(wy, wx, wz) + caseiv.FF(wz, wx, wy)
        assert sp <= b66 <= 66, ('E3b fails', B, n, sp, b66)
        st['(4,4,4,4,4)'] += 1; st['(4,4,4,4,4): S\' = 66'] += sp == 66; mx['(4,4,4,4,4): S\''] = max(mx['(4,4,4,4,4): S\''], sp)
        st['(4,4,4,4,4): S\' equal to FF_X + 2 + FF_Y + FF_Z'] += sp == b66
    assert r['SpNp'] <= 2652
    mx['S\''] = max(mx['S\''], sp); mx['N\'(B)'] = max(mx['N\'(B)'], Np); mx['S\' + N\'(B)'] = max(mx['S\' + N\'(B)'], sp + Np)
    mx['tX'] = max(mx['tX'], tX); mx['tY'] = max(mx['tY'], tY); mx['tZ'] = max(mx['tZ'], tZ)
    if heavy: st['B one full group with a heavy list'] += 1; mx['S\' + N\' at %s' % (heavy,)] = max(mx['S\' + N\' at %s' % (heavy,)], sp + Np)
    if sp + Np == mx['S\' + N\'(B)']: bestB = (sp, Np, n, sorted(B))
print('family %s, seed %d, %.0f seconds: multisets %d; every assertion held' % (fam, seed, time.time() - t0, nB))
for k, v in sorted(st.items()): print('   count  %s: %d' % (k, v))
for k, v in sorted(mx.items()): print('   largest  %s: %d' % (k, v))
print('   a multiset with the largest S\' + N\': S\' %d, N\' %d on Z_%d: %s' % bestB)
if best1: print('   exactly one large, a multiset with the largest S\': S\' %d, N\' %d on Z_%d: %s' % best1)
