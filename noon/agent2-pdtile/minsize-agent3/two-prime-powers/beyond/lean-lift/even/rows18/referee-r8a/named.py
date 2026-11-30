# Referee's recount of the three named multisets of the text (part 3), from the definition: all signings, every
# divisor of the modulus, exact (rc.py).
import numpy as np
import rc

NAMED = [
    (2835, [453, 453, 672, 672, 961, 961, 1350, 1350, 1509, 1509, 1951, 1951, 2171, 2171, 2306, 2306, 2401, 2401]),
    (2835, [117, 206, 300, 406, 819, 942, 1090, 1234, 1413, 1515, 1637, 1637, 1745, 1954, 1968, 2026, 2601, 2719]),
    (2835, [0, 3, 81, 245, 249, 405, 407, 407, 650, 813, 1396, 1468, 1701, 1702, 1801, 2107, 2679, 2683]),
]
S = rc.signs(18)
for n, B in NAMED:
    assert len(B) == 18
    # split level: the first level of 3 at which B meets more than one class
    j0 = 1
    while len(set(b % 3 ** j0 for b in B)) == 1:
        j0 += 1
    cls = {}
    for idx, b in enumerate(B):
        cls.setdefault(b % 3 ** j0, []).append(idx)
    parts = sorted(cls.values(), key=len, reverse=True)
    split = tuple(len(p) for p in parts)
    X, Y, Z = parts
    divs = rc.divisors(n)
    bm = rc.bad_masks(B, divs)
    tot = S.sum(axis=1)
    F0 = tot == 0
    assert np.array_equal(F0, bm[1])
    bad = np.zeros(len(tot), dtype=bool); N = bad.copy(); II = bad.copy(); III = bad.copy(); low = bad.copy()
    for d in divs:
        bad |= bm[d]
        v = rc.vp(d, 3)
        if v == 0:
            N |= bm[d]
        elif v == j0:
            II |= bm[d]
        elif v > j0:
            III |= bm[d]
        else:
            low |= bm[d]
    sx = S[:, X].sum(axis=1); sy = S[:, Y].sum(axis=1); sz = S[:, Z].sum(axis=1)
    eq = (sx == sy) & (sy == sz)
    E = eq & (sx != 0)
    Sp = II & ~F0 & ~eq
    Np = N & ~F0
    m = n // 3 ** rc.vp(n, 3)
    def nprime(idxs):
        mk, _ = rc.nprime_mask([B[i] % m for i in idxs], m)
        return 2 * int(mk.sum())
    i5 = None
    for i in range(1, rc.vp(m, 5) + 1):
        if len(set(b % 5 ** (i - 1) for b in B)) == 1 and len(set(b % 5 ** i for b in B)) == 5:
            i5 = i
    sizes = rc.class_sizes(B, 5 ** i5) if i5 else {}
    order = sorted(sizes, key=lambda c: (-sizes[c], c))
    vec = lambda idxs: tuple(sum(1 for j in idxs if B[j] % 5 ** i5 == c) for c in order)
    print('Z_%d %s:' % (n, B))
    print('   bad signings %d (sum 0: %d; outside: %d); first split %s at level %d' % (2 * int(bad.sum()), 2 * int(F0.sum()), 2 * int((bad & ~F0).sum()), split, j0))
    print('   E %d (all of E in II: %s), S-prime %d, III outside F_0 %d, N-prime %d; union of the four %d; bad at a divisor with 0 < v_3 < j_0 and not in N: %d'
          % (2 * int(E.sum()), not np.any(E & ~II), 2 * int(Sp.sum()), 2 * int((III & ~F0).sum()), 2 * int(Np.sum()),
             2 * int((E | Sp | (III & ~F0) | Np).sum()), 2 * int((low & ~N).sum())))
    print('   one full group %s at level %s of 5; k_X, k_Y, k_Z = %s %s %s; n_X, n_Y, n_Z = %d, %d, %d'
          % (tuple(sizes[c] for c in order), i5, vec(X), vec(Y), vec(Z), nprime(Y + Z), nprime(X + Z), nprime(X + Y)))
