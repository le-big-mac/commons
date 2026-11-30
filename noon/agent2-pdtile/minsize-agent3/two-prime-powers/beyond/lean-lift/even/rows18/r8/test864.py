"""Role R8: tests of Lemma E864, Statement N14++ and Theorem R8 (the row (8,6,4)) against exact counts over all signings.
All counts from the definition (lib18.bad_at through r8lib).  X, Y, Z are the classes of 8, 6, 4 elements at the split level.
What is ASSERTED for every multiset B with 3-split (8,6,4) (function check18):
  G1  E (signings of II outside F_0 with three equal sums) = 7056; signings bad at 0 < v_3(d) < j_0 lie in N
  G2  n_X <= 2, n_Y in {0,4,6,8}, n_Z <= 34          (n_C = |N'(B minus C)|; Lemma N, Lemma N12, Lemma N14)
  G3  |T_X| <= n_Y n_Z / 2, |T_Y| <= n_X n_Z / 2, |T_Z| <= n_X n_Y / 2, S' = T_X u T_Y u T_Z     (Lemma E864 (1))
  G4  |S'| <= 178, |N'| <= 544, |S'| + |N'| <= 662, III outside F_0 <= 1248, Bad outside F_0 <= 8966
  G5  Lemma N18 (b), (c), (d) as used: with P5 = signings outside F_0 bad at a power of 5:  P5 <= 168 => |N'| <= 456;
      168 < P5 <= 256 => |N'| <= 288; P5 > 256 => B is one full group of one of the five structures at a level of 5
      and |N'| <= 544, 512, 482, 480, 484
  if B is one full group (4,4,4,4,2) at a level i of 5 (classes c_t, vectors k_X, k_Y, k_Z):
  H1  n_X != 0 => k_X = (2,2,2,2,0) (0 at the class of two)                      (Claim A)
  H2  n_Y in {0,8}; n_Y = 8 => s - k_Y is a permutation of (4,2,2,2,2), and N'(X u Z) = "five equal sums, not 0"   (Claim B)
  H3  n_Z > 2 => s - k_Z is a permutation of (4,4,2,2,2); and N'(X u Y) lies in "five equal sums" u {all equal} (Claim C)
  H4  |S'| <= 34;  finer: n_X = 0 => |S'| <= 20                                                   (Lemma E864 (2))
  if B is one full group (6,4,4,2,2) at a level i of 5:
  K1  n_X != 0 => k_X = (4,2,2,0,0) or (0,3,3,1,1)                                (Claim A')
  K2  n_Y = 8 => s - k_Y is a permutation of (4,2,2,2,2)                          (Claim B')
  K3  n_X != 0 and n_Y = 8 => n_Z <= 2
  K4  |S'| <= 142                                                                  (Lemma E864 (3))
For every multiset A of fourteen elements met (the X u Y of each B, and those of mode n14) (function check14):
  M1  if A has no live level of 5, every signing of N'(A) has fourteen equal signs            (Statement N14++ (i))
  M2  if no class of A modulo 5^(i_1) has six or more elements (i_1 the first live level of 5), every signing of N'(A)
      is bad at 5^(i_1) or has fourteen equal signs        (Statement N14++ (ii) with Lemma N14: N' = N_5 u N_7c u N_7x u N_11)
Mode pairs: Remark P86' of T16 for a class of eight and a class of six on one modulus: the pairs of bad signings, bad at one
common divisor, not both of sum 0, number at most 208; at most 160 if one of O_8, O_6 is empty.
usage: test864.py MODE SEED SECONDS      MODE in exh15, exh105, rand, tree, n14, pairs"""
import sys, random, time, itertools
import numpy as np
from collections import Counter
import lib18, r8lib

mode, seed, secs = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
rng = random.Random(seed); t0 = time.time()
HEAVY = {(4, 4, 4, 4, 2): 544, (6, 4, 4, 2, 2): 512, (6, 6, 2, 2, 2): 482, (8, 4, 2, 2, 2): 480, (10, 2, 2, 2, 2): 484}
stat = Counter(); mx = Counter(); met = Counter()

def pow5(n):
    a = 0
    while n % 5 ** (a + 1) == 0: a += 1
    return a
