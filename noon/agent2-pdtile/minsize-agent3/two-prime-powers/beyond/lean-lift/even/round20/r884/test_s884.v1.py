"""R884: tests of Lemma Q (S' under (4,4,4,4,4)), Lemma G884 (S' in general) and of the sum |S'| + |N'|, by exact counts over
all 2^20 signings (fast20.bad_sets), on moduli 3m, m prime to 3 (III is empty there; S', N' depend only on B modulo 3^j0 m).
usage: test_s884.py SEED SECONDS [FAMILY ...]
Elements 0..7 are X (0 mod 3), 8..15 are Y (1 mod 3), 16..19 are Z (2 mod 3).  For a signing: sX, sY, sZ the class sums.
S' = bad at some d with 3 || d, outside F_0, the three sums not all equal; S_X = S' with sY = sZ != sX; S_Y alike; S_Z = S' with
sX = sY != sZ; S_all = all three differ.  N' = outside F_0, bad at some e > 1 prime to 3.
ASSERTED for every multiset: |S'| <= 800; |S_Z| + |S_all| <= 32; |S'| + |N'| <= 2876; |N'| <= 2178.
ASSERTED if B is one full group (4,4,4,4,4) at a level i of 5 (kX, kY, kZ the numbers of elements of X, Y, Z in the five classes):
  |S'| <= 72; |S_X| <= 32, and S_X nonempty only if kY is (0,2,2,2,2) and kZ is (0,0,0,2,2) in some orders; |S_Y| alike;
  |S_Z| <= 8 and S_Z nonempty only if kX and kY are (0,2,2,2,2) in some orders; S_all empty; |S'| + |N'| <= 2250;
  every signing of S' is bad at some d with 3 * 5^i || d (and at no d with 3 || d and another power of 5).
ASSERTED if X u Y is one full group (4,4,4,2,2), (6,4,2,2,2) or (8,2,2,2,2) at a level of 5: |S'| <= 736."""
import sys, time, random
import numpy as np
import fast20, lib20
seed, secs = int(sys.argv[1]), float(sys.argv[2]); FAMS = sys.argv[3:] or ['q444', 'three', 'rand', 'n7', 'climb']
rng = random.Random(seed)
XI, YI, ZI = list(range(8)), list(range(8, 16)), list(range(16, 20)); R3 = [0] * 8 + [1] * 8 + [2] * 4
A = fast20.signsf(20); sX = A[:, XI].sum(axis=1); sY = A[:, YI].sum(axis=1); sZ = A[:, ZI].sum(axis=1)
def crt(res):
    x, M = 0, 1
    for q, r in res:
        t = ((r - x) * pow(M, -1, q)) % q; x += M * t; M *= q
    return x % M
def level5(idx, B, n):
    """the first level i of 5 at which the elements idx of B meet more than one class; (i, {residue mod 5^i: [indices]}) or None"""
    i = 1
    while n % 5 ** i == 0:
        cl = {}
        for t in idx: cl.setdefault(B[t] % 5 ** i, []).append(t)
        if len(cl) > 1: return i, cl
        i += 1
    return None
def v(d, p):
    k = 0
    while d % p == 0: d //= p; k += 1
    return k
c = lambda x: 2 * int(x.sum())
MAXV = {}
def note(key, val, B, n):
    if val > MAXV.get(key, (-1,))[0]: MAXV[key] = (val, n, list(B))
