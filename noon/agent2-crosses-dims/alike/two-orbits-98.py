# two-orbits-98.py GROUP [SECONDS] : 98 points (nine neighbours, three layers), the size that stood open after 55 points fell.
# GROUP is "49" (the cyclic group Z_49) or "7x7" (Z_7 x Z_7).  Every graph on 98 points with nine neighbours at every point on which the
# abelian group A of order 49 acts with two orbits and no fixed point: points (x, e), x in A, e = 0 or 1; sets U0 = -U0 and U1 = -U1
# (without 0) and T in A; (x, 0) ~ (x + u, 0) for u in U0, (x, 1) ~ (x + u, 1) for u in U1, (x, 0) ~ (x + u, 1) for u in T;
# |U0| + |T| = |U1| + |T| = 9.  Among them are all Cayley graphs of the three non-abelian groups of order 98 (the dihedral group of Z_49,
# the generalised dihedral group of Z_7 x Z_7, and Z_7 x D_7), with A their abelian subgroup of index 2.
# The eigenvalues are those of the 49 tables  [[U0^(c), conj T^(c)], [T^(c), U1^(c)]],  one for every character c of A, where S^(c) is the
# sum of c(x) over x in S.  A packing in three layers needs -1 and -1 +- sqrt 2 among them.  sqrt 2 is not in the field of the 49th roots
# of unity, so -1 + sqrt 2 can only come from a table with trace -2 and determinant -1 (and c not the trivial character, whose table has
# the eigenvalue 9).
#   Step 1: every pair (U0, U1) of symmetric sets of the same size a = 0, 2, 4, 6, 8 with U0^(c) + U1^(c) = -2 for some c.
#   Step 2: for each such pair every T of 9 - a elements with 0 in it (a shift of the second orbit puts it there) such that some table has
#           trace -2 and determinant -1; then all 98 eigenvalues: are -1, -1 + sqrt 2, -1 - sqrt 2 among them?
#   Step 3: the graphs that pass are searched for a packing (exact cover, then the mixed-integer program of rings.py), and a
#           packing found is checked from the definition.
# Why these graphs are enough for 98 points is in the write-up: a graph on 98 points with all points alike has a group of symmetries of
# 7-power order with two orbits of 49; either one of its symmetries fixes one orbit point by point (then the edges between the orbits are
# seven complete bipartite graphs, and the eigenvalues lie in [-9, -5], [-2, 2] or [5, 9], where -1 - sqrt 2 is not), or an abelian group
# of order 49 acts as above.  And why no graph passes is proved by hand there too; this program goes through them all without that proof.
import sys, math, time, itertools, numpy as np
import os
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rings.py'), encoding='utf-8').read(); exec(src.split("C = int(sys.argv[1])")[0])          # cover, program, check: those of rings.py, which lies beside this file
G = sys.argv[1]; LIMIT = float(sys.argv[2]) if len(sys.argv) > 2 else 60.0; t0 = time.time(); K = 9; H = 3
if G == '49':
    el = list(range(49)); add = lambda x, y: (x + y) % 49; neg = lambda x: (-x) % 49; CH = np.array([[np.exp(2j * np.pi * j * x / 49) for x in el] for j in range(49)])
else:
    el = [(a, b) for a in range(7) for b in range(7)]; add = lambda x, y: ((x[0] + y[0]) % 7, (x[1] + y[1]) % 7); neg = lambda x: ((-x[0]) % 7, (-x[1]) % 7)
    CH = np.array([[np.exp(2j * np.pi * (al * x[0] + be * x[1]) / 7) for x in el] for al in range(7) for be in range(7)])