def first_live5(A, n):
    for i in range(1, pow5(n) + 1):
        groups = {}
        for b in A: groups.setdefault(b % 5 ** (i - 1), set()).add(b % 5 ** i)
        if any(len(s) == 5 for s in groups.values()): return i
    return None
def one_full_group(B, n):
    """(i, list of the five residues modulo 5^i) if B lies in one class modulo 5^(i-1) and meets five classes modulo 5^i"""
    for i in range(1, pow5(n) + 1):
        cl = Counter(b % 5 ** i for b in B)
        if len(cl) > 1: return (i, sorted(cl, key=lambda r: (-cl[r], r))) if len(cl) == 5 else None
    return None

def check14(A, n, tag):
    m = 14; S = lib18.signs(m)
    Np = r8lib.nprime(A, n, want_set=True)
    i1 = first_live5(A, n)
    alleq = np.zeros(len(S), dtype=bool); alleq[0] = True
    stat['fourteen ' + tag] += 1
    if i1 is None:
        assert not (Np & ~alleq).any(), ('M1', A, n)
        stat['fourteen without a live level of 5'] += 1; mx['N\' of fourteen without a live level of 5'] = max(mx['N\' of fourteen without a live level of 5'], 2 * int(Np.sum()))
        return
    big = max(Counter(b % 5 ** i1 for b in A).values())
    if big <= 5:
        b5 = lib18.bad_at(A, 5 ** i1, S)
        assert not (Np & ~alleq & ~b5).any(), ('M2', A, n, i1)
        stat['fourteen with a live level of 5 and classes of at most five'] += 1
        if (Np & alleq).any() and not (alleq & b5).any(): stat['   of them with the two signings of fourteen equal signs in N\' (not bad at the power of 5)'] += 1
        mx['N\' of fourteen, classes of at most five'] = max(mx['N\' of fourteen, classes of at most five'], 2 * int(Np.sum()))
    else:
        stat['fourteen with a class of six or more modulo 5^(i_1) (M2 says nothing)'] += 1
        b5 = lib18.bad_at(A, 5 ** i1, S)
        if (Np & ~alleq & ~b5).any(): stat['   of them with a signing of N\' that is neither bad at 5^(i_1) nor of fourteen equal signs'] += 1

