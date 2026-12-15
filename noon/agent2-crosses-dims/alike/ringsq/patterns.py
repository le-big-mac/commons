# patterns.py C P K H [list] : the patterns of sizes for graphs made of C rings of P points (P a prime) with K neighbours at every point
# (as in ~/crosses-dims/alike/rings2.py: l_a = |L_a| even, m_ab = |M_ab|, every row K, the rings joined; one of each kind under renaming
# the rings), and for each pattern the question whether the RING SUMS of a perfect packing in H layers can exist:
#   if C_1, ..., C_H are the sets of centres in the layers and s_z(a) is the number of points of ring a in C_z, then summing the packing's
#   equations (A + I) chi_z + chi_(z-1) + chi_(z+1) = 1 over each ring gives
#        (B_0 + I) s_z + s_(z-1) + s_(z+1) = P 1,      s_z whole, 0 <= s_z(a) <= P, sum over a of s_z(a) = c_z,
#   with B_0 the table of the sizes and c_z the numbers of centres (which the count fixes).  For H = 3 the three sets are disjoint, so
#   s_1 + s_2 + s_3 <= P in every ring as well.  A pattern without such whole numbers has no packing whatever the jumps are.
# The test is by plain enumeration in whole numbers: every s_1 with sum c_1, then s_2, s_3, ... follow from the equations one after the
# other, and the last equation and the bounds are looked at.  Nothing here is in floating point but the first count of centres.
import sys, math, itertools, time
from fractions import Fraction
import numpy as np
C, P, K, H = (int(x) for x in sys.argv[1:5]); LIST = 'list' in sys.argv[5:]; t0 = time.time()
pairs = [(a, b) for a in range(C) for b in range(a + 1, C)]; NP = len(pairs)
# ---- the numbers of centres: (K + 1) c_z + c_(z-1) + c_(z+1) = C P, solved in fractions
def centres():
    n = C * P; M = [[Fraction(0)] * (H + 1) for _ in range(H)]
    for z in range(H):
        M[z][z] = Fraction(K + 1); M[z][H] = Fraction(n)
        if z: M[z][z - 1] = Fraction(1)
        if z < H - 1: M[z][z + 1] = Fraction(1)
    for i in range(H):
        piv = next(r for r in range(i, H) if M[r][i] != 0); M[i], M[piv] = M[piv], M[i]; d = M[i][i]; M[i] = [x / d for x in M[i]]
        for r in range(H):
            if r != i and M[r][i] != 0: f = M[r][i]; M[r] = [x - f * y for x, y in zip(M[r], M[i])]
    return [M[z][H] for z in range(H)]
cz = centres(); assert all(c.denominator == 1 and c >= 0 for c in cz), 'the count of centres has no whole solution: %s' % cz
cz = [int(c) for c in cz]
# ---- the patterns (the recursion of rings2.py), then one of each kind by a code in base K + 1 held least over all renamings
raw = []
def rec(i, m, row):
    if i == NP:
        l = [K - row[a] for a in range(C)]
        if all(x >= 0 and x % 2 == 0 and x <= P - 1 for x in l):
            seen = {0}; stack = [0]
            while stack:
                a = stack.pop()
                for (x, y), v in zip(pairs, m):
                    if v and a in (x, y):
                        o = y if a == x else x
                        if o not in seen: seen.add(o); stack.append(o)
            if len(seen) == C: raw.append(l + m)
        return
    a, b = pairs[i]
    for v in range(0, min(K - row[a], K - row[b], P) + 1):
        row[a] += v; row[b] += v; rec(i + 1, m + [v], row); row[a] -= v; row[b] -= v
rec(0, [], [0] * C)
raw = np.array(raw, dtype=np.int64); W = (K + 1) ** np.arange(C + NP - 1, -1, -1, dtype=object); assert (K + 1) ** (C + NP) < 2 ** 62
W = np.array([int(x) for x in W], dtype=np.int64); best = None
for perm in itertools.permutations(range(C)):
    cols = [perm[a] for a in range(C)] + [C + pairs.index(tuple(sorted((perm[a], perm[b])))) for a, b in pairs]
    code = raw[:, cols] @ W; best = code if best is None else np.minimum(best, code)
codes = sorted(set(int(x) for x in best)); patterns = []
for code in codes:
    d = []
    for _ in range(C + NP): d.append(code % (K + 1)); code //= K + 1
    d = d[::-1]; patterns.append((tuple(d[:C]), tuple(d[C:])))
print('%d rings of %d points, %d neighbours, %d layers: centres in the layers %s; %d patterns of sizes that join the rings (one of each kind) (%.0f s)' % (C, P, K, H, cz, len(patterns), time.time() - t0), flush=True)
# ---- every s_1 with sum c_1 and entries 0..P
def compositions(total, parts, top):
    if parts == 1:
        if total <= top: yield (total,)
        return
    for x in range(min(total, top) + 1):
        for rest in compositions(total - x, parts - 1, top): yield (x,) + rest
S1 = np.array(list(compositions(cz[0], C, P)), dtype=np.int64)
def ring_sums(l, m):
    B = np.zeros((C, C), dtype=np.int64)
    for a in range(C): B[a, a] = l[a] + 1
    for (a, b), v in zip(pairs, m): B[a, b] = B[b, a] = v
    s = [np.zeros_like(S1), S1]                                   # s_0 = 0, s_1
    for z in range(1, H): s.append(P - s[z] @ B - s[z - 1])       # s_(z+1) from the z-th equation (B is symmetric)
    ok = np.ones(len(S1), dtype=bool)
    for z in range(1, H + 1): ok &= (s[z] >= 0).all(axis=1) & (s[z] <= P).all(axis=1) & (s[z].sum(axis=1) == cz[z - 1])
    ok &= ((s[H] @ B + s[H - 1]) == P).all(axis=1)                # the last equation
    if H == 3: ok &= ((s[1] + s[2] + s[3]) <= P).all(axis=1)
    return [tuple(tuple(int(x) for x in s[z][i]) for z in range(1, H + 1)) for i in np.nonzero(ok)[0]]
def counts(l, m):
    tree = set(); seen = {0}; grow = True
    while grow:
        grow = False
        for (a, b), v in zip(pairs, m):
            if v and ((a in seen) != (b in seen)): tree.add((a, b)); seen.update((a, b)); grow = True
    full = 1
    for a in range(C): full *= math.comb((P - 1) // 2, l[a] // 2)
    for ab, v in zip(pairs, m):
        if v: full *= math.comb(P - 1, v - 1) if ab in tree else math.comb(P, v)
    return full
total = 0; kept = 0; keptpat = 0; out = []
for l, m in patterns:
    full = counts(l, m); total += full; sols = ring_sums(l, m)
    if sols: kept += full; keptpat += 1; out.append((full, l, m, sols))
    if LIST and sols: print('   inside %s, between %s: %d graphs; ring sums possible in %d ways, the first: %s' % (list(l), list(m), full, len(sols), sols[0]), flush=True)
print('graphs in all (0 in the sets of a tree): %d in %d patterns; with ring sums that can exist: %d graphs in %d patterns; ruled out by the ring sums: %d graphs in %d patterns (%.0f s)'
      % (total, len(patterns), kept, keptpat, total - kept, len(patterns) - keptpat, time.time() - t0))
