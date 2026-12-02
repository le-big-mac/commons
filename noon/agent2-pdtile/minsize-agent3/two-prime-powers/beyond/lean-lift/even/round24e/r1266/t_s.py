"""R1266: Lemma S1266 and Theorem R1266 against exact counts on multisets of twelve PAIRS with first split (12,6,6).
usage: t_s.py MODE n COUNT SEED
Exact sets of bad signings by divisor: lib24.bad_sets of the first plan (round24/plan/lib24.py: the integer forms of
exactn.py, evaluated on the 3^12 rows of pair sums; exact; not mine).  From them, by the definitions: E, S' = S_X u S_Y u
S_Z u D, III deg = III minus (F_0 u N'(B)), N'(B), n_XY = |N'(X u Y)|, n_XZ; the structure of 5; FF counted on the rows
and by the formula of ff1266.py.
ASSERTS for each multiset: the cover as an equality of sets (Bad minus F_0 = E u S' u III deg u N'(B); the pieces need
not be disjoint: the overlaps of E with III deg and with N'(B) are counted and printed.  Until the first reports this
head and the program asserted that E is disjoint from the three other pieces, which is false on a modulus with 9);
|E| = 392480; Lemma S1266 (a) (three inequalities), (b) (a union that is
not large has at most 456; then |S'| <= 13120), (c) (both large: B one full group; |S_X| <= FF + 20 (x_XY + x_XZ);
N'(A) outside 'five equal sums' at most x_A; n_A at most its list's number; the bound of ff1266.py for |S'| + |N'(B)|);
|S'| <= 13120; |III deg| <= 64096; N24's number for the list; the total at most 500624.
MODE: all5 (n = 15: every distribution of the twelve pairs over the five classes modulo 5, up to the order of the classes and
the exchange of Y and Z; COUNT = 0: all, else every COUNT-th), rand (residues modulo n/3 from structured choices)."""
import sys, random, itertools
from math import comb
import numpy as np
sys.path.insert(0, '/home/agent3/lean/lift-check/even/round24/plan')
import lib24
import lib1266 as L
mode, n, cnt, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
rng = random.Random(seed)
LARGE = {(4, 4, 4, 4, 2): (544, 32), (6, 4, 4, 2, 2): (512, 32), (6, 6, 2, 2, 2): (482, 32), (8, 4, 2, 2, 2): (480, 32), (10, 2, 2, 2, 2): (484, 64)}
NB = {(6, 6, 4, 4, 4): 30928, (8, 4, 4, 4, 4): 30784, (10, 4, 4, 4, 2): 29800, (6, 6, 6, 4, 2): 29056, (8, 6, 4, 4, 2): 28936,
      (12, 4, 4, 2, 2): 28552, (10, 6, 4, 2, 2): 28216, (14, 4, 2, 2, 2): 27616, (16, 2, 2, 2, 2): 26984, (8, 6, 6, 2, 2): 27256,
      (8, 8, 4, 2, 2): 27144, (12, 6, 2, 2, 2): 27096, (10, 8, 2, 2, 2): 26696}