def check18(B, n, tag, do14=True):
    out = r8lib.pieces(B, n, masks=True)
    assert out['split'] == (8, 6, 4), (B, n, out['split'])
    X, Y, Z = out['classes']; A = out['masks']['A']; Sm = out['masks']['S']
    assert out['E'] == 7056 and out['EQALL'] == 7056 and out['LOWBAD'] == 0, ('G1', B, n, out['E'])
    BX = [B[k] for k in X]; BY = [B[k] for k in Y]; BZ = [B[k] for k in Z]
    nX = r8lib.nprime(BY + BZ, n); nY = r8lib.nprime(BX + BZ, n); nZ = r8lib.nprime(BX + BY, n)
    assert nX <= 2 and nY in (0, 4, 6, 8) and nZ <= 34, ('G2', B, n, nX, nY, nZ)
    sX = A[:, X].sum(axis=1, dtype=np.int64); sY = A[:, Y].sum(axis=1, dtype=np.int64); sZ = A[:, Z].sum(axis=1, dtype=np.int64)
    TX = Sm & (sX != sY) & (sX != sZ); TY = Sm & (sY != sX) & (sY != sZ); TZ = Sm & (sZ != sX) & (sZ != sY)
    tX, tY, tZ = 2 * int(TX.sum()), 2 * int(TY.sum()), 2 * int(TZ.sum())
    assert not (Sm & ~(TX | TY | TZ)).any()
    assert 2 * tX <= nY * nZ and 2 * tY <= nX * nZ and 2 * tZ <= nX * nY, ('G3', B, n, (tX, tY, tZ), (nX, nY, nZ))
    S, N, III, BAD = out['S'], out['N'], out['III'], out['BAD']
    assert S <= 178 and N <= 544 and S + N <= 662 and III <= 1248 and BAD <= 8966, ('G4', B, n, S, N, III, BAD)
    # G5: Lemma N18 as used
    P5 = np.zeros(len(A), dtype=bool)
    for i in range(1, pow5(n) + 1): P5 |= lib18.bad_at(B, 5 ** i, A)
    p5 = 2 * int((P5 & (A.sum(axis=1, dtype=np.int64) != 0)).sum())
    og = one_full_group(B, n); s = None
    if og is not None:
        i, res = og; q = 5 ** i
        s = tuple(sum(1 for b in B if b % q == r) for r in res)
        kX = tuple(sum(1 for b in BX if b % q == r) for r in res); kY = tuple(sum(1 for b in BY if b % q == r) for r in res); kZ = tuple(sum(1 for b in BZ if b % q == r) for r in res)
    if p5 <= 168: assert N <= 456, ('G5 low', B, n, p5, N); case = 'at most 168 at the powers of 5'
    elif p5 <= 256: assert N <= 288, ('G5 mid', B, n, p5, N); case = 'between 169 and 256 at the powers of 5'
    else:
        assert s in HEAVY and N <= HEAVY[s], ('G5 heavy', B, n, p5, N, s); case = 'heavy %s' % (s,)
    stat['eighteen ' + tag] += 1; stat['eighteen, ' + case] += 1
    key = case
    mx['S, ' + key] = max(mx['S, ' + key], S); mx['S + N, ' + key] = max(mx['S + N, ' + key], S + N); mx['N, ' + key] = max(mx['N, ' + key], N)
    mx['BAD'] = max(mx['BAD'], BAD); mx['III'] = max(mx['III'], III); mx['S'] = max(mx['S'], S); mx['S + N'] = max(mx['S + N'], S + N)
    mx['nX'] = max(mx['nX'], nX); mx['nY'] = max(mx['nY'], nY); mx['nZ'] = max(mx['nZ'], nZ)
    mx['tX'] = max(mx['tX'], tX); mx['tY'] = max(mx['tY'], tY); mx['tZ'] = max(mx['tZ'], tZ)
    if tX and 2 * tX == nY * nZ: met['|T_X| = n_Y n_Z / 2 with T_X not empty'] += 1
    if tY and 2 * tY == nX * nZ: met['|T_Y| = n_X n_Z / 2 with T_Y not empty'] += 1
    if tZ and 2 * tZ == nX * nY: met['|T_Z| = n_X n_Y / 2 with T_Z not empty'] += 1
    if nX and nY and nZ: stat['eighteen with n_X, n_Y, n_Z all not 0'] += 1
    if s == (4, 4, 4, 4, 2):
        if nX: assert kX == (2, 2, 2, 2, 0), ('H1', B, n, kX); stat['(4,4,4,4,2) with n_X != 0'] += 1
        assert nY in (0, 8), ('H2', B, n, nY)
        if nY == 8:
            assert tuple(sorted((s[t] - kY[t] for t in range(5)), reverse=True)) == (4, 2, 2, 2, 2), ('H2', B, n, kY)
            stat['(4,4,4,4,2) with n_Y = 8'] += 1
            AY = BX + BZ; m = 12; S12 = lib18.signs(m); Np = r8lib.nprime(AY, n, want_set=True)
            b5 = lib18.bad_at(AY, q, S12) & (S12.sum(axis=1, dtype=np.int64) != 0)
            assert (Np == b5).all(), ('H2 set', B, n)
        if nZ > 2:
            assert tuple(sorted((s[t] - kZ[t] for t in range(5)), reverse=True)) == (4, 4, 2, 2, 2), ('H3', B, n, kZ)
            stat['(4,4,4,4,2) with n_Z > 2'] += 1
        AZ = BX + BY; S14 = lib18.signs(14); Np = r8lib.nprime(AZ, n, want_set=True); alleq = np.zeros(len(S14), dtype=bool); alleq[0] = True
        b5 = lib18.bad_at(AZ, q, S14)
        assert not (Np & ~alleq & ~b5).any(), ('H3 set', B, n)
        assert S <= 34, ('H4', B, n, S)
        if nX == 0: assert S <= 20, ('H4 finer', B, n, S)
        mx['S under (4,4,4,4,2) with n_X = 0'] = max(mx['S under (4,4,4,4,2) with n_X = 0'], S if nX == 0 else 0)
        mx['S under (4,4,4,4,2) with n_X != 0'] = max(mx['S under (4,4,4,4,2) with n_X != 0'], S if nX else 0)
    if s == (6, 4, 4, 2, 2):
        if nX: assert kX in ((4, 2, 2, 0, 0), (0, 3, 3, 1, 1)), ('K1', B, n, kX); stat['(6,4,4,2,2) with n_X != 0, k_X = %s' % (kX,)] += 1
        if nY == 8: assert tuple(sorted((s[t] - kY[t] for t in range(5)), reverse=True)) == (4, 2, 2, 2, 2), ('K2', B, n, kY); stat['(6,4,4,2,2) with n_Y = 8'] += 1
        if nX and nY == 8: assert nZ <= 2, ('K3', B, n, nZ); stat['(6,4,4,2,2) with n_X != 0 and n_Y = 8'] += 1
        assert S <= 142, ('K4', B, n, S)
        mx['S under (6,4,4,2,2) with n_X = 0'] = max(mx['S under (6,4,4,2,2) with n_X = 0'], S if nX == 0 else 0)
        mx['S under (6,4,4,2,2) with n_X != 0'] = max(mx['S under (6,4,4,2,2) with n_X != 0'], S if nX else 0)
        if nY in (4, 6): stat['(6,4,4,2,2) with n_Y = %d' % nY] += 1
    if do14: check14(BX + BY, n, 'as X u Y of a built eighteen')
    return out

