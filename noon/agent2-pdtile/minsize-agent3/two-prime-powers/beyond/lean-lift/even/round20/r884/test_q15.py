"""R884: Lemma Q on ALL triples of vectors (kX, kY, kZ) under (4,4,4,4,4), up to the order of the five classes: 742 triples.
For each triple the multiset on Z_15 (an element of the class Q modulo 3 and of the class c_t modulo 5 is the residue (Q, t)) is
counted exactly over all 2^20 signings (fast20.bad_sets): S', by kind.  ASSERTED: |S'| and its four kinds are EQUAL to the numbers
of signings that satisfy the conditions of Lemma Q (2) (the count of tables884.py, repeated here): so on Z_15 the description is
exact; hence the bounds 72, 32, 32, 8, 0 and the conditions on the vectors.
Then VARIANTS times the same triple on Z_105 with residues modulo 7 drawn by pattern: ASSERTED |S'| and the kinds are at most the
numbers of the description (a signing of S' satisfies (2) on every modulus), and |S'| + |N'| <= 2250.
usage: test_q15.py SEED VARIANTS"""
import sys, time, random
from math import comb, prod
from itertools import product
import numpy as np
import fast20
seed, variants = int(sys.argv[1]), int(sys.argv[2]); rng = random.Random(seed)
XI, YI, ZI = list(range(8)), list(range(8, 16)), list(range(16, 20)); R3 = [0] * 8 + [1] * 8 + [2] * 4
A = fast20.signsf(20); sX = A[:, XI].sum(axis=1); sY = A[:, YI].sum(axis=1); sZ = A[:, ZI].sum(axis=1)
def crt(res):
    x, M = 0, 1
    for q, r in res:
        t = ((r - x) * pow(M, -1, q)) % q; x += M * t; M *= q
    return x % M
def vecs(tot, cap): return [k for k in product(*[range(c + 1) for c in cap]) if sum(k) == tot]
def cond12(sP, sQ, kP, kQ):
    if sum(sP) == sum(sQ): return True
    return sorted(p + q for p, q in zip(kP, kQ)) == [2, 2, 2, 2, 4] and len({p - q for p, q in zip(sP, sQ)}) == 1
def cond16(sA, sB, kA, kB):
    if sum(sA) == sum(sB): return True
    a = [p + q for p, q in zip(kA, kB)]
    if sorted(a) == [2, 2, 4, 4, 4]: return len({p - q for p, q in zip(sA, sB)}) == 1
    if sorted(a) == [3, 3, 3, 3, 4]:
        for w in (1, -1):
            if all((sA[t], sB[t]) == ((w * kA[t], -w * kB[t]) if a[t] == 4 else (-w * kA[t], w * kB[t])) for t in range(5)): return True
    return False
