# The four pieces of a multiset with first split at level 1 (three classes modulo 3), each counted from the definition:
# F0 = sum 0; E = bad at a divisor d with 3 || d, three class sums equal and not 0; S' = the other signings bad at such d, outside F0;
# III = bad at some d with 9 | d, outside F0; N' = bad at some d prime to 3, outside F0.
import sys
import numpy as np
from rn_core import kernel_matrix, divisors


def bad_at(B, ds, rng):
    m = len(B)
    ar = np.arange(m, dtype=np.int64)
    bad = np.zeros(1 << m, dtype=bool)
    for d in ds:
        V = kernel_matrix(B, d)
        R = rng.integers(1, 1 << 40, size=V.shape[1], dtype=np.int64)
        h = V @ R
        s = np.zeros(1, dtype=np.int64)
        for i in range(m):
            s = np.concatenate((s + h[i], s - h[i]))
        cand = np.flatnonzero((s == 0) & ~bad)
        ok = np.zeros(len(cand), dtype=bool)
        for st in range(0, len(cand), 200000):
            idx = cand[st:st + 200000]
            E = 1 - 2 * ((idx[:, None] >> ar) & 1)
            ok[st:st + len(idx)] = ~(E @ V).any(axis=1)
        bad[cand[ok]] = True
    return bad


def pieces(name, B, n, rng):
    m = len(B)
    idx = np.arange(1 << m, dtype=np.int64)
    signs = [1 - 2 * ((idx >> i) & 1) for i in range(m)]
    F0 = sum(signs) == 0
    ds = divisors(n)
    N = bad_at(B, [d for d in ds if d % 3], rng) & ~F0
    II = bad_at(B, [d for d in ds if d % 3 == 0 and d % 9], rng) & ~F0
    III = bad_at(B, [d for d in ds if d % 9 == 0], rng) & ~F0
    cls = sorted(set(b % 3 for b in B))
    sums = [sum(signs[i] for i in range(m) if B[i] % 3 == c) for c in cls]
    eq = (sums[0] == sums[1]) & (sums[1] == sums[2])
    E = II & eq
    S = II & ~eq
    union = N | II | III
    print("%s on Z_%d: classes modulo 3 %s" % (name, n, [sum(1 for b in B if b % 3 == c) for c in cls]))
    print("   E %d; rest of II (S') %d; III outside sum 0: %d; N' %d; sum of the four %d; their union %d; all bad %d" % (
        int(E.sum()), int(S.sum()), int(III.sum()), int(N.sum()), int(E.sum()) + int(S.sum()) + int(III.sum()) + int(N.sum()), int(union.sum()), int(union.sum()) + int(F0.sum())))
    k = S.astype(np.int8) + III.astype(np.int8) + N.astype(np.int8) + E.astype(np.int8)
    print("   signings by the number of pieces that hold them:", {int(v): int(c) for v, c in zip(*np.unique(k[k > 0], return_counts=True))})


rng = np.random.default_rng(21)
pieces("the multiset of T20's Remark III", [1647, 1647, 1656, 1656, 2133, 2133, 2988, 2988, 3654, 3654, 5580, 5580, 6300, 6300, 8172, 8172, 1, 1, 2, 2], 8505, rng)
pieces("the multiset of the box", [7, 7, 697, 697, 1060, 1060, 1504, 1504, 1540, 1540, 1878, 1878, 1954, 1954, 2101, 2101, 2228, 2228, 2371, 2371], 2835, rng)
pieces("(8,6,6) with 218824", [1435, 1435, 1940, 1940, 5004, 5004, 5125, 5125, 7070, 7070, 8150, 8150, 8151, 8151, 9678, 9678, 10705, 10705, 11877, 11877], 14175, rng)
pieces("(12,4,4) with 218722", [591, 591, 643, 643, 684, 684, 1176, 1176, 1227, 1227, 1275, 1275, 1467, 1467, 2533, 2533, 1973, 1973, 1973, 1973], 2835, rng)
pieces("(8,8,4) with 218212", [x for x in [135, 650, 1351, 1627, 1678, 1729, 2655, 3350, 3690, 4320] for _ in (0, 1)], 4725, rng)
pieces("(10,6,4) with 218728, first", [x for x in [891, 1299, 1302, 3160, 3573, 4149, 6320, 7750, 9505, 14015] for _ in (0, 1)], 14175, rng)
