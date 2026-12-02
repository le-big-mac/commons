# Tests of Statement C and Lemma S1086 on multisets B = X u Y u Z of twenty-four elements with first split (10,8,6)
# at level 1 of 3 (X = 0, Y = 1, Z = 2 modulo 3) on Z_(3M), M prime to 3.  Exact (integer forms).
# S' is counted from the definition: the signings outside sum 0, with three class sums not all equal, bad at 3e, e | M.
# usage: t_s86.py M SEED COUNT MODE      MODE = heavy | any | seven (heavy, with one union a full group of even sizes at 7; M = 35) | n14 (heavy, Y u Z the multiset with |N'| = 22 of T14's Remark N14'; M = 385) | second (a union in one class of B that is a full group at 25; M = 25)
import sys, random
import numpy as np
from lib86 import *
M = int(sys.argv[1]); seed = int(sys.argv[2]); count = int(sys.argv[3]); mode = sys.argv[4]
assert M % 3 != 0
n = 3 * M; rng = random.Random(seed)
EDIV = [e for e in exactn.divisors(M) if e > 1]
SXm, SYm, SZm = signs(10), signs(8), signs(6)
sgX, sgY, sgZ = SXm.sum(axis=1), SYm.sum(axis=1), SZm.sum(axis=1)

def sprime_exact(X, Y, Z):
    B = X + Y + Z
    found = set()
    for e in EDIV:
        F = np.array(exactn.forms_at(B, 3 * e), dtype=np.int64).reshape(-1, 24)
        VX = SXm @ F[:, :10].T; VY = SYm @ F[:, 10:18].T; VZ = SZm @ F[:, 18:].T
        dx = {}
        for a in range(1024): dx.setdefault(VX[a].tobytes(), []).append(a)
        for b in range(256):
            T = -(VY[b][None, :] + VZ)
            for c in range(64):
                lst = dx.get(T[c].tobytes())
                if lst:
                    for a in lst:
                        if not (sgX[a] == sgY[b] == sgZ[c]) and sgX[a] + sgY[b] + sgZ[c] != 0:
                            found.add((a, b, c))
    return found
def nprime(A):
    """the signings of A outside sum 0 bad at some e > 1, e | M (as indices), exact"""
    m = len(A); bt = badtable([x % M for x in A], M, EDIV); S = signs(m); sm = S.sum(axis=1)
    bad = np.zeros(1 << m, dtype=bool)
    for e in EDIV: bad |= bt[e]
    return np.flatnonzero(bad & (sm != 0)), bt, sm
def crt2(pairs):
    """the residue modulo the product of the pairwise coprime moduli m with the residues r: pairs (r, m)"""
    x, mod = 0, 1
    for r, m in pairs:
        t = ((r - x) * pow(mod, -1, m)) % m
        x += mod * t; mod *= m
    return x
K5 = 0; MP = M
while MP % 5 == 0: MP //= 5; K5 += 1
def build(kX, kY, kZ):
    """a multiset with the given placement at level 1 of 5; the higher digits of 5 and the part prime to 15 from small pools, with pairs"""
    P5 = [rng.randrange(5 ** (K5 - 1)) for _ in range(rng.choice([1, 2, 3, 5]))]
    PP = [rng.randrange(MP) for _ in range(rng.choice([1, 2, 3, 7]))]
    PAIR = rng.choice([0.0, 0.5, 0.9, 1.0])
    def cls(k, r3):
        out = []
        for c in range(5):
            j = 0
            while j < k[c]:
                hi = rng.choice(P5) if rng.random() < 0.7 else rng.randrange(5 ** (K5 - 1))
                f = rng.choice(PP) if rng.random() < 0.7 else rng.randrange(MP)
                rep = 2 if (k[c] - j >= 2 and rng.random() < PAIR) else 1
                x = crt2([(r3, 3), (c + 5 * hi, 5 ** K5), (f, MP)])
                assert x % 3 == r3 and x % 5 == c
                out += [x] * rep
                j += rep
        return out
    return cls(kX, 0), cls(kY, 1), cls(kZ, 2)