def described(kX, kY, kZ):
    cnt = {'all': 0, 'X': 0, 'Y': 0, 'Z': 0, 'A': 0}
    rg = lambda k: product(*[range(-a, a + 1, 2) for a in k]); w = lambda s, k: prod(comb(a, (a + b) // 2) for a, b in zip(k, s))
    for a in rg(kX):
        for c in rg(kZ):
            if not cond12(a, c, kX, kZ): continue
            for b in rg(kY):
                SX, SY, SZ = sum(a), sum(b), sum(c)
                if SX == SY == SZ or SX + SY + SZ == 0: continue
                if not cond12(b, c, kY, kZ) or not cond16(a, b, kX, kY): continue
                m = w(a, kX) * w(b, kY) * w(c, kZ); cnt['all'] += m
                cnt['X' if SY == SZ else 'Y' if SX == SZ else 'Z' if SX == SY else 'A'] += m
    return cnt
def counted(B, n):
    bs = fast20.bad_sets(B, n); F0 = bs[1]; ds = [d for d in bs if d > 1]
    II = np.any([bs[d] for d in ds if d % 3 == 0], axis=0); Np = np.any([bs[d] for d in ds if d % 3] + [np.zeros(1 << 19, dtype=bool)], axis=0) & ~F0
    E = (sX == sY) & (sY == sZ) & (sX != 0); S = II & ~F0 & ~E; c = lambda x: 2 * int(x.sum())
    SX_, SY_, SZ_ = S & (sY == sZ), S & (sX == sZ), S & (sX == sY)
    return {'all': c(S), 'X': c(SX_), 'Y': c(SY_), 'Z': c(SZ_), 'A': c(S & ~SX_ & ~SY_ & ~SZ_)}, c(Np)
def lab(k): return [t for t in range(5) for _ in range(k[t])]
t0 = time.time(); ntr = 0; nvar = 0; nz = 0; mx = {'all': 0, 'X': 0, 'Y': 0, 'Z': 0, 'A': 0}; mxv = dict(mx); mxsn = 0; hist = {}
for kZ in [(4, 0, 0, 0, 0), (3, 1, 0, 0, 0), (2, 2, 0, 0, 0), (2, 1, 1, 0, 0), (1, 1, 1, 1, 0)]:
    for kX in vecs(8, tuple(4 - z for z in kZ)):
        kY = tuple(4 - z - x for z, x in zip(kZ, kX)); ntr += 1
        l5 = lab(kX) + lab(kY) + lab(kZ); want = described(kX, kY, kZ)
        B = [crt([(3, R3[t]), (5, l5[t])]) for t in range(20)]; got, np_ = counted(B, 15)
        assert got == want, (kX, kY, kZ, got, want)
        assert got['all'] <= 72 and got['X'] <= 32 and got['Y'] <= 32 and got['Z'] <= 8 and got['A'] == 0
        hist[got['all']] = hist.get(got['all'], 0) + 1; nz += got['all'] > 0
        for k in mx: mx[k] = max(mx[k], got[k])
        for _ in range(variants):
            mode = rng.random()
            if mode < 0.4:
                s7 = rng.choice([(4, 4, 4, 2, 2, 2, 2), (6, 4, 2, 2, 2, 2, 2), (4, 4, 4, 4, 4), (8, 4, 4, 2, 2), (10, 10), (7, 7, 6), (3, 3, 3, 3, 3, 3, 2)])
                r = rng.sample(range(7), len(s7)); l7 = [r[t] for t in range(len(s7)) for _ in range(s7[t])]; rng.shuffle(l7)
            elif mode < 0.7:
                f = {}; l7 = [f.setdefault((l5[t], R3[t]), rng.randrange(7)) for t in range(20)]
            else:   # seven different residues on a class of four with three elements of another class, where possible
                l7 = [rng.randrange(7) for _ in range(20)]; cls = rng.sample(range(5), 2)
                i4 = [t for t in range(20) if l5[t] == cls[0]]; i3 = [t for t in range(20) if l5[t] == cls[1]][:3]
                for t, v in zip(i4 + i3, rng.sample(range(7), 7)): l7[t] = v
            B = [crt([(3, R3[t]), (5, l5[t]), (7, l7[t])]) for t in range(20)]; got, np_ = counted(B, 105); nvar += 1
            assert all(got[k] <= want[k] for k in got) and got['all'] + np_ <= 2250, (B, got, want, np_)
            for k in mxv: mxv[k] = max(mxv[k], got[k])
            mxsn = max(mxsn, got['all'] + np_)
print('seed %d: %d triples of vectors on Z_15, each counted over all signings: |S\'| and its kinds EQUAL to the description of Lemma Q (2) for every triple (asserted); %d triples have S\' not empty; the values of |S\'| with the numbers of triples: %s; the largest by kind (all, X, Y, Z, three sums differ): %s' % (seed, ntr, nz, sorted(hist.items()), [mx[k] for k in ('all', 'X', 'Y', 'Z', 'A')]))
print('%d variants on Z_105 (residues modulo 7 by pattern): at most the description for every one (asserted); the largest by kind: %s; the largest |S\'| + |N\'|: %d; %d seconds' % (nvar, [mxv[k] for k in ('all', 'X', 'Y', 'Z', 'A')], mxsn, int(time.time() - t0)))