def matrices(s, canonical=True):
    """all triples (kX, kY, kZ) of vectors with sums 8, 6, 4 and kX + kY + kZ = s; canonical: one triple from each orbit
    of the permutations of the classes c_t of equal size (the columns of equal size in non-decreasing order)"""
    out = []
    for kZ in itertools.product(*[range(min(4, x) + 1) for x in s]):
        if sum(kZ) != 4: continue
        rest = [s[t] - kZ[t] for t in range(5)]
        for kY in itertools.product(*[range(min(6, x) + 1) for x in rest]):
            if sum(kY) != 6: continue
            kX = tuple(rest[t] - kY[t] for t in range(5))
            cols = [(s[t], kX[t], kY[t], kZ[t]) for t in range(5)]
            if canonical and any(cols[t][0] == cols[t + 1][0] and cols[t] > cols[t + 1] for t in range(4)): continue
            out.append((kX, kY, kZ))
    return out

def from_k(ks, mods, extra):
    """B on Z_(3 * prod(mods[1:])) ... class c gets the residues modulo 5 of ks[c]; extra[k] = further residues of element k"""
    B = []; k = 0
    for c in range(3):
        for t in range(5):
            for _ in range(ks[c][t]):
                B.append(r8lib.crt([c, t] + list(extra[k]), [3, 5] + mods)); k += 1
    return B

P7S = [(4, 4, 2, 2, 2, 2, 2), (6, 2, 2, 2, 2, 2, 2), (2, 2, 2, 2, 2, 2, 2), (8, 2, 2, 2, 2, 2), (4, 4, 4, 2, 2, 2), (5, 4, 1, 1, 1, 1, 1), (8, 1, 1, 1, 1, 1, 1), (10, 1, 1, 1, 1, 1, 1), (3, 3, 3, 3, 2, 2, 2), (9, 4, 1, 1, 1, 1, 1), (12, 1, 1, 1, 1, 1, 1), (1,) * 7 + (1,) * 7]
def res7(kind):
    """eighteen residues modulo 7"""
    if kind == 'rand': return [rng.randrange(7) for _ in range(18)]
    if kind == 'few':
        pool = rng.sample(range(7), rng.choice([2, 3, 4, 5])); return [rng.choice(pool) for _ in range(18)]
    if kind == 'pairsXY':     # X u Y is (2,2,2,2,2,2,2) or two groups (1^7) at 7, Z anything
        r = [t for t in range(7) for _ in range(2)]; rng.shuffle(r); return r + [rng.randrange(7) for _ in range(4)]
    p = rng.choice(P7S); r = [t % 7 for t in range(len(p)) for _ in range(p[t])][:18]
    r += [rng.randrange(7) for _ in range(18 - len(r))]
    if rng.random() < 0.5:
        pairs = [r[i:i + 2] for i in range(0, 18, 2)]; rng.shuffle(pairs); r = [x for pr in pairs for x in pr]
    else: rng.shuffle(r)
    return r

