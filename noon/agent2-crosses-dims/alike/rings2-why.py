# rings2-why.py C P K H : for the patterns of sizes that rings2.py rules out by the traces, WHY each falls.  The patterns are made as in
# rings.py and rings2.py (sizes l_a inside the rings, even; m_ab between them; every ring with K neighbours; the rings joined; one of each
# kind under renaming the rings).  For a pattern in which NONE of the needed numbers is an eigenvalue of the table of sizes B_0, and the
# needed numbers are one fewer than the rings, the traces fix
#       F = ( P C K - s + t^2 - 2 p1 t - (P - 1)(p2 + p1^2) ) / P ,
# where t is the sum of the l_a, s the sum of the squares of all entries of B_0, p1 and p2 the sums of the needed numbers and of their
# squares; and F must be the sum, over the jumps x, of f(x)^2, f(x) being the number of rings that have x among their inner jumps.  As the
# sum of the f(x) is t, F = t + 2 J, where J counts how often two rings share an inner jump (a jump shared by three rings counts three
# times).  So J = (F - t)/2 must be a whole number, not below 0 and not above what the sizes l_a allow (the inner sets nested).
# Prints how many patterns, with how many graphs, fall for each reason; and how many are left, with J fixed or with no condition.
# And ONE EXAMPLE in exact fractions (for four layers, where the needed numbers add up to -4 and their squares to 10): every ring with
# four inner jumps, the rings in a round, each joined by one line at every point to the next ring and by one to the ring before.
import sys, math, itertools, numpy as np
from fractions import Fraction
C = int(sys.argv[1]); P = int(sys.argv[2]); K = int(sys.argv[3]); H = int(sys.argv[4])
NEED = [-1 - 2 * math.cos(i * math.pi / (H + 1)) for i in range(1, H + 1)]; assert len(NEED) == C - 1, 'this program is for one needed number fewer than rings'
pairs = [(a, b) for a in range(C) for b in range(a + 1, C)]
patterns = []
def rec(i, m, row):
    if i == len(pairs):
        l = [K - row[a] for a in range(C)]
        if all(x >= 0 and x % 2 == 0 and x <= P - 1 for x in l):
            seen = {0}; stack = [0]
            while stack:
                a = stack.pop()
                for (x, y), v in zip(pairs, m):
                    if v and a in (x, y):
                        o = y if a == x else x
                        if o not in seen: seen.add(o); stack.append(o)
            if len(seen) == C: patterns.append((tuple(l), tuple(m)))
        return
    a, b = pairs[i]
    for v in range(0, min(K - row[a], K - row[b], P) + 1):
        row[a] += v; row[b] += v; rec(i + 1, m + [v], row); row[a] -= v; row[b] -= v
rec(0, [], [0] * C)
def canon(l, m):
    best = None
    for perm in itertools.permutations(range(C)):
        ll = tuple(l[perm[a]] for a in range(C)); mm = tuple(m[pairs.index(tuple(sorted((perm[a], perm[b]))))] for a, b in pairs)
        if best is None or (ll, mm) < best: best = (ll, mm)
    return best
patterns = sorted({canon(l, m) for l, m in patterns})
def graphs(l, m):                      # the number of graphs of a pattern: symmetric inner sets; between two rings every set, but with 0 in it on a spanning tree
    tree = set(); seen = {0}; grow = True
    while grow:
        grow = False
        for (a, b), v in zip(pairs, m):
            if v and ((a in seen) != (b in seen)): tree.add((a, b)); seen.update((a, b)); grow = True
    n = 1
    for x in l: n *= math.comb((P - 1) // 2, x // 2)
    for ab, v in zip(pairs, m):
        if v: n *= math.comb(P - 1, v - 1) if ab in tree else math.comb(P, v)
    return n
why = {}; order = ['J is not a whole number', 'J is below 0', 'J is above what the sizes allow', 'left: J is fixed', 'left: some needed numbers are eigenvalues of B_0, no condition']
for l, m in patterns:
    B0 = np.zeros((C, C))
    for a in range(C): B0[a, a] = l[a]
    for (a, b), v in zip(pairs, m): B0[a, b] = B0[b, a] = v
    ev0 = np.linalg.eigvalsh(B0); S = [v for v in NEED if np.min(np.abs(ev0 - v)) > 1e-9]
    if len(S) < C - 1: r = order[4]
    else:
        t = sum(l); s = float((B0 ** 2).sum()); p1 = sum(S); p2 = sum(v * v for v in S)
        J2 = (P * C * K - s + t * t - 2 * p1 * t - (P - 1) * (p2 + p1 * p1)) / P - t          # this is 2 J
        jmax = sum(math.comb(sum(1 for z in l if z > x), 2) for x in range(P - 1))
        if abs(J2 / 2 - round(J2 / 2)) > 1e-7: r = order[0]
        elif round(J2 / 2) < 0: r = order[1]
        elif round(J2 / 2) > jmax: r = order[2]
        else: r = order[3]
    w = why.setdefault(r, [0, 0]); w[0] += 1; w[1] += graphs(l, m)
print('%d rings of %d points, %d neighbours, %d layers: %d patterns of sizes, %d graphs' % (C, P, K, H, len(patterns), sum(w[1] for w in why.values())))
for r in order:
    if r in why: print('   %-70s %4d patterns, %d graphs' % (r + ':', why[r][0], why[r][1]))
print('ruled out by the traces: %d patterns, %d graphs; left: %d patterns, %d graphs' % (sum(why[r][0] for r in order[:3] if r in why), sum(why[r][1] for r in order[:3] if r in why), sum(why[r][0] for r in order[3:] if r in why), sum(why[r][1] for r in order[3:] if r in why)))
if H == 4 and C == 5 and K == 6:
    l = (4,) * C; m = tuple(1 if (b - a) % C in (1, C - 1) else 0 for a, b in pairs); assert canon(l, m) in patterns and all(l[a] + sum(v for (x, y), v in zip(pairs, m) if a in (x, y)) == K for a in range(C))
    assert abs(sum(NEED) + 4) < 1e-9 and abs(sum(v * v for v in NEED) - 10) < 1e-9
    t = sum(l); s = sum(x * x for x in l) + 2 * sum(v * v for v in m); F = Fraction(P * C * K - s + t * t + 8 * t - (P - 1) * (10 + 16), P); J = (F - t) / 2
    print('an example: 4 inner jumps in every ring, the rings in a round with one line to the next ring and one to the ring before: t = %d, s = %d, F = %s, J = (F - t)/2 = %s = %d and %s: no whole number, so this pattern is ruled out' % (t, s, F, J, J.numerator // J.denominator, J - J.numerator // J.denominator))
