"""R1266: Lemma F12 TERM BY TERM against exact counts.  usage: t_f12.py MODE n COUNT SEED   (MODE: tree, treeodd, named)
For X (twelve), Y, Z (six each) on Z_n: the sets T_A, T_B, T_C of the lemma exactly, from the definition, and the three
bounds of the lemma computed from the multisets' own data (alpha(v), O*(X) with mu, n', the split levels, the levels v_Y,
v_Z of O(Y), O(Z)).  ASSERTS: every signing of O(Y) (of O(Z)) is bad at one level only, the same for all of them, at least
the split level (Fact K (i)); |T_A|, |T_B|, |T_C| at most their bounds."""
import sys, random
import numpy as np
import lib1266 as L
mode, n, cnt, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
rng = random.Random(seed)
K = L.v3(n); m3 = 3 ** K; me = n // m3
D = L.divisors(n); idx = {d: t for t, d in enumerate(D)}
PAIRS = [(t, idx[L.e_of(d)]) for t, d in enumerate(D) if d % 3 == 0]
LEV = {}; M0 = 0
for t, d in enumerate(D):
    v = L.v3(d)
    if v == 0: M0 |= 1 << t
    else: LEV[v] = LEV.get(v, 0) | (1 << t)
_ok = {}
def ok(w):
    r = _ok.get(w)
    if r is None:
        r = any((w >> t) & 1 and not (w >> te) & 1 for t, te in PAIRS); _ok[w] = r
    return r
S12 = L.sums(12); S6 = L.sums(6); INF = 99
def groups(a, s):
    key = a * 2 + (s == 0)
    u, c = np.unique(key, return_counts=True)
    return [(int(k) >> 1, bool(int(k) & 1), int(q)) for k, q in zip(u, c) if (int(k) >> 1)]
def six(B):
    Dd, a = L.sig(B, n); j, sp = L.split(B, n); j = INF if j is None else j
    O = np.flatnonzero((a != 0) & (S6 != 0))
    vK = None
    if len(O):
        levs = set()
        for i in O:
            assert not (int(a[i]) & M0), (B, 'O bad at a divisor prime to 3')
            lv = [v for v in LEV if int(a[i]) & LEV[v]]
            assert len(lv) == 1, (B, lv); levs.add(lv[0])
        assert len(levs) == 1 and len(O) <= 2, (B, levs, len(O)); vK = levs.pop(); assert vK >= j, (B, vK, j)
    return a, j, vK