def placements(s):
    out = []
    for kZ in vecs(6, s):
        capY = tuple(s[c] - kZ[c] for c in range(5))
        for kY in vecs(8, capY):
            out.append((tuple(s[c] - kZ[c] - kY[c] for c in range(5)), kY, kZ))
    return out
stats = {'multisets': 0, 'maxS': 0, 'maxSX': 0, 'maxSY': 0, 'maxSZD': 0, 'min spare SX': 10 ** 9, 'min spare SY': 10 ** 9, 'min spare SZ': 10 ** 9, 'min spare S': 10 ** 9,
         'XZ full': 0, 'YZ full': 0, 'both full': 0, 'max nXZ small': 0, 'max nYZ small': 0, 'D nonempty': 0}
PL = {}
def one(X, Y, Z, kX=None, kY=None, kZ=None):
    S = sprime_exact(X, Y, Z)
    sx_ = sum(1 for (a, b, c) in S if sgY[b] == sgZ[c] != sgX[a])
    sy_ = sum(1 for (a, b, c) in S if sgX[a] == sgZ[c] != sgY[b])
    sz_ = sum(1 for (a, b, c) in S if sgX[a] == sgY[b] != sgZ[c])
    dd_ = len(S) - sx_ - sy_ - sz_
    # the sets N' of the unions
    NXZ, btXZ, smXZ = nprime(X + Z); NYZ, btYZ, smYZ = nprime(Y + Z)
    # Statement C / Lemma S1086 (a) with the actual sets
    setXZ = set(NXZ.tolist()); setYZ = set(NYZ.tolist())
    for (a, b, c) in S:
        if sgX[a] != sgZ[c]:
            idx = a | ((63 ^ c) << 10)          # (eps_X, -eps_Z)
            assert idx in setXZ, ('Statement C, X u Z', X, Y, Z)
        if sgY[b] != sgZ[c]:
            idx = b | ((63 ^ c) << 8)
            assert idx in setYZ, ('Statement C, Y u Z', X, Y, Z)
    realSX = sum(p(8, int(sgZ[63 ^ (int(i) >> 10)])) for i in NXZ)
    realSY = sum(p(10, int(sgZ[63 ^ (int(i) >> 8)])) for i in NYZ)
    byz = {}
    for i in NYZ: byz[int(i) >> 8] = byz.get(int(i) >> 8, 0) + 1
    realSZ = sum(byz.get(int(i) >> 10, 0) for i in NXZ)
    assert sx_ <= realSX and sy_ <= realSY and sz_ + dd_ <= realSZ, ('(a) with the actual sets', X, Y, Z)
    # Statement S15982 (referee r1086b's): for EVERY multiset of the row the two sums are at most 7280 and 6390
    assert realSX <= 7280 and realSY <= 6390 and realSX + realSY + realSZ <= 15982, ('Statement S15982', X, Y, Z, realSX, realSY, realSZ)
    stats['max sum SX'] = max(stats.get('max sum SX', 0), realSX); stats['max sum SY'] = max(stats.get('max sum SY', 0), realSY)
    stats['max nXZ'] = max(stats.get('max nXZ', 0), len(NXZ)); stats['max nYZ'] = max(stats.get('max nYZ', 0), len(NYZ))
    assert len(NXZ) <= 136 and len(NYZ) <= 34
    assert sx_ <= 9520 and sy_ <= 8568 and sz_ + dd_ <= 2312 and len(S) <= 20400
    if kX is not None:
        SX, SY, SZ, stx, sty, nxz, nyz = sbound(kX, kY, kZ, wide=True)
        stats[('kinds', stx, sty)] = stats.get(('kinds', stx, sty), 0) + 1
        assert len(NXZ) <= nxz and len(NYZ) <= nyz, ('n of a union', X, Y, Z, len(NXZ), nxz, len(NYZ), nyz)
        assert realSX <= SX and realSY <= SY and realSZ <= SZ, ('(c)', X, Y, Z, realSX, SX, realSY, SY, realSZ, SZ)
        if stx == 'full':
            n5 = np.flatnonzero(btXZ[5] & (smXZ != 0)); assert len(n5) in (128, 120, 112) and len(set(NXZ.tolist()) - set(n5.tolist())) <= 8
            stats['XZ full'] += 1
        else:
            stats['max nXZ small'] = max(stats['max nXZ small'], len(NXZ))
        if sty == 'full':
            n5 = np.flatnonzero(btYZ[5] & (smYZ != 0)); assert len(n5) in (32, 30)
            assert set(NYZ.tolist()) - set(n5.tolist()) <= {0, (1 << 14) - 1}
            stats['YZ full'] += 1
        else:
            stats['max nYZ small'] = max(stats['max nYZ small'], len(NYZ))
        if stx == 'full' and sty == 'full': stats['both full'] += 1
        stats['min spare SX'] = min(stats['min spare SX'], SX - sx_); stats['min spare SY'] = min(stats['min spare SY'], SY - sy_)
        stats['min spare SZ'] = min(stats['min spare SZ'], SZ - sz_ - dd_); stats['min spare S'] = min(stats['min spare S'], SX + SY + SZ - len(S))
        if len(S) > stats['maxS']: stats['best'] = (len(S), sx_, sy_, sz_, dd_, kX, kY, kZ, X, Y, Z)
    stats['multisets'] += 1; stats['maxS'] = max(stats['maxS'], len(S)); stats['maxSX'] = max(stats['maxSX'], sx_)
    stats['maxSY'] = max(stats['maxSY'], sy_); stats['maxSZD'] = max(stats['maxSZD'], sz_ + dd_)
    if dd_: stats['D nonempty'] += 1
    return len(S)