def check(B, n, fam):
    assert n % 3 == 0 and n % 9 != 0 and [b % 3 for b in B] == R3
    bs = fast20.bad_sets(B, n); F0 = bs[1]; N = 1 << 19
    U = lambda ds: (np.any([bs[d] for d in ds], axis=0)) if ds else np.zeros(N, dtype=bool)
    ds = [d for d in bs if d > 1]
    Np = U([d for d in ds if d % 3]) & ~F0; II = U([d for d in ds if d % 3 == 0])
    E = (sX == sY) & (sY == sZ) & (sX != 0); S = II & ~F0 & ~E
    SX = S & (sY == sZ); SY = S & (sX == sZ); SZ = S & (sX == sY); SA = S & ~SX & ~SY & ~SZ
    s, np_ = c(S), c(Np)
    assert s <= 800 and c(SZ) + c(SA) <= 32 and s + np_ <= 2876 and np_ <= 2178, (B, n, s, c(SZ), c(SA), np_)
    note('S (all multisets)', s, B, n); note('S + N (all multisets)', s + np_, B, n); note('S_Z + S_all (all multisets)', c(SZ) + c(SA), B, n)
    note('S in family ' + fam, s, B, n)
    L = level5(range(20), B, n); kind = 'other'
    if L:
        i, cl = L
        sizes = sorted((len(x) for x in cl.values()), reverse=True)
        if sizes == [4, 4, 4, 4, 4]:
            kind = 'q444'
            kX = [sum(1 for t in x if t < 8) for x in cl.values()]; kY = [sum(1 for t in x if 8 <= t < 16) for x in cl.values()]
            kZ = [sum(1 for t in x if t >= 16) for x in cl.values()]
            p2 = lambda k: sorted(k) == [0, 2, 2, 2, 2]; z2 = lambda k: sorted(k) == [0, 0, 0, 2, 2]
            assert s <= 72 and c(SX) <= 32 and c(SY) <= 32 and c(SZ) <= 8 and c(SA) == 0 and s + np_ <= 2250, (B, n, s, c(SX), c(SY), c(SZ), c(SA), np_)
            assert (c(SX) == 0 or (p2(kY) and z2(kZ))) and (c(SY) == 0 or (p2(kX) and z2(kZ))) and (c(SZ) == 0 or (p2(kX) and p2(kY))), (B, n, kX, kY, kZ)
            at_i = U([d for d in ds if d % 3 == 0 and v(d, 5) == i])
            assert not (S & ~at_i).any(), ('level', B, n)
            note('q444: S', s, B, n); note('q444: S_X', c(SX), B, n); note('q444: S_Y', c(SY), B, n); note('q444: S_Z', c(SZ), B, n); note('q444: S + N', s + np_, B, n)
            oth = U([d for d in ds if d % 3 == 0 and v(d, 5) == i and d != 3 * 5 ** i]) & S & ~U([3 * 5 ** i])
            note('q444: S bad at no 3*5^i but at some 3*5^i*e, e > 1', c(oth), B, n)
    Lxy = level5(range(16), B, n)
    if Lxy:
        i, cl = Lxy
        sizes = sorted((len(x) for x in cl.values()), reverse=True)
        if sizes in ([4, 4, 4, 2, 2], [6, 4, 2, 2, 2], [8, 2, 2, 2, 2]):
            assert s <= 736, (B, n, s)
            note('X u Y one full group %s: S' % (tuple(sizes),), s, B, n)
            if kind == 'other': note('X u Y one full group, B not (4,4,4,4,4): S + N', s + np_, B, n)
    if kind == 'other': note('B not (4,4,4,4,4): S', s, B, n); note('B not (4,4,4,4,4): S + N', s + np_, B, n)
    return s, np_
def perm(k): k = list(k); rng.shuffle(k); return k
def lab(k): return [t for t in range(len(k)) for _ in range(k[t])]
S7 = [(4, 4, 4, 2, 2, 2, 2), (6, 4, 2, 2, 2, 2, 2), (8, 2, 2, 2, 2, 2, 2), (20,), (4, 4, 4, 4, 2, 2), (3, 3, 3, 3, 3, 3, 2), (11, 4, 1, 1, 1, 1, 1), (14, 1, 1, 1, 1, 1, 1), (5, 5, 2, 2, 2, 2, 2), (10, 4, 2, 1, 1, 1, 1), (7, 7, 2, 1, 1, 1, 1)]
def res_other(q, l5):
    """residues modulo q (7, 49, 11, 13) for the twenty elements"""
    mode = rng.random()
    if q in (7, 49) and mode < 0.5:
        s7 = rng.choice(S7); r = rng.sample(range(7), len(s7)); l = [r[t] for t in lab(s7)]
        if rng.random() < 0.5: rng.shuffle(l)
        else:   # keep pairs together: shuffle the ten pairs of equal positions (2i, 2i+1) where the residues at 5 agree
            pos = list(range(10)); rng.shuffle(pos); l2 = [0] * 20; ll = sorted(l)
            for a, p in enumerate(pos): l2[2 * p] = ll[2 * a]; l2[2 * p + 1] = ll[2 * a + 1]
            l = l2
        if q == 49: l = [x + 7 * rng.choice((0, 0, 1, 3)) for x in l]
        return l
    if mode < 0.75:   # the residue is a function of the class of 5 and of the 3-class (few values)
        f = {}; return [f.setdefault((l5[t], R3[t] if rng.random() < 0.7 else 0), rng.randrange(q)) for t in range(20)]
    pal = rng.sample(range(q), rng.randint(1, min(q, 7)))
    return [rng.choice(pal) for _ in range(20)]
def build(l5, n, q5):
    qs = [q for p, q in lib20.ppfac(n) if p not in (3, 5)]
    if q5 == 25: l5 = [1 + 5 * x for x in l5]
    ro = {q: res_other(q, l5) for q in qs}
    return [crt([(3, R3[t]), (q5, l5[t])] + [(q, ro[q][t]) for q in qs]) for t in range(20)]
def kvec_assign(kX, kY, kZ):
    l5 = [0] * 20
    for idx, k in ((XI, kX), (YI, kY), (ZI, kZ)):
        l = lab(k)
        if rng.random() < 0.3: rng.shuffle(l)
        for t, r in zip(idx, l): l5[t] = r
    return l5
def rand_k(tot, cap):
    while True:
        k = [0] * 5
        for _ in range(tot):
            t = rng.randrange(5); k[t] += 1
        if all(k[t] <= cap[t] for t in range(5)): return k
