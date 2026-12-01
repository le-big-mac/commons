"""W18: the statements held against exact counts over all signings (w18lib.analyse), on built multisets of eighteen elements.
usage: test_w18.py M SECONDS SEED MODE     (M prime to 3: the modulus is 81*M; MODE: mix | tree | four | vec)
ASSERTED for every multiset (the names are those of result.md):
  Lemma 1 (inside analyse): Z lies in (II u III) minus F_0; two classes: Z lies in III, no witness at level j_1; no witness below j_1;
           Bad minus (F_0 u N') lies in Z; Z lies in E u (S' with a witness at level j_1) u Z_III
  Theorem 8: |Z(C)| <= the number of the 3-split (TABLE below; with 8430 and 8458, the numbers given the remarks)
  Proposition 4 ((14,2,2)): s_C <= min(n(A), n(A')); |Z_III| <= 4 |Z(C_14)| (Lemma 2); Lemma 3: |Z(C_14)| <= 570, or <= 572 + m_Q for (10,2,2); |Z(C)| <= 8430
  Proposition 5 ((10,4,4)): |Z_III| <= 36 |Z(C_10)|, |Z(C_10)| <= 38; s_C <= 130
  Proposition 6 ((8,6,4)): |Z_III| <= 1248; s_C <= (n_Y n_Z + n_X n_Z + n_X n_Y)/2; s_C <= 164; s_C <= 128 if n_X = 0
  Proposition 7 ((6,6,6)): |Z_III| <= 1248; s_C <= (n_1 n_2 + n_1 n_3 + n_2 n_3)/2; s_C <= 36 if n_1 = n_2 = n_3 = 8; |S'| <= 36 always;
           (d): |S'| <= 36 if every signing of N' of the three unions has eleven equal signs; (e), (f): |S'| <= 32, 26, 36 if one, two, three unions have a signing of N' with another sum
  Theorem 9: if every union of two classes (at the split level) is 5-free, then |Z(C)| <= 8432 (the four splits; the others by the table)
  Lemma 10 and Theorem 11 (mode four, and whenever it applies): C with exactly four classes modulo 5, of sizes (6,4,4,4): every union of
           two classes is 5-free and |Z(C)| <= 8432
  Proposition 12: C one full group at level 1 of 5 with sizes (4,4,4,4,2): |Z(C)| <= 8440; (6,4,4,2,2): <= 8464; the three other lists: <= 8468
A count from below never proves a bound; an assertion that fails stops the run with the multiset."""
import sys, time, math, itertools, re
import numpy as np
from collections import Counter
import w18lib
from w18lib import analyse, nprime, classes
m, secs, seed, mode = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
rng = np.random.default_rng(seed); Q3 = 81; n = Q3 * m
TABLE = {(18,): 0, (17, 1): 0, (16, 2): 4696, (15, 3): 8316, (14, 4): 3684, (13, 5): 8178, (12, 6): 5236, (11, 7): 7432, (10, 8): 5136,
         (9, 9): 7038, (16, 1, 1): 4448, (15, 2, 1): 0, (14, 3, 1): 3606, (14, 2, 2): 8430, (13, 4, 1): 3466, (13, 3, 2): 4974,
         (12, 5, 1): 3300, (12, 4, 2): 8388, (12, 3, 3): 6070, (11, 6, 1): 3728, (11, 5, 2): 5504, (11, 4, 3): 6640, (10, 7, 1): 3220,
         (10, 6, 2): 8412, (10, 5, 3): 6460, (10, 4, 4): 8458, (9, 8, 1): 3302, (9, 7, 2): 5252, (9, 6, 3): 6284, (9, 5, 4): 7138,
         (8, 8, 2): 8178, (8, 7, 3): 6280, (8, 6, 4): 8468, (8, 5, 5): 7362, (7, 7, 4): 7736, (7, 6, 5): 7316, (6, 6, 6): 8468}
assert len(TABLE) == 37
NAMED = [[558, 558, 646, 646, 1355, 1355, 1463, 1463, 1555, 1555, 1599, 1599, 1924, 1924, 2037, 2037, 2381, 2381],
         [244, 244, 252, 252, 651, 651, 1215, 1215, 1647, 1647, 1755, 1755, 1784, 1784, 2598, 2598, 2691, 2691],
         [66, 66, 443, 443, 928, 928, 1170, 1170, 1272, 1272, 1560, 1560, 1738, 1738, 2184, 2184, 2468, 2468],
         [54, 54, 168, 168, 219, 219, 381, 381, 465, 465, 482, 482, 585, 585, 603, 603, 622, 622]]