ix = {x: i for i, x in enumerate(el)}; N = 49; zero = ix[el[0]]; assert all(abs(CH[0, i] - 1) < 1e-12 for i in range(N))
pairs = sorted({tuple(sorted((ix[x], ix[neg(x)]))) for x in el if ix[x] != zero}); assert len(pairs) == 24 and all(p[0] != p[1] for p in pairs)
PV = np.array([(CH[:, p[0]] + CH[:, p[1]]).real for p in pairs])          # 24 x 49: what one pair +-x adds to U^(c)
NEED = [-1.0, -1 + math.sqrt(2), -1 - math.sqrt(2)]
print('the group %s: 49 elements, 24 pairs +-x, 49 characters (%.0f s)' % (G, time.time() - t0), flush=True)
cands = []
for a in (0, 2, 4, 6, 8):
    combos = list(itertools.combinations(range(24), a // 2)); V = np.array([PV[list(c)].sum(axis=0) if c else np.zeros(N) for c in combos])          # n x 49, real
    n = len(combos); hit = 0
    for i in range(n):
        ok = np.abs(V[i][None, 1:] + V[i:, 1:] + 2) < 1e-9          # for U1 from i on (the two orbits may be exchanged): some c not trivial with sum -2
        for j in np.nonzero(ok.any(axis=1))[0]:
            cands.append((a, combos[i], combos[i + j], V[i], V[i + j], np.nonzero(ok[j])[0] + 1)); hit += 1
    print('   a = %d inner neighbours, %d outer: %d symmetric sets, %d pairs (U0, U1) in which some table has trace -2 (%.0f s)' % (a, K - a, n, hit, time.time() - t0), flush=True)
tried = 0; passed = []; r2 = 0
for a, c0, c1, v0, v1, chis in cands:
    t = K - a; others = [i for i in range(N) if i != zero]; combos = np.array(list(itertools.combinations(others, t - 1)), dtype=np.int64).reshape(-1, t - 1)
    Th = CH[:, zero][None, :] + CH[:, combos].sum(axis=2).T if t > 1 else np.tile(CH[:, zero][None, :], (1, 1))          # n x 49: T^(c)
    tried += len(combos)
    det = v0[None, :] * v1[None, :] - np.abs(Th) ** 2          # determinant of every table
    ok = (np.abs(det[:, chis] + 1) < 1e-9).any(axis=1)          # a table with trace -2 and determinant -1
    for r in np.nonzero(ok)[0]:
        r2 += 1; half = (v0 + v1) / 2; rad = np.sqrt(((v0 - v1) / 2) ** 2 + np.abs(Th[r]) ** 2); ev = np.concatenate([half + rad, half - rad])
        if all(np.min(np.abs(ev - x)) < 1e-8 for x in NEED):
            passed.append((a, c0, c1, tuple([zero] + [int(x) for x in combos[r]])))
print('pairs (U0, U1) from step 1: %d; graphs (with 0 in T) looked at: %d; with a table of trace -2 and determinant -1: %d; with -1 and -1 +- sqrt 2 among their eigenvalues: %d (%.0f s)' % (len(cands), tried, r2, len(passed), time.time() - t0), flush=True)
res = {'yes': 0, 'no': 0, 'undecided': 0}
for a, c0, c1, T in passed:
    U0 = sorted(x for p in c0 for x in pairs[p]); U1 = sorted(x for p in c1 for x in pairs[p]); nbr = [[] for _ in range(2 * N)]
    for x in range(N):
        for u in U0: nbr[x].append(ix[add(el[x], el[u])])
        for u in U1: nbr[N + x].append(N + ix[add(el[x], el[u])])
        for u in T: y = ix[add(el[x], el[u])]; nbr[x].append(N + y); nbr[N + y].append(x)
    assert all(len(r) == K and len(set(r)) == K for r in nbr)
    A_ = np.zeros((2 * N, 2 * N))
    for v, r in enumerate(nbr): A_[v, r] = 1
    ev = np.linalg.eigvalsh(A_); assert all(np.min(np.abs(ev - x)) < 1e-7 for x in NEED)
    ans, cd = cover(nbr, H, LIMIT)
    if ans == 'undecided': ans, cd = program(nbr, H, LIMIT * 4)
    res[ans] += 1
    if ans == 'yes':
        assert check(nbr, H, cd); print('   A PERFECT PACKING IN 3 LAYERS (%d centres, checked from the definition): U0 = %s, U1 = %s, T = %s' % (len(cd), [el[x] for x in U0], [el[x] for x in U1], [el[x] for x in T]), flush=True)
    elif res['no'] + res['undecided'] <= 5: print('   passes the eigenvalues, packing: %s: U0 = %s, U1 = %s, T = %s' % (ans, [el[x] for x in U0], [el[x] for x in U1], [el[x] for x in T]), flush=True)
print('two orbits of the group %s, 98 points, 9 neighbours, 3 layers: graphs that have the needed eigenvalues: %d; with a packing: %d; none: %d; not decided: %d (%.0f s)' % (G, len(passed), res['yes'], res['no'], res['undecided'], time.time() - t0))