def qb(K, v): return 8 if (K[2] is not None and v >= K[1]) else 20
def gen(m, pool, pairs):
    if pairs and rng.random() < 0.5:
        t = L.tree(rng, m // 2, K, stay=rng.choice([0.2, 0.4, 0.6])); out = []
        for r in t:
            x = L.crt(r, rng.choice(pool), m3, me); out += [x, x]
        return out
    t = L.tree(rng, m, K, stay=rng.choice([0.1, 0.3, 0.5]), pairs=pairs)
    return [L.crt(r, rng.choice(pool), m3, me) for r in t]
def lift(B): return [L.crt(b % m3, 0, m3, me) for b in B]
def lift5(B, R): return [L.crt(b % m3, r % me, m3, me) for b, r in zip(B, R)]
NAMED = [([0, 0, 27, 27, 1, 1, 28, 28, 2, 2, 29, 29], None, [0, 0, 3, 3, 6, 6], [0, 0, 9, 9, 18, 18]),
         ([0, 0, 0, 0, 3, 3, 6, 6, 1, 1, 2, 2], None, [0, 0, 27, 27, 54, 54], [0, 0, 81, 81, 162, 162]),
         ([0, 0, 3, 3, 6, 6, 1, 1, 1, 1, 2, 2], None, [0, 0, 27, 27, 54, 54], [0, 0, 81, 81, 162, 162]),
         ([0, 0, 0, 0, 81, 81, 162, 162, 27, 27, 54, 54], [0, 0, 0, 0, 1, 1, 2, 2, 3, 3, 4, 4], [0, 0, 1, 1, 2, 2], [0, 0, 3, 3, 6, 6]),
         ([0, 0, 0, 0, 81, 81, 162, 162, 27, 27, 54, 54], [0, 0, 0, 0, 1, 1, 2, 2, 3, 3, 4, 4], [0, 0, 1, 1, 2, 2], [0, 0, 81, 81, 162, 162]),
         ([0, 0, 0, 0, 27, 27, 27, 27, 54, 54, 54, 54], [0, 0, 0, 0, 1, 1, 2, 2, 3, 3, 4, 4], [0, 0, 1, 1, 2, 2], [0, 0, 3, 3, 6, 6])]
st = dict(N=0, eqA=0, eqB=0, eqC=0, nzA=0, nzB=0, nzC=0, npr=0, maxT=0, low=0)
def one(X, Y, Z):
    Dd, aX = L.sig(X, n); jX, sp = L.split(X, n); jX = INF if jX is None else jX
    aY, jY, vY = six(Y); aZ, jZ, vZ = six(Z)
    KY = (aY, jY, vY); KZ = (aZ, jZ, vZ)
    alpha = {v: int(((aX & LEV[v]) != 0).sum()) for v in LEV}
    npr = int((((aX & M0) != 0) & (S12 != 0)).sum())
    mu = np.full(1 << 12, INF, dtype=np.int64)
    for v in sorted(LEV, reverse=True):
        if v >= jX: mu[(aX & LEV[v]) != 0] = v
    ost = (mu < INF) & (S12 != 0)
    # exact T_A, T_B, T_C
    gx, gy, gz = groups(aX, S12), groups(aY, S6), groups(aZ, S6); tA = tB = tC = 0
    for ay, zy, cy in gy:
        for az, zz, cz in gz:
            w = ay & az
            if not w: continue
            for ax, zx, cx in gx:
                if zx and zy and zz: continue
                if ok(ax & w):
                    if not zy: tA += cx * cy * cz
                    elif not zz: tB += cx * cy * cz
                    else: tC += cx * cy * cz
    bA = 0 if vY is None else 2 * alpha[vY] * (qb(KZ, vY) + (2 if (vZ is not None and vY == vZ) else 0))
    bB = 0 if vZ is None else 2 * alpha[vZ] * qb(KY, vZ)
    bC = int(sum(qb(KY, int(m)) * qb(KZ, int(m)) for m in mu[ost]))
    lowY = vY is not None and vY < jX; lowZ = vZ is not None and vZ < jX
    if lowY: bC += npr * 8 * qb(KZ, vY)
    if lowZ: bC += npr * 8 * qb(KY, vZ)
    assert tA <= bA and tB <= bB and tC <= bC, (X, Y, Z, tA, bA, tB, bB, tC, bC)
    assert tA + tB + tC <= 64096
    st['N'] += 1; st['nzA'] += tA > 0; st['nzB'] += tB > 0; st['nzC'] += tC > 0
    st['eqA'] += (tA == bA and tA > 0); st['eqB'] += (tB == bB and tB > 0); st['eqC'] += (tC == bC and tC > 0)
    st['npr'] += (npr > 0 and (lowY or lowZ)); st['maxT'] = max(st['maxT'], tA + tB + tC); st['low'] += (lowY or lowZ)
print("Lemma F12 term by term, mode %s, Z_%d, seed %d" % (mode, n, seed))
if mode == 'named':
    for X, R, Y, Z in NAMED:
        if R is not None and (me % 5 or K < 5): continue
        if max(X + Y + Z) >= m3: continue
        one(lift5(X, R) if R is not None else lift(X), lift(Y), lift(Z))
else:
    for it in range(cnt):
        pool = [rng.randrange(me) for _ in range(rng.choice([1, 2, 3, 5]))] if me > 1 else [0]
        one(gen(12, pool, mode == 'tree'), gen(6, pool, True), gen(6, pool, True))
print("   %d triples: |T_A|, |T_B|, |T_C| each at most its bound of Lemma F12: ASSERTED for each (and Fact K (i) for Y and Z)" % st['N'])
print("   triples with T_A, T_B, T_C not empty: %d, %d, %d; with equality in the bound (set not empty): %d, %d, %d; with a level v_Y or v_Z below j_X: %d, of them with N'(X) not empty: %d; largest |TT| = %d" % (st['nzA'], st['nzB'], st['nzC'], st['eqA'], st['eqB'], st['eqC'], st['low'], st['npr'], st['maxT']))