R8 = [1701, 1701, 3402, 3402, 2703, 2703, 3354, 3354, 1675, 1675, 955, 955, 235, 235, 3890, 3890, 1595, 1595]   # modulo 27 only
def parts3(s):
    out = []
    for a in range(s, 0, -1):
        for b in range(min(a, s - a), -1, -1):
            c = s - a - b
            if c <= b and c >= 0 and (b > 0): out.append(tuple(x for x in (a, b, c) if x))
    return out
def tree(size, depth, first=None):
    """residues modulo 3^(4-depth) of `size` elements that are congruent below; a random 3-tree"""
    if size == 0: return []
    if depth == 4 or size == 1: return [0] * size
    if first is None:
        if rng.random() < 0.12: return [0] * size
        opts = parts3(size); ev = [p for p in opts if all(x % 2 == 0 for x in p)]
        p = ev[int(rng.integers(len(ev)))] if ev and rng.random() < 0.7 else opts[int(rng.integers(len(opts)))]
    else: p = first
    out = []; digs = [int(x) for x in rng.permutation(3)]
    for dg, q in zip(digs, p): out += [dg + 3 * t for t in tree(q, depth + 1)]
    return out
SPLITS = [s for s in TABLE if len(s) >= 2]
HOT = [(6, 6, 6), (14, 2, 2), (10, 4, 4), (8, 6, 4), (10, 6, 2), (12, 4, 2), (8, 8, 2)]
LIST5 = [(4, 4, 4, 4, 2), (6, 4, 4, 2, 2), (6, 6, 2, 2, 2), (8, 4, 2, 2, 2), (10, 2, 2, 2, 2), (6, 3, 3, 3, 3), (5, 4, 3, 3, 3), (4, 4, 4, 3, 3),
         (6, 4, 4, 4, 0), (6, 4, 4, 4, 0), (5, 5, 4, 2, 2), (5, 4, 4, 3, 2), (6, 4, 3, 3, 2), (8, 3, 3, 2, 2), (7, 4, 3, 2, 2), (9, 3, 2, 2, 2), (7, 5, 2, 2, 2),
         (6, 5, 3, 2, 2), (6, 4, 4, 3, 1), (5, 4, 4, 4, 1), (7, 3, 3, 3, 2), (5, 5, 3, 3, 2)]
VEC = {}
for nm in ('666', '1044', '864'):
    try:
        for l in open('exh15-%s.out' % nm):
            mm = re.search(r'\(\((\d+, \d+, \d+, \d+, \d+)\), \((\d+, \d+, \d+, \d+, \d+)\), \((\d+, \d+, \d+, \d+, \d+)\),', l)
            if mm: VEC.setdefault(nm, []).append(tuple(tuple(int(a) for a in g.split(', ')) for g in mm.groups()))
    except FileNotFoundError: pass
pp = [q for p, q in w18lib.lib18.ppfac(m)]
def crt_list(rs, qs):
    v = 0; M = 1
    for r, q in zip(rs, qs):
        while v % q != r % q: v += M
        M *= q
    return v % M
