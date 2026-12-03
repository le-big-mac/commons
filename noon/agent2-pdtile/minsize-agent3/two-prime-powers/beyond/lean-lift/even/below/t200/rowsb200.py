# rowsb200.py -- function B: written apart from function A.  It forms the pieces of a row one by one from the single
# rules: "equal sums" (E), "II other", "III", "N", and adds them; other loops (signs counted by the number of plus
# signs, binomial rows built by recurrence), other case logic (by the parities of the classes).
# K hands out the numbers: K.b, K.os, K.NP, K.NU.  sw: object with attributes d, r4p, r6pp, o7.

_rows = {0: [1]}


def brow(n):
    if n not in _rows:
        row = [1]
        for k in range(n):
            row.append(row[-1] * (n - k) // (k + 1))
        _rows[n] = row
    return _rows[n]


def mid(n):                      # M(n): the largest coefficient
    return max(brow(n))


def zero(n):                     # Z(n): signings of n elements with sum 0
    return brow(n)[n >> 1] if n & 1 == 0 else 0


def outside(K, r):               # O(r): bad signings outside F_0
    return K.b(r) - zero(r)


def equal_sums(sizes, keep):
    """Number of signings whose three class sums are equal to one value s with keep(s)."""
    c0, c1, c2 = sizes
    n = 0
    for plus in range(c0 + 1):
        s = 2 * plus - c0
        if not keep(s):
            continue
        if (c1 + s) & 1 or (c2 + s) & 1:
            continue
        p1, p2 = (c1 + s) >> 1, (c2 + s) >> 1
        if p1 < 0 or p1 > c1 or p2 < 0 or p2 > c2:
            continue
        n += brow(c0)[plus] * brow(c1)[p1] * brow(c2)[p2]
    return n


def unequal_bound(sizes, K, sw):
    """S': (R4), (R4') and rule D, class by class."""
    pair = {}
    for i in range(3):
        for j in range(3):
            if i != j:
                pair[(i, j)] = K.NP(sizes[i] + sizes[j])
    t, u = [], []
    for i in range(3):
        j, k = [w for w in range(3) if w != i]
        ti = (pair[(i, j)] * pair[(i, k)]) >> 1
        t.append(ti)
        u.append(min(ti, pair[(i, j)] * mid(sizes[k]), pair[(i, k)] * mid(sizes[j])))
    cands = [t[0] + t[1] + t[2], sum(u) + min(t)]
    if sw.r4p:
        for i in range(3):
            cands.append(t[i] + sum(u) - u[i])
    if sw.d:
        delta = None
        for i in range(3):
            j, k = [w for w in range(3) if w != i]
            v = pair[(j, k)] << sizes[i]
            delta = v if delta is None or v < delta else delta
        cands.append(sum(u) + delta)
    return min(cands)


def mixed_II(lone, two, K, sw):
    """One class (lone) of a parity other than that of the two others: (R6) in both orders, and (R6'')."""
    best = None
    for y, z in ((two[0], two[1]), (two[1], two[0])):
        inner = min(K.NU(lone + z) >> 1, mid(z) + (K.NP(y + z) >> 1), 1 << z)
        v = K.NU(lone + y) * inner
        best = v if best is None or v < best else best
    if sw.r6pp:
        eq = min(K.NU(lone + two[0]) * mid(two[1]), K.NU(lone + two[1]) * mid(two[0]))
        ne = K.NP(two[0] + two[1]) << lone
        best = min(best, eq + ne)
    return best


def pairs_outside(a, c, K):
    """PP(a, c) for odd a, c: the subtracted half rounded up."""
    Oa, Oc = K.b(a), K.b(c)
    oa = K.os(a) if K.os(a) < Oa else Oa
    oc = K.os(c) if K.os(c) < Oc else Oc
    prod = (Oa - oa) * (Oc - oc)
    return Oa * Oc - ((prod + 1) >> 1)


def even_pieces(split, K, sw):
    """Returns (label, E, II other, III, N, number) for a first split of an even total."""
    total = sum(split)
    N = K.NP(total)
    odd = [c for c in split if c & 1]
    even = [c for c in split if not c & 1]
    E = II = III = 0
    if len(split) == 3 and 1 in split:
        rest = list(split)
        rest.remove(1)
        II = 2 * (K.NU(rest[0] + 1) >> 1) * (K.NU(rest[1] + 1) >> 1)
        label = 'R5'
    elif len(split) == 3 and not odd:
        E = equal_sums(split, lambda s: s != 0)
        II = unequal_bound(split, K, sw)
        III = 1
        zz = 1
        for c in split:
            III *= zero(c) + outside(K, c)
            zz *= zero(c)
        III -= zz
        label = 'R4+R2'
    elif len(split) == 3:
        assert len(odd) == 2 and len(even) == 1 and min(odd) >= 3
        II = mixed_II(even[0], odd, K, sw)
        III = zero(even[0]) * pairs_outside(odd[0], odd[1], K) + outside(K, even[0]) * K.b(odd[0]) * K.b(odd[1])
        label = 'R6'
    elif len(split) == 2 and min(split) >= 2:
        if odd:
            assert len(odd) == 2
            III = pairs_outside(odd[0], odd[1], K)
            label = 'R1+R3'
        else:
            III = (zero(split[0]) + outside(K, split[0])) * (zero(split[1]) + outside(K, split[1])) - zero(split[0]) * zero(split[1])
            label = 'R1+R2'
    else:
        assert len(split) == 1 or split[1] == 1
        label = 'R1'
    return label, E, II, III, N, E + II + III + N


def odd_pieces(split, K, sw):
    """Returns (label, E, II other, III, N, number, number of (O6)) for a first split of an odd total."""
    total = sum(split)
    N = K.NU(total)
    odd = [c for c in split if c & 1]
    even = [c for c in split if not c & 1]
    E = II = III = 0
    if len(split) <= 2 and (len(split) == 1 or min(split) == 1):
        return 'O1', 0, 0, 0, N, N, N
    if len(split) == 2:
        III = K.b(split[0]) * K.b(split[1])
        osn = N + III
        if sw.o7 and even[0] <= 4:
            osn = N + K.b(even[0]) * K.os(odd[0])
        return 'O2', 0, 0, III, N, N + III, osn
    if len(odd) == 3:
        E = equal_sums(split, lambda s: True)
        E3 = equal_sums(split, lambda s: s >= 3 or s <= -3)
        S = unequal_bound(split, K, sw)
        III = K.b(split[0]) * K.b(split[1]) * K.b(split[2])
        if 1 not in split:
            return 'O3', E, S, III, N, N + E + S + III, N + E3 + S + III
        rest = list(split)
        rest.remove(1)
        r5 = 2 * (K.NU(rest[0] + 1) >> 1) * (K.NU(rest[1] + 1) >> 1)
        assert III == 0 and E3 == 0
        if r5 < E + S:
            return 'O5 (R5 number)', 0, r5, 0, N, N + r5, N + min(S, r5 - E)
        return 'O5 (O3 number)', E, S, 0, N, N + E + S, N + min(S, r5 - E)
    assert len(odd) == 1 and len(even) == 2
    II = mixed_II(odd[0], even, K, sw)
    III = K.b(split[0]) * K.b(split[1]) * K.b(split[2])
    if odd[0] != 1:
        return 'O4', 0, II, III, N, N + II + III, N + II + III
    r5 = 2 * (K.NU(even[0] + 1) >> 1) * (K.NU(even[1] + 1) >> 1)
    assert III == 0
    if r5 < II:
        return 'O5 (R5 number)', 0, r5, 0, N, N + r5, N + r5
    return 'O5 (O4 number)', 0, II, 0, N, N + II, N + II