def summary(title):
    print(title)
    for k in sorted(stat): print('   count  %s: %d' % (k, stat[k]))
    for k in sorted(mx): print('   largest met  %s: %d' % (k, mx[k]))
    for k in sorted(met): print('   equality met  %s: %d multisets' % (k, met[k]))
    print('   no assertion failed; %d seconds' % (time.time() - t0), flush=True)

if mode in ('exh15', 'exh105'):
    # all vector triples for the two critical structures (and the three other heavy ones): exh15 on Z_15 (nothing but 5),
    # exh105 on Z_105 with residues modulo 7 drawn for each triple
    rounds = 0; stopped = False
    while not stopped:
        rounds += 1
        for s in HEAVY:
            M = matrices(s)
            for ks in M:
                if time.time() - t0 > secs: stopped = True; break
                if mode == 'exh15': B = from_k(ks, [], [()] * 18); n = 15
                else:
                    r7 = res7(rng.choice(['struct', 'struct', 'pairsXY', 'rand', 'few'])); B = from_k(ks, [7], [(x,) for x in r7]); n = 105
                check18(B, n, '%s on Z_%d, triple of vectors' % (s, n))
            if stopped: break
            stat['vector triples of %s up to permutations of classes of equal size (all of them: %d of %d)' % (s, len(M), len(matrices(s, False)))] = len(M)
        if mode == 'exh15': break
    stat['complete rounds over all triples of the five structures' if not stopped else 'STOPPED BY THE CLOCK in round'] = rounds
    summary('mode %s, seed %d: every triple (k_X, k_Y, k_Z) of the five heavy structures' % (mode, seed))

if mode == 'rand':
    # multisets on Z_(3m): the residues modulo m by structures of 5 (levels 1 and 2), of 7, of 11, of 13, or random
    MS = [35, 25, 175, 55, 65, 385, 5, 7, 245, 275]
    while time.time() - t0 < secs:
        m = rng.choice(MS); pp = [q for p, q in lib18.ppfac(m)]
        comp = {}
        for q in pp:
            if q in (5, 25):
                u = rng.random()
                if u < 0.45: s = rng.choice(list(HEAVY))
                elif u < 0.65: s = rng.choice([(4, 4, 4, 2, 2, 2), (6, 4, 2, 2, 2, 2), (8, 2, 2, 2, 2, 2), (4, 4, 2, 2, 2, 4), (6, 2, 2, 2, 2, 4), (5, 5, 4, 2, 2), (4, 4, 4, 3, 3), (6, 6, 4, 1, 1), (10, 5, 1, 1, 1), (9, 1, 1, 1, 1, 5), (7, 3, 1, 1, 1, 5), (5, 3, 3, 1, 1, 5), (6, 5, 3, 2, 2), (7, 4, 3, 2, 2), (10, 4, 2, 1, 1), (14, 1, 1, 1, 1), (12, 2, 2, 1, 1)])
                else: s = None
                if s is None: d1 = [rng.randrange(5) for _ in range(18)]
                else:
                    d1 = [t for t in range(len(s)) for _ in range(s[t])]       # t = 5 means "outside the group" (used at level 2)
                    v = rng.random()
                    if v < 0.4:
                        pairs = [d1[i:i + 2] for i in range(0, 18, 2)]; rng.shuffle(pairs); d1 = [x for pr in pairs for x in pr]
                    elif v < 0.8: rng.shuffle(d1)
                    else:      # targeted: s - k_Y a permutation of (4,2,2,2,2) where that is possible
                        for _ in range(200):
                            rng.shuffle(d1); kY = Counter(d1[8:14])
                            if sorted((s[t] - kY[t] for t in range(5)), reverse=True) == [4, 2, 2, 2, 2]: break
                if q == 5: comp[q] = [x % 5 for x in d1]
                else:
                    w = rng.random()
                    if w < 0.35:      # the structure at level 2: one class modulo 5, 'outside' elements in another class modulo 5
                        comp[q] = [(5 * x if x < 5 else 1 + 5 * rng.randrange(5)) for x in d1]
                    elif w < 0.7:     # the structure at level 1, second digits random (deeper levels may be live inside classes)
                        comp[q] = [(x % 5) + 5 * rng.randrange(5) for x in d1]
                    elif w < 0.85:    # second digits: full groups (1^5) or (2,1,1,1,1) inside the large classes
                        cnt = Counter(); c2 = []
                        for x in d1: c2.append((x % 5) + 5 * (cnt[x] % 5)); cnt[x] += 1
                        comp[q] = c2
                    else: comp[q] = [(x % 5) + 5 * rng.choice([0, 0, 1]) for x in d1]
            elif q in (7, 49):
                r = res7(rng.choice(['struct', 'struct', 'pairsXY', 'rand', 'few']))
                comp[q] = [x + 7 * rng.randrange(7) * (rng.random() < 0.3) for x in r] if q == 49 else r
            else:
                pool = rng.sample(range(q), rng.choice([2, 3, q]))
                r = [rng.choice(pool) for _ in range(18)]
                if rng.random() < 0.4:       # a full group with single elements: q different residues first
                    r = list(range(q)) + [rng.choice(pool) for _ in range(18 - q)]; rng.shuffle(r)
                comp[q] = r
        B = [r8lib.crt([c] + [comp[q][k] for q in pp], [3] + pp) for k, c in enumerate([0] * 8 + [1] * 6 + [2] * 4)]
        check18(B, 3 * m, 'on Z_(3m), m in %s' % MS)
        stat['   modulus Z_%d' % (3 * m)] += 1
    summary('mode rand, seed %d' % seed)