def p(k, s):
    if (k + s) % 2 or abs(s) > k: return 0
    return comb(k, (k + s) // 2)
def group5(A):
    """(i, dict residue -> number of elements) if the multiset A lies in one class modulo 5^(i-1) and meets FIVE classes modulo 5^i; else None"""
    i = 1
    while n % 5 ** i == 0:
        cls = {}
        for x in A: cls[x % 5 ** i] = cls.get(x % 5 ** i, 0) + 1
        if len(cls) > 1: return (i, cls) if len(cls) == 5 else None
        i += 1
    return None
T12, w12 = lib24.rows_w(12)
DS = L.divisors(n); DS0 = [d for d in DS if d % 3]
def npr_of(pairs):
    """|N'| of the multiset of these pairs, and the boolean set of its rows, with the weights"""
    K = len(pairs); T, w = lib24.rows_w(K); sets = lib24.bad_sets(pairs, n, DS0)
    a = np.zeros(3 ** K, dtype=bool)
    for d in DS0: a |= sets[d]
    a &= ~sets[1]
    return int(w[a].sum()), a, T, w
stats = dict(N=0, large2=0, heavy=0, maxS=0, maxSN=0, maxtot=0, maxIII=0, maxn_notlarge=0, maxSX_out=0, maxx=0, slackS=10 ** 9, D=0)
bylist = {}
def one(PX, PY, PZ, label=None):
    P = PX + PY + PZ; B = [x for x in P for _ in (0, 1)]
    sets = lib24.bad_sets(P, n)
    N = 3 ** 12; F0 = sets[1]
    assert len(set(x % 3 for x in PX)) == 1 and len(set(x % 3 for x in PY)) == 1 and len(set(x % 3 for x in PZ)) == 1
    assert len({PX[0] % 3, PY[0] % 3, PZ[0] % 3}) == 3          # the split level is 1, the classes are X, Y, Z
    Np = np.zeros(N, dtype=bool); II = np.zeros(N, dtype=bool); III = np.zeros(N, dtype=bool); bad = np.zeros(N, dtype=bool)
    for d in DS:
        s = sets[d]; bad |= s
        if d % 3: Np |= s
        elif L.v3(d) == 1: II |= s
        else: III |= s
    Np &= ~F0
    sX = 2 * T12[:, 0:6].astype(np.int16).sum(axis=1); sY = 2 * T12[:, 6:9].astype(np.int16).sum(axis=1); sZ = 2 * T12[:, 9:12].astype(np.int16).sum(axis=1)
    c = lambda a: int(w12[a].sum())
    eq = (sX == sY) & (sY == sZ)
    E = II & ~F0 & eq; Sp = II & ~F0 & ~eq
    SX = Sp & (sY == sZ); SY = Sp & (sX == sZ); SZ = Sp & (sX == sY); Dd = Sp & ~(sY == sZ) & ~(sX == sZ) & ~(sX == sY)
    IIIo = III & ~F0 & ~Np
    assert c(E) == 392480, c(E)
    assert not ((bad & ~F0) ^ (E | Sp | IIIo | Np)).any()          # the cover, as an equality of sets (E lies in II, so in Bad)
    stats["overIII"] = max(stats.get("overIII", 0), c(E & IIIo)); stats["overN"] = max(stats.get("overN", 0), c(E & Np)); stats["overSN"] = max(stats.get("overSN", 0), c(Sp & Np))          # E may meet III deg and N': the cover is a union, not a partition
    nS, nN, nIII = c(Sp), c(Np), c(IIIo)
    nXY, aXY, TXY, wXY = npr_of(PX + PY); nXZ, aXZ, TXZ, wXZ = npr_of(PX + PZ)
    # (a)
    assert c(SX) <= 20 * min(nXY, nXZ), (P, c(SX), nXY, nXZ)
    assert c(SY | Dd) <= 4 * nXY and c(SZ | Dd) <= 4 * nXZ, (P,)
    assert nS <= 13120 and nIII <= 64096, (P, nS, nIII)
    gB = group5(B); gXY = group5([x for x in PX + PY for _ in (0, 1)]); gXZ = group5([x for x in PX + PZ for _ in (0, 1)])
    key = lambda g: tuple(sorted(g[1].values(), reverse=True))
    lXY = gXY is not None and key(gXY) in LARGE; lXZ = gXZ is not None and key(gXZ) in LARGE
    s = key(gB) if gB is not None else None
    heavy = s in NB
    nb = NB[s] if heavy else 17440
    assert nN <= nb, (P, nN, nb)
    if not lXY: assert nXY <= 456, (P, nXY); stats['maxn_notlarge'] = max(stats['maxn_notlarge'], nXY)
    if not lXZ: assert nXZ <= 456, (P, nXZ); stats['maxn_notlarge'] = max(stats['maxn_notlarge'], nXZ)
    if lXY and lXZ:
        stats['large2'] += 1
        assert gB is not None and gXY[0] == gXZ[0] == gB[0]
        i = gB[0]; res = sorted(gB[1])
        kX = [sum(2 for x in PX if x % 5 ** i == r) for r in res]; kY = [sum(2 for x in PY if x % 5 ** i == r) for r in res]; kZ = [sum(2 for x in PZ if x % 5 ** i == r) for r in res]
        ff = 0
        for u in (1, -1):
            t = 1
            for q in range(5): t *= sum(p(kX[q], v) * p(kY[q], v - 2 * u) * p(kZ[q], v - 2 * u) for v in range(-kX[q], kX[q] + 1))
            ff += t
        # FF on the rows: (e|X, -e|Y) and (e|X, -e|Z) have five equal class sums +-2
        okf = np.ones(N, dtype=bool); d0 = None; d1 = None
        for r in res:
            cx = 2 * T12[:, [j for j in range(0, 6) if P[j] % 5 ** i == r]].astype(np.int16).sum(axis=1)
            cy = 2 * T12[:, [j for j in range(6, 9) if P[j] % 5 ** i == r]].astype(np.int16).sum(axis=1)
            cz = 2 * T12[:, [j for j in range(9, 12) if P[j] % 5 ** i == r]].astype(np.int16).sum(axis=1)
            a0 = cx - cy; a1 = cx - cz
            if d0 is None: d0, d1 = a0, a1; okf &= (np.abs(a0) == 2) & (np.abs(a1) == 2)
            else: okf &= (a0 == d0) & (a1 == d1)
        assert c(okf) == ff, (P, c(okf), ff)
        xXY, xXZ = LARGE[key(gXY)][1], LARGE[key(gXZ)][1]
        assert c(SX & ~okf) <= 20 * (xXY + xXZ) and c(SX) <= ff + 20 * (xXY + xXZ), (P, c(SX), ff)
        stats['maxSX_out'] = max(stats['maxSX_out'], c(SX & ~okf))
        assert nXY <= LARGE[key(gXY)][0] and nXZ <= LARGE[key(gXZ)][0], (P, nXY, nXZ)
        # N'(A) outside 'five equal sums' for the two unions
        for PA, aA, TA, wA, xA in ((PX + PY, aXY, TXY, wXY, xXY), (PX + PZ, aXZ, TXZ, wXZ, xXZ)):
            pure = np.ones(len(aA), dtype=bool); d0 = None
            for r in res:
                cs = 2 * TA[:, [j for j in range(len(PA)) if PA[j] % 5 ** i == r]].astype(np.int16).sum(axis=1)
                if d0 is None: d0 = cs; pure &= (cs != 0)
                else: pure &= (cs == d0)
            out = int(wA[aA & ~pure].sum()); assert out <= xA, (P, out, xA); stats['maxx'] = max(stats['maxx'], out)
        bound = ff + 20 * (xXY + xXZ) + 4 * (LARGE[key(gXY)][0] + LARGE[key(gXZ)][0])
        assert nS <= bound and nS + nN <= bound + nb <= 45378, (P, nS, nN, bound)
        stats['slackS'] = min(stats['slackS'], bound - nS)
    else:
        assert nS + nN <= 13120 + nb
    tot = c(E | Sp | IIIo | Np)
    assert tot <= 500624, (P, tot)
    stats['N'] += 1; stats['heavy'] += heavy; stats['D'] = max(stats['D'], c(Dd))
    stats['maxS'] = max(stats['maxS'], nS); stats['maxSN'] = max(stats['maxSN'], nS + nN); stats['maxtot'] = max(stats['maxtot'], tot); stats['maxIII'] = max(stats['maxIII'], nIII)
    b = bylist.setdefault((s if heavy else 'not heavy', lXY and lXZ), [0, 0, 0, 0]); b[0] += 1; b[1] = max(b[1], nS); b[2] = max(b[2], nS + nN); b[3] = max(b[3], nN)
    if label: print("   %s: |S'| = %d (S_X %d, S_Y %d, S_Z %d, D %d), |N'(B)| = %d, |III deg| = %d, n_XY = %d, n_XZ = %d, both large: %s, list %s, outside F_0: %d" % (label, nS, c(SX), c(SY), c(SZ), c(Dd), nN, nIII, nXY, nXZ, lXY and lXZ, s, tot), flush=True)
    return nS, nN, nIII, tot
def comps(total, k=5):
    if k == 1:
        yield (total,); return
    for a in range(total + 1):
        for r in comps(total - a, k - 1): yield (a,) + r
m3 = 3 ** L.v3(n); me = n // m3
def place(kv, r3):
    """pairs with residue r3 modulo 3 and the residues c modulo 5 (kv[c] pairs in the class c)"""
    out = []
    for cc, k in enumerate(kv): out += [L.crt(r3, cc, 3, 5)] * k
    return out
print("Lemma S1266 / Theorem R1266, mode %s, Z_%d, seed %d" % (mode, n, seed))
if mode == 'all5':
    assert n == 15
    seen = set(); todo = []
    for kX in comps(6):
        for kY in comps(3):
            for kZ in comps(3):
                c1 = tuple(sorted(zip(kX, kY, kZ))); c2 = tuple(sorted(zip(kX, kZ, kY))); best = min(c1, c2)
                if best not in seen:
                    seen.add(best); todo.append(tuple(tuple(col[t] for col in best) for t in range(3)))
    if cnt < 0:          # only the distributions in which B meets all five classes (the heavy lists), every (-COUNT)-th
        todo = [t for t in todo if all(a + b + c > 0 for a, b, c in zip(*t))]; cnt = -cnt
    print("   distributions up to the order of the classes and the exchange of Y and Z: %d" % len(todo))
    for q, (kX, kY, kZ) in enumerate(todo):
        if cnt and q % cnt != seed % cnt: continue
        one(place(kX, 0), place(kY, 1), place(kZ, 2))
elif mode == 'file':
    for line in open(sys.argv[5]):
        if not line.strip() or line.startswith('#'): continue
        label, lst = line.rsplit('|', 1); P = [int(x) % n for x in lst.split(',')]
        assert len(P) == 12
        cls = {}
        for x in P: cls.setdefault(x % 3, []).append(x)
        parts = sorted(cls.values(), key=lambda v: -len(v)); assert [len(v) for v in parts] == [6, 3, 3], [len(v) for v in parts]
        one(parts[0], parts[1], parts[2], label.strip())
elif mode == 'rand':
    for it in range(cnt):
        # residues modulo n/3: every prime power factor apart; pools make coincidences
        def resid(k):
            out = [0] * k
            f = L.exactn.factor(me); M = 1; cur = [0] * k
            for q, ex in f.items():
                for lev in range(1, ex + 1):
                    style = rng.random()
                    pool = list(range(q)) if style < 0.6 else rng.sample(range(q), rng.choice([1, 2, 3]))
                    dig = [rng.choice(pool) for _ in range(k)]
                    for t in range(k): cur[t] = cur[t] + dig[t] * M * q ** (lev - 1)
                M *= q ** ex
            return cur
        r = resid(12)
        if rng.random() < 0.7:
            # force a heavy list at 5: the pairs spread over the five classes with sizes of a random heavy list
            s = rng.choice(list(NB)); order = list(range(12)); rng.shuffle(order); cl = []
            perm = list(range(5)); rng.shuffle(perm)
            for q, sz in zip(perm, s): cl += [q] * (sz // 2)
            for t, q in zip(order, cl): r[t] = r[t] - (r[t] % 5) + q
        # modulo the power of 3: X = 0, Y = 1, Z = 2 modulo 3; above that tree-shaped (when 9 divides n)
        K3 = L.v3(n)
        if K3 > 1:
            st = rng.choice([0.2, 0.5, 0.8])
            r3 = [3 * t for t in L.tree(rng, 6, K3 - 1, stay=st)] + [3 * t + 1 for t in L.tree(rng, 3, K3 - 1, stay=st)] + [3 * t + 2 for t in L.tree(rng, 3, K3 - 1, stay=st)]
        else: r3 = [0] * 6 + [1] * 3 + [2] * 3
        P = [L.crt(a, x, m3, me) for a, x in zip(r3, r)]
        assert all(pp % me == x % me and pp % m3 == a for pp, x, a in zip(P, r, r3))
        one(P[0:6], P[6:9], P[9:12])
print("   %d multisets (heavy: %d; both unions large: %d): every clause ASSERTED for each" % (stats['N'], stats['heavy'], stats['large2']))
print("   largest |S'| = %d; largest |S'| + |N'(B)| = %d; largest |III deg| = %d; largest number outside F_0 = %d; largest |D| = %d; most signings of E that lie also in III deg: %d, in N'(B): %d; most signings of S' that lie also in N'(B): %d" % (stats['maxS'], stats['maxSN'], stats['maxIII'], stats['maxtot'], stats['D'], stats.get('overIII', 0), stats.get('overN', 0), stats.get('overSN', 0)))
print("   largest |N'| of a union that is not large: %d; with both large: most signings of S_X outside FF: %d, most signings of N'(union) outside 'five equal sums': %d, least (bound of (c) for |S'|) - |S'|: %s" % (stats['maxn_notlarge'], stats['maxSX_out'], stats['maxx'], stats['slackS'] if stats['large2'] else '-'))
print("   by list of B at 5 and 'both unions large': multisets, largest |S'|, largest |S'| + |N'(B)|, largest |N'(B)|")
for k in sorted(bylist, key=lambda k: -bylist[k][2]): print("      %-22s %-5s %5d  %6d  %6d  %6d" % (k[0], k[1], bylist[k][0], bylist[k][1], bylist[k][2], bylist[k][3]))