def gen():
    """a multiset on Z_n and a word for its kind"""
    u = rng.random()
    if mode == 'tree' or (mode == 'mix' and u < 0.35):
        sp = HOT[int(rng.integers(len(HOT)))] if rng.random() < 0.6 else SPLITS[int(rng.integers(len(SPLITS)))]
        r3 = tree(18, 0, first=sp); kind = 'tree'
    else:
        k = int(rng.integers(5))
        r3 = [c % Q3 for c in NAMED[k]] if k < 4 else [c % 27 + 27 * int(rng.integers(3)) * 0 for c in R8]
        kind = 'named3-%d' % k
    # residues modulo the prime powers of m
    res = {}
    for q in pp:
        if q % 5 == 0:
            v = rng.random(); sizes = None
            if mode == 'four': sizes = (6, 4, 4, 4, 0)
            elif mode == 'vec' or v < 0.3:
                # vectors of a multiset of Z_15 from exh15 (if the first split has three classes of the right sizes)
                cl = {}
                for i, r in enumerate(r3): cl.setdefault(r % 3, []).append(i)
                key = ''.join(str(len(c)) for c in sorted(cl.values(), key=lambda c: -len(c)))
                if key in VEC:
                    ks = VEC[key][int(rng.integers(len(VEC[key])))]; perm = [int(x) for x in rng.permutation(5)]
                    r5 = [None] * 18
                    groups = sorted(cl.values(), key=lambda c: -len(c))
                    same = [g for g in groups]
                    if key == '666': order = [int(x) for x in rng.permutation(3)]
                    elif key == '1044': order = [0] + [1 + int(x) for x in rng.permutation(2)]
                    else: order = [0, 1, 2]
                    for kk, gi in zip(ks, order):
                        g = [int(x) for x in rng.permutation(groups[gi])] if rng.random() < 0.5 else list(groups[gi])
                        pos = 0
                        for t in range(5):
                            for _ in range(kk[t]): r5[g[pos]] = perm[t]; pos += 1
                    kind += '+vec'
                else: sizes = LIST5[int(rng.integers(len(LIST5)))]
            elif v < 0.8: sizes = LIST5[int(rng.integers(len(LIST5)))]
            if sizes is not None:
                lab = []
                for t, sz in enumerate(sizes): lab += [t] * sz
                if rng.random() < 0.6:      # keep equal elements of the 3-tree together where the sizes allow
                    order = sorted(range(18), key=lambda i: (r3[i], rng.random()))
                    r5 = [None] * 18
                    labp = [int(x) for x in rng.permutation(5)]; lab = sorted(lab, key=lambda t: labp[t])
                    start = int(rng.integers(18))
                    for j, i in enumerate(order): r5[i] = lab[(j + start) % 18]
                else:
                    lab = [lab[int(x)] for x in rng.permutation(18)]; r5 = lab
                kind += '+5:' + ''.join(str(s) for s in sizes)
            elif 'vec' not in kind:
                pool = [int(x) for x in rng.integers(0, 5, size=int(rng.integers(2, 6)))]
                r5 = [pool[int(rng.integers(len(pool)))] for _ in range(18)]; kind += '+5:pool'
            if q > 5:       # a second level of 5: digits from a pool
                pool = [int(x) for x in rng.integers(0, q // 5, size=int(rng.integers(1, 6)))]
                same3 = rng.random() < 0.5
                dig = {}
                r5 = [r5[i] + 5 * (dig.setdefault((r3[i], r5[i]), pool[int(rng.integers(len(pool)))]) if same3 else pool[int(rng.integers(len(pool)))]) for i in range(18)]
            res[q] = r5
        else:
            pool = [int(x) for x in rng.integers(0, q, size=int(rng.integers(1, 8)))]
            same3 = rng.random() < 0.6; dig = {}
            res[q] = [dig.setdefault(r3[i], pool[int(rng.integers(len(pool)))]) if same3 else pool[int(rng.integers(len(pool)))] for i in range(18)]
    C = [crt_list([r3[i]] + [res[q][i] for q in pp], [Q3] + pp) for i in range(18)]
    return C, kind
stats = Counter(); best = {}; bests = {}; t0 = time.time(); nms = 0; applied = Counter(); zn = [0, None]; hbest = {}; nonpure = [0, None]
HEAVY = {(4, 4, 4, 4, 2): 8440, (6, 4, 4, 2, 2): 8464, (6, 6, 2, 2, 2): 8468, (8, 4, 2, 2, 2): 8468, (10, 2, 2, 2, 2): 8468}
def sub(C, idx): return [C[i] for i in idx]
def check(C, kind):
    global nms
    r = analyse(C, n, want_masks=True); sp = r['split']; nms += 1
    stats[sp] += 1
    assert r['Z'] <= TABLE[sp], ('Theorem 8', C, n, r['Z'])
    if r['Z'] > best.get(sp, (-1,))[0]: best[sp] = (r['Z'], sorted(C), kind)
    cls = r['masks']['cls']
    if r['Z&Np'] > zn[0]: zn[0] = r['Z&Np']; zn[1] = (sorted(C), sp, r['Z'], r['Np'], r['Bad-F0-Np'])
    if r['Z&Np'] > 0: applied["Z(C) holds signings of N'(C)"] += 1
    c5 = Counter(c % 5 for c in C); s5 = tuple(sorted(c5.values(), reverse=True))
    if s5 in HEAVY:
        applied['Proposition 12, sizes ' + ''.join(str(a) for a in s5)] += 1
        assert r['Z'] <= HEAVY[s5], ('Proposition 12', C, n, r['Z'])
        if r['Z'] > hbest.get(s5, 0): hbest[s5] = r['Z']
    if len(sp) == 3 and all(x % 2 == 0 for x in sp) and sp in ((6, 6, 6), (14, 2, 2), (10, 4, 4), (8, 6, 4)):
        X, Y, Zc = cls
        un = [nprime(sub(C, a + b), n) for a, b in ((Y, Zc), (X, Zc), (X, Y))]     # n_X, n_Y, n_Z with their 5-free flags
        nX, nY, nZ = [u[0] for u in un]; free = all(u[1] for u in un)
        s = r['s']
        if s > bests.get(sp, (-1,))[0]: bests[sp] = (s, sorted(C), kind, (nX, nY, nZ))
        if free:
            applied['Theorem 9 (all unions 5-free)'] += 1
            assert r['Z'] <= 8432, ('Theorem 9', C, n, r['Z'])
        if len(c5) == 4 and sorted(c5.values()) == [4, 4, 4, 6]:
            applied['Theorem 11 (four classes (6,4,4,4) modulo 5)'] += 1
            assert free and r['Z'] <= 8432, ('Theorem 11', C, n, r['Z'], un)
        if sp == (6, 6, 6):
            assert r['ZIII'] <= 1248 and 2 * s <= nX * nY + nX * nZ + nY * nZ and s <= 36, ('Proposition 7', C, n)
            if nX == nY == nZ == 8:
                applied['(6,6,6) with n = (8,8,8)'] += 1
                assert s <= 36, ('Proposition 7 (b)', C, n, s)
            if all(u[2] for u in un):
                if s > 0: applied["(6,6,6), Proposition 7 (d): no union has a signing of N' with a sum other than +-10, and s_C > 0"] += 1
                assert r["S'"] <= 36, ('Proposition 7 (d)', C, n, r["S'"])
            elif s > 0: applied["(6,6,6) with s_C > 0 and a union that has a signing of N' with a sum other than +-10"] += 1
            if not all(u[2] for u in un) and s > nonpure[0]: nonpure[0] = s; nonpure[1] = (sorted(C), (nX, nY, nZ))
            k7 = sum(1 for u in un if not u[2])
            if k7: applied["(6,6,6) with %d unions that have a signing of N' with a sum other than +-10" % k7] += 1
            assert r["S'"] <= (36, 32, 26, 36)[k7], ('Proposition 7 (e), (f)', C, n, r["S'"], k7)
            if k7 == 3 and s > 0: applied["(6,6,6) with three such unions and s_C > 0"] += 1
        elif sp == (8, 6, 4):
            assert r['ZIII'] <= 1248 and 2 * s <= nY * nZ + nX * nZ + nX * nY and s <= 164, ('Proposition 6', C, n)
            if nX == 0: assert s <= 128, ('Proposition 6, 128', C, n, s)
            else: applied['(8,6,4) with n_X not 0'] += 1
        elif sp == (10, 4, 4):
            r10 = analyse(sub(C, X), n)
            assert r10['Z'] <= 38 and r['ZIII'] <= 36 * r10['Z'] and s <= 130, ('Proposition 5', C, n, s, r10['Z'], r['ZIII'])
            if s > 104: applied['(10,4,4) with s_C > 104'] += 1
        elif sp == (14, 2, 2):
            r14 = analyse(sub(C, X), n)
            assert s <= min(nY, nZ) and r['ZIII'] <= 4 * r14['Z'], ('Proposition 4', C, n, s, nY, nZ, r['ZIII'], r14['Z'])
            if r14['split'] == (10, 2, 2):
                c14 = sub(C, X); j, cl14 = w18lib.split3(c14, n)
                mq = min(nprime(sub(c14, cl14[0] + cl14[1]), n)[0], nprime(sub(c14, cl14[0] + cl14[2]), n)[0])
                assert r14['Z'] <= 572 + mq, ('Lemma 3', C, n)
                if mq > 0: applied['(14,2,2) with m_Q > 0'] += 1
                if mq > 0 and s > 0: applied['(14,2,2) with m_Q > 0 and s_C > 0'] += 1
            else: assert r14['Z'] <= 570, ('Lemma 3', C, n)
            assert r['Z'] <= 8430
for C in NAMED: check(C if n % 2835 == 0 else [c % n for c in C], 'named') if n % 2835 == 0 else None
while time.time() - t0 < secs:
    C, kind = gen(); check(C, kind)
print('modulus', n, 'mode', mode, 'seed', seed, ': multisets counted', nms, '; no assertion failed; seconds %.0f' % (time.time() - t0))
print('by first split (multisets; largest |Z| met; bound):')
for sp in sorted(stats, key=lambda s: -best[s][0]): print('  ', sp, stats[sp], best[sp][0], TABLE[sp])
print('largest s_C met:')
for sp in bests: print('  ', sp, bests[sp][0], 'n_X, n_Y, n_Z =', bests[sp][3], bests[sp][2], bests[sp][1])
print('largest |Z| met, with the multiset:')
for sp in sorted(best, key=lambda s: -best[s][0])[:6]: print('  ', sp, best[sp])
print('how often the conditional statements applied:', dict(applied))
print("largest |Z(C) and N'(C)| met:", zn[0], zn[1])
print('Proposition 12, largest |Z| met by the sizes modulo 5:', hbest)
print("(6,6,6): largest s_C met with a union that has a signing of N' with a sum other than +-10:", nonpure[0], nonpure[1])