def gen_tree(size, depth, maxdepth):
    """size digits-strings in base 3 (as integers below 3^maxdepth): a random 3-tree"""
    if size == 0: return []
    if depth >= maxdepth or size == 1 or rng.random() < 0.2: return [0] * size
    while True:
        parts = [0, 0, 0]
        if rng.random() < 0.6 and size % 2 == 0:
            for _ in range(size // 2): parts[rng.randrange(3)] += 2
        else:
            for _ in range(size): parts[rng.randrange(3)] += 1
        if max(parts) < size or rng.random() < 0.3: break
    out = []
    for dg, p in enumerate(parts): out += [dg * 3 ** depth + x for x in gen_tree(p, depth + 1, maxdepth)]
    return out

if mode == 'tree':
    # moduli with 9, 27, 81: random 3-trees inside the three classes (and the tree with III = 1248), residues at 5 and 7 by
    # the heavy structures or random or none: the whole row
    NS = [(27, 1), (81, 1), (27, 5), (81, 5), (27, 35), (81, 35), (9, 35), (243, 5)]
    while time.time() - t0 < secs:
        n3, m = rng.choice(NS); a = 0
        while 3 ** (a + 1) <= n3: a += 1
        if rng.random() < 0.5:
            tx = [0, 0, 0, 0, 1, 1, 2, 2]; ty = [3 * x for x in [0, 0, 1, 1, 2, 2]] if a >= 3 else [0, 0, 1, 1, 2, 2]; tz = [0] * 4
            if rng.random() < 0.3: tx = gen_tree(8, 0, a - 1)
            if rng.random() < 0.3: ty = gen_tree(6, 0, a - 1)
            if rng.random() < 0.3: tz = gen_tree(4, 0, a - 1)
        else: tx, ty, tz = gen_tree(8, 0, a - 1), gen_tree(6, 0, a - 1), gen_tree(4, 0, a - 1)
        r3 = [3 * x for x in tx] + [1 + 3 * x for x in ty] + [2 + 3 * x for x in tz]
        pp = [q for p, q in lib18.ppfac(m)]; comp = {}
        for q in pp:
            if q == 5:
                s = rng.choice(list(HEAVY) + [None]); d1 = [rng.randrange(5) for _ in range(18)] if s is None else [t for t in range(5) for _ in range(s[t])]
            else: d1 = res7('struct')
            if rng.random() < 0.7:
                pairs = [d1[i:i + 2] for i in range(0, 18, 2)]; rng.shuffle(pairs); d1 = [x for pr in pairs for x in pr]
            else: rng.shuffle(d1)
            comp[q] = d1
        # elements sorted inside each class so that equal 3-parts sit next to each other (pairs get equal residues)
        order = sorted(range(8), key=lambda k: r3[k]) + [8 + k for k in sorted(range(6), key=lambda k: r3[8 + k])] + [14 + k for k in sorted(range(4), key=lambda k: r3[14 + k])]
        B = [0] * 18
        for pos, k in enumerate(order): B[k] = r8lib.crt([r3[k]] + [comp[q][pos] for q in pp], [n3] + pp)
        j0, cl = r8lib.split_level(B, n3 * m)
        out = check18(B, n3 * m, 'with a 3-tree, moduli %s' % [x * y for x, y in NS], do14=False)
        stat['   modulus Z_%d' % (n3 * m)] += 1
        if out['III'] == 1248: met['III outside F_0 = 1248'] += 1
        if out['BAD'] >= mx['BAD']: best = (out['BAD'], out['E'], out['S'], out['III'], out['N'], n3 * m, sorted(B))
    summary('mode tree, seed %d' % seed)
    print('   the largest Bad outside F_0 met: %d (E %d, S\' %d, III %d, N\' %d) on Z_%d %s' % best)

if mode == 'n14':
    # fourteen elements on moduli prime to 3: structures of 7 with a full group and single elements (case (C) of T14's proof),
    # (2^7), two (1^7); residues modulo 5 (levels 1, 2) random, by small classes, or so that single elements share a class
    C7 = [(8, 1, 1, 1, 1, 1, 1), (6, 1, 1, 1, 1, 1, 1), (5, 4, 1, 1, 1, 1, 1), (6, 3, 1, 1, 1, 1, 1), (4, 3, 3, 1, 1, 1, 1), (4, 3, 1, 1, 1, 1, 1), (4, 1, 1, 1, 1, 1, 1), (3, 1, 1, 1, 1, 1, 1), (1,) * 7, (2,) * 7, (1,) * 14]
    MS = [35, 175, 385, 55, 245, 5, 25, 7]
    while time.time() - t0 < secs:
        m = rng.choice(MS); pp = [q for p, q in lib18.ppfac(m)]; comp = {}
        p7 = rng.choice(C7); r7 = [t % 7 for t in range(len(p7)) for _ in range(p7[t])]
        out_n = 14 - len(r7); r7 += [(0 if rng.random() < 0.5 else rng.randrange(7)) for _ in range(out_n)]
        single = [k for k in range(14) if r7.count(r7[k]) == 1]
        for q in pp:
            if q in (5, 25):
                u = rng.random()
                if u < 0.3: d = [rng.randrange(5) for _ in range(14)]
                elif u < 0.6:       # the single elements of the group of 7 in one class modulo 5, the others spread
                    d = [0 if k in single else rng.randrange(5) for k in range(14)]
                    if rng.random() < 0.5:
                        for k in rng.sample(single, min(len(single), rng.choice([1, 2, 3]))): d[k] = rng.randrange(5)
                elif u < 0.8:       # classes of at most five: a random arrangement with five classes
                    sz = rng.choice([(4, 4, 2, 2, 2), (5, 5, 2, 1, 1), (5, 4, 3, 1, 1), (3, 3, 3, 3, 2), (5, 3, 3, 2, 1), (4, 4, 4, 1, 1), (5, 5, 4), (5, 5, 2, 2), (4, 4, 4, 2), (5, 4, 4, 1)])
                    d = [t for t in range(len(sz)) for _ in range(sz[t])]; rng.shuffle(d)
                else:
                    sz = rng.choice([(6, 2, 2, 2, 2), (10, 1, 1, 1, 1), (6, 5, 1, 1, 1), (7, 4, 1, 1, 1), (6, 4, 4), (8, 3, 1, 1, 1)])
                    d = [t for t in range(len(sz)) for _ in range(sz[t])]; rng.shuffle(d)
                if q == 25:
                    w = rng.random()
                    if w < 0.4: d = [5 * x for x in d]                     # the arrangement at level 2
                    elif w < 0.8: d = [x + 5 * rng.randrange(5) for x in d]
                    else:
                        cnt = Counter(); d2 = []
                        for x in d: d2.append(x + 5 * (cnt[x] % 5)); cnt[x] += 1
                        d = d2
                comp[q] = d
            elif q in (7, 49): comp[q] = [x + 7 * rng.randrange(7) * (rng.random() < 0.3) for x in r7] if q == 49 else r7
            else:
                r = [rng.randrange(3) for _ in range(14)]
                if rng.random() < 0.6: r = list(range(11)) + [rng.randrange(11) for _ in range(3)]; rng.shuffle(r)
                comp[q] = r
        A = [r8lib.crt([comp[q][k] for q in pp], pp) for k in range(14)]
        check14(A, m, 'built in mode n14'); stat['   modulus Z_%d' % m] += 1
    summary('mode n14, seed %d' % seed)

if mode == 'pairs':
    NS = [27, 81, 243, 45, 135, 405, 63, 189, 9, 315, 729]
    S8 = lib18.signs(8); S6 = lib18.signs(6); z8 = S8.sum(axis=1) == 0; z6 = S6.sum(axis=1) == 0
    best = (-1,); bycase = Counter()
    def level(C, n):
        j = 1
        while n % 3 ** j == 0:
            if len(set(c % 3 ** j for c in C)) > 1: return j
            j += 1
        return 99
    while time.time() - t0 < secs:
        n = rng.choice(NS); n3 = 1
        while n % (3 * n3) == 0: n3 *= 3
        a = 0
        while 3 ** (a + 1) <= n3: a += 1
        rest = n // n3
        def cls(size):
            u = rng.random()
            if size == 8 and u < 0.25: t = [0, 0, 0, 0, 1, 1, 2, 2]
            elif size == 6 and u < 0.25: t = [0, 0, 1, 1, 2, 2]
            else: t = gen_tree(size, 0, a)
            sh = rng.choice([0, 0, 1, 2]) if a >= 2 else 0     # push the class down by sh levels
            t = [(x * 3 ** sh) % n3 for x in t]
            if rest > 1:
                v = rng.random()
                o = [0] * size if v < 0.5 else ([rng.randrange(rest) for _ in range(size)] if v < 0.75 else [rng.choice([0, rest // 5 if rest % 5 == 0 else 1]) for _ in range(size)])
                if rng.random() < 0.5: o = [o[i // 2 * 2] for i in range(size)]
                order = sorted(range(size), key=lambda k: t[k]); c = [0] * size
                for pos, k in enumerate(order): c[k] = r8lib.crt([t[k], o[pos]], [n3, rest])
                return c
            return t
        C = cls(8); K = cls(6)
        pairs = np.zeros((len(S8), len(S6)), dtype=bool); o8 = np.zeros(len(S8), dtype=bool); o6 = np.zeros(len(S6), dtype=bool)
        for d in lib18.divisors(n):
            b8 = lib18.bad_at(C, d, S8); b6 = lib18.bad_at(K, d, S6)
            pairs |= b8[:, None] & b6[None, :]; o8 |= b8 & ~z8; o6 |= b6 & ~z6
        pairs &= ~(z8[:, None] & z6[None, :]); cnt = 4 * int(pairs.sum())
        j8, j6 = level(C, n), level(K, n)
        e8, e6 = not o8.any(), not o6.any()
        if e8 or e6: bound = 160; case = 'one of O_8, O_6 empty'
        elif j6 == j8: bound = 128; case = 'both not empty, j_6 = j_8'
        elif j6 > j8: bound = 208; case = 'both not empty, j_6 > j_8'
        else: bound = 204; case = 'both not empty, j_6 < j_8'
        assert cnt <= bound, ('P86\'', C, K, n, cnt, case)
        assert 2 * int(o8.sum()) <= 8 and 2 * int(o6.sum()) <= 2
        stat['pairs of classes'] += 1; stat['   ' + case] += 1; bycase[case] = max(bycase[case], cnt)
        if cnt > best[0]: best = (cnt, n, sorted(C), sorted(K))
        if cnt == 208: met['208 pairs'] += 1
    summary('mode pairs, seed %d: T16\'s Remark P86\' (at most 208; by cases 160, 128, 208, 204)' % seed)
    print('   largest numbers of pairs met, by case: %s' % dict(bycase))
    print('   largest met: %d pairs on Z_%d: %s with %s' % best)