MODS = [105, 105, 105, 525, 735, 1155, 1365, 165, 195]
def gen(fam):
    n = rng.choice(MODS); q5 = 25 if n % 25 == 0 else 5
    if fam == 'q444':
        kZ = perm(rng.choice([(4, 0, 0, 0, 0), (3, 1, 0, 0, 0), (2, 2, 0, 0, 0), (2, 1, 1, 0, 0), (1, 1, 1, 1, 0), (2, 2, 0, 0, 0), (2, 2, 0, 0, 0), (1, 1, 1, 1, 0)]))
        cap = [4 - z for z in kZ]; kX = None
        if rng.random() < 0.7:
            for _ in range(20):
                k = perm((0, 2, 2, 2, 2))
                if all(k[t] <= cap[t] for t in range(5)): kX = k; break
        if kX is None: kX = rand_k(8, cap)
        kY = [4 - kZ[t] - kX[t] for t in range(5)]
        if rng.random() < 0.5: kX, kY = kY, kX
        return build(kvec_assign(kX, kY, kZ), n, q5), n
    if fam == 'three':
        pi = perm(rng.choice([(4, 4, 4, 2, 2), (6, 4, 2, 2, 2), (8, 2, 2, 2, 2)]))
        kY = rand_k(8, pi) if rng.random() < 0.6 else None
        if kY is None:
            kY = [0] * 5; left = 8
            for t in sorted(range(5), key=lambda t: -pi[t] + rng.random()):
                a = min(pi[t], left); a -= a % 2; kY[t] = a; left -= a
            if left: kY = rand_k(8, pi)
        kX = [pi[t] - kY[t] for t in range(5)]
        kZ = None
        for _ in range(40):   # try to make X u Z or Y u Z one group (4,2,2,2,2)
            tgt = perm((4, 2, 2, 2, 2)); base = kX if rng.random() < 0.5 else kY
            k = [tgt[t] - base[t] for t in range(5)]
            if min(k) >= 0: kZ = k; break
        if kZ is None or rng.random() < 0.2: kZ = rand_k(4, [4] * 5)
        if rng.random() < 0.5: kX, kY = kY, kX
        return build(kvec_assign(kX, kY, kZ), n, q5), n
    if fam == 'n7':   # X u Y with a structure of 7 that has a full group with single elements; residues of 5 by a structure
        n = rng.choice([105, 105, 525, 735])
        q5 = 25 if n % 25 == 0 else 5
        s7 = rng.choice([(10, 1, 1, 1, 1, 1, 1), (7, 4, 1, 1, 1, 1, 1), (8, 3, 1, 1, 1, 1, 1), (6, 5, 1, 1, 1, 1, 1), (9, 2, 1, 1, 1, 1, 1)])
        r = rng.sample(range(7), 7); l7 = [r[t] for t in lab(s7)]; rng.shuffle(l7); l7 += [rng.choice(r) for _ in range(4)]
        s5 = perm(rng.choice([(4, 4, 4, 4, 4), (6, 4, 4, 4, 2), (5, 5, 5, 3, 2), (11, 1, 1, 1, 1, 5), (8, 4, 4, 2, 2), (10, 4, 2, 2, 2)])[:5])
        l5 = [rng.randrange(5) for _ in range(20)] if sum(s5) != 20 else lab(s5)
        rng.shuffle(l5)
        if q5 == 25: l5 = [1 + 5 * x for x in l5]
        return [crt([(3, R3[t]), (q5, l5[t]), (n // (3 * q5), l7[t] if n != 735 else l7[t] + 7 * rng.choice((0, 1)))]) for t in range(20)], n
    # rand: pairs, residues from small palettes
    qs = [q for p, q in lib20.ppfac(n) if p != 3]; pal = {q: rng.sample(range(q), rng.randint(2, min(q, 6))) for q in qs}; B = []
    for t in range(0, 20, 2):
        x = [(q, rng.choice(pal[q])) for q in qs]; y = x if rng.random() < 0.8 else [(q, rng.choice(pal[q])) for q in qs]
        B += [crt([(3, R3[t])] + x), crt([(3, R3[t])] + y)]
    return B, n
def move(B, n):
    qs = [q for p, q in lib20.ppfac(n) if p != 3]; B = list(B); t = rng.randrange(20); q = rng.choice(qs)
    if rng.random() < 0.5:
        u = rng.choice([w for w in range(20) if w != t]); r = B[u] % q
    else: r = rng.randrange(q)
    B[t] = crt([(n // q, B[t] % (n // q)), (q, r)])
    return B
t0 = time.time(); cnt = {}
while time.time() - t0 < secs:
    fam = rng.choice(FAMS)
    if fam == 'climb':
        B, n = gen(rng.choice(['q444', 'three', 'rand'])); s, _ = check(B, n, 'climb'); cnt['climb'] = cnt.get('climb', 0) + 1
        for _ in range(25):
            B2 = move(B, n); s2, _ = check(B2, n, 'climb'); cnt['climb'] += 1
            if s2 >= s: B, s = B2, s2
        continue
    B, n = gen(fam); check(B, n, fam); cnt[fam] = cnt.get(fam, 0) + 1
print('seed %d, %d seconds; multisets counted by family: %s; no assertion failed' % (seed, int(time.time() - t0), cnt))
for k in sorted(MAXV): print('   largest %s: %d on Z_%d %s' % (k, MAXV[k][0], MAXV[k][1], sorted(MAXV[k][2])))