lists = list(NB24)
for t in range(count):
    if mode == 'second':
        # a union inside ONE class of B at 5 that is one full group of even sizes at 25 (M = 25): under (14,4,2,2,2)
        # Y u Z is the class of fourteen, under (16,2,2,2,2) X u Z is the class of sixteen; the other elements in pairs
        assert M == 25
        if rng.random() < 0.5:
            kX, kY, kZ = (0, 4, 2, 2, 2), (8, 0, 0, 0, 0), (6, 0, 0, 0, 0); L = list(rng.choice([(4, 4, 2, 2, 2), (6, 2, 2, 2, 2)])); a, b = 8, 6
        else:
            kX, kY, kZ = (10, 0, 0, 0, 0), (0, 2, 2, 2, 2), (6, 0, 0, 0, 0); L = list(rng.choice([(4, 4, 4, 2, 2), (6, 4, 2, 2, 2), (8, 2, 2, 2, 2)])); a, b = 10, 6
        rng.shuffle(L)
        digs = [c for c in range(5) for _ in range(L[c])]
        if rng.random() < 0.5: rng.shuffle(digs)                  # the six elements of Z anywhere, or in few subclasses
        dA, dZ = digs[:a], digs[a:]
        if a == 8:
            Y = [crt2([(1, 3), (0 + 5 * d, 25)]) for d in dA]; Z = [crt2([(2, 3), (0 + 5 * d, 25)]) for d in dZ]
            X = [crt2([(0, 3), (c, 25)]) for c in range(1, 5) for _ in range(kX[c])]
        else:
            X = [crt2([(0, 3), (0 + 5 * d, 25)]) for d in dA]; Z = [crt2([(2, 3), (0 + 5 * d, 25)]) for d in dZ]
            Y = [crt2([(1, 3), (c, 25)]) for c in range(1, 5) for _ in range(kY[c])]
        one(X, Y, Z, kX, kY, kZ)
    elif mode in ('heavy', 'seven'):
        assert M % 5 == 0
        s = list(rng.choice(lists)); rng.shuffle(s); s = tuple(s)
        if s not in PL: PL[s] = placements(s)
        pl = PL[s]
        r = rng.random()
        cand = None
        if r < 0.75:
            want = rng.choice(['xz', 'yz', 'both'])
            for _ in range(400):
                kX, kY, kZ = rng.choice(pl)
                fx = status(tuple(kX[c] + kZ[c] for c in range(5))) != 'small'; fy = status(tuple(kY[c] + kZ[c] for c in range(5))) != 'small'
                if (want == 'xz' and fx) or (want == 'yz' and fy) or (want == 'both' and fx and fy): cand = (kX, kY, kZ); break
        if cand is None: cand = rng.choice(pl)
        kX, kY, kZ = cand
        X, Y, Z = build(kX, kY, kZ)
        if mode == 'seven':
            # the residues at 7 are laid so that one union is a full group of even sizes at 7 (seven equal class sums are bad at 7)
            assert M == 35
            def relay(K, r7): return [crt2([(b % 3, 3), (b % 5, 5), (r, 7)]) for b, r in zip(K, r7)]
            if rng.random() < 0.5:
                cl = [0, 0, 0, 0] + [c for c in range(1, 7) for _ in range(2)]; rng.shuffle(cl)        # X u Z: (4,2,2,2,2,2,2)
                X = relay(X, cl[:10]); Z = relay(Z, cl[10:]); Y = relay(Y, [rng.randrange(7) for _ in range(8)])
            else:
                cl = [c for c in range(7) for _ in range(2)]; rng.shuffle(cl)                              # Y u Z: (2,2,2,2,2,2,2)
                Y = relay(Y, cl[:8]); Z = relay(Z, cl[8:]); X = relay(X, [rng.randrange(7) for _ in range(10)])
        one(X, Y, Z, kX, kY, kZ)
    elif mode == 'n14':
        # Y u Z is the multiset of fourteen elements of T14's Remark N14' with |N'| = 22 (on Z_385; (10,1,1,1,1) at 5),
        # cut into Y and Z at random; X is laid so that B is heavy: an even number of elements in the class 0 of 5, odd numbers in the others
        assert M == 385
        A14 = [1, 75, 78, 105, 135, 150, 170, 230, 232, 275, 305, 309, 310, 345]; rng.shuffle(A14)
        Yp, Zp = A14[:8], A14[8:]
        while True:
            kX = [2 * rng.randrange(0, 4)] + [2 * rng.randrange(0, 3) + 1 for _ in range(4)]
            if sum(kX) == 10: break
        kX = tuple(kX)
        kY = tuple(sum(1 for a in Yp if a % 5 == c) for c in range(5)); kZ = tuple(sum(1 for a in Zp if a % 5 == c) for c in range(5))
        assert tuple(sorted((kX[c] + kY[c] + kZ[c] for c in range(5)), reverse=True)) in NB24
        pool = [rng.randrange(77) for _ in range(rng.choice([1, 2, 4]))]
        X = []
        for c in range(5):
            j = 0
            while j < kX[c]:
                f = rng.choice(pool); rep = 2 if (kX[c] - j >= 2 and rng.random() < 0.7) else 1
                X += [crt2([(0, 3), (c, 5), (f, 77)])] * rep; j += rep
        Y = [crt2([(1, 3), (a, 385)]) for a in Yp]; Z = [crt2([(2, 3), (a, 385)]) for a in Zp]
        one(X, Y, Z, kX, kY, kZ)
    else:
        pool = [rng.randrange(M) for _ in range(rng.choice([3, 5, 7, 12]))]
        def cl(k, r3):
            out = []
            while len(out) < k:
                f = rng.choice(pool); rep = 2 if (k - len(out) >= 2 and rng.random() < 0.7) else 1
                out += [crt(r3, f, 3, M)] * rep
            return out
        one(cl(10, 0), cl(8, 1), cl(6, 2))
print('Z_%d (M = %d) seed %d mode %s:' % (n, M, seed, mode), {k: v for k, v in stats.items() if k != 'best' and not isinstance(k, tuple)})
print('  kinds of X u Z / Y u Z (full: one full group at level i; inclass: in one class of B; small: neither):', {k[1] + '/' + k[2]: v for k, v in stats.items() if isinstance(k, tuple)})
if 'best' in stats: print('  the largest S\' met: %d = %d + %d + %d + %d (S_X, S_Y, S_Z, D) at k_X, k_Y, k_Z = %s %s %s: X %s Y %s Z %s' % stats['best'])
print('  every assertion held')
