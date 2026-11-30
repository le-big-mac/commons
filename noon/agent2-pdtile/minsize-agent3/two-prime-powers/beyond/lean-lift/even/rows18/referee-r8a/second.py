# Second look: recount of the second referee's multiset on Z_4725 with my own counter (rc.py), from the
# definition; and the pairs of Remark E864'' (a): for each signing of N' of a union of two classes, the set of
# divisors prime to 3 at which it is bad; P_X, P_Y, P_Z by their definition; T_X, T_Y, T_Z.
import numpy as np
import rc

NAMED = [
    (4725, [1701, 1701, 3402, 3402, 2703, 2703, 3354, 3354, 1675, 1675, 955, 955, 235, 235, 3890, 3890, 1595, 1595]),
    (105, [2, 9, 13, 28, 30, 30, 30, 43, 44, 51, 65, 72, 72, 72, 73, 86, 88, 103]),
]
S = rc.signs(18)
for n, B in NAMED:
    j0 = 1
    while len(set(b % 3 ** j0 for b in B)) == 1:
        j0 += 1
    cls = {}
    for idx, b in enumerate(B):
        cls.setdefault(b % 3 ** j0, []).append(idx)
    parts = sorted(cls.values(), key=len, reverse=True)
    X, Y, Z = parts
    divs = rc.divisors(n)
    bm = rc.bad_masks(B, divs)
    tot = S.sum(axis=1)
    F0 = tot == 0
    bad = np.zeros(len(tot), dtype=bool); N = bad.copy(); II = bad.copy(); III = bad.copy(); low = bad.copy()
    for d in divs:
        bad |= bm[d]
        v = rc.vp(d, 3)
        if v == 0: N |= bm[d]
        elif v == j0: II |= bm[d]
        elif v > j0: III |= bm[d]
        else: low |= bm[d]
    sx = S[:, X].sum(axis=1); sy = S[:, Y].sum(axis=1); sz = S[:, Z].sum(axis=1)
    eq = (sx == sy) & (sy == sz)
    E = eq & (sx != 0)
    Sp = II & ~F0 & ~eq
    Np = N & ~F0
    TX = Sp & (sx != sy) & (sx != sz); TY = Sp & (sy != sx) & (sy != sz); TZ = Sp & (sz != sx) & (sz != sy)
    print('Z_%d %s:' % (n, B))
    print('   bad signings %d; sum 0: %d; outside: %d; first split %s at level %d' % (2 * int(bad.sum()), 2 * int(F0.sum()), 2 * int((bad & ~F0).sum()), tuple(len(p) for p in parts), j0))
    print('   E %d, S-prime %d, III outside F_0 %d, N-prime %d; union of the four %d; low and not in N: %d'
          % (2 * int(E.sum()), 2 * int(Sp.sum()), 2 * int((III & ~F0).sum()), 2 * int(Np.sum()), 2 * int((E | Sp | (III & ~F0) | Np).sum()), 2 * int((low & ~N).sum())))
    print('   T_X, T_Y, T_Z: %d, %d, %d' % (2 * int(TX.sum()), 2 * int(TY.sum()), 2 * int(TZ.sum())))
    m = n // 3 ** rc.vp(n, 3)
    # N' of the three unions, as FULL sets of signings (both halves), with the divisors at which each is bad
    def full_nprime(idxs):
        A = [B[i] % m for i in idxs]
        r = len(A)
        SA = rc.signs(r)
        mk, bmA = rc.nprime_mask(A, m)
        out = {}
        for row in np.nonzero(mk)[0]:
            sg = tuple(int(x) for x in SA[row])
            ds = frozenset(d for d in bmA if bmA[d][row])
            out[sg] = ds
            out[tuple(-x for x in sg)] = ds
        return out
    NX = full_nprime(Y + Z); NY = full_nprime(X + Z); NZ = full_nprime(X + Y)
    print('   n_X, n_Y, n_Z = %d, %d, %d' % (len(NX), len(NY), len(NZ)))
    for nm, D in (("N'(Y u Z)", NX), ("N'(X u Z)", NY), ("N'(X u Y)", NZ)):
        print('   divisors prime to 3 at which a signing of %s is bad: %s' % (nm, sorted(set(d for ds in D.values() for d in ds))))
    # P_X: pairs (eta in N'(X u Y), eta' in N'(X u Z)) that agree on X and are bad at one common divisor
    def pairs(D1, D2, k):
        # both signings are written with the common class first (k elements)
        c = 0; c_all = 0
        for s1, d1 in D1.items():
            for s2, d2 in D2.items():
                if s1[:k] == s2[:k]:
                    c_all += 1
                    if d1 & d2:
                        c += 1
        return c, c_all
    def reorder(D, idxs, first):
        # signings of the union listed as idxs; put the class 'first' in front
        pos = [idxs.index(i) for i in first] + [idxs.index(i) for i in idxs if i not in first]
        return {tuple(sg[p] for p in pos): ds for sg, ds in D.items()}
    PX = pairs(reorder(NZ, X + Y, X), reorder(NY, X + Z, X), len(X))
    PY = pairs(reorder(NZ, X + Y, Y), reorder(NX, Y + Z, Y), len(Y))
    PZ = pairs(reorder(NY, X + Z, Z), reorder(NX, Y + Z, Z), len(Z))
    print('   pairs that agree on the common class and are bad at one common divisor: P_X, P_Y, P_Z = %d, %d, %d; pairs that agree, whatever the divisors: %d, %d, %d'
          % (PX[0], PY[0], PZ[0], PX[1], PY[1], PZ[1]))
