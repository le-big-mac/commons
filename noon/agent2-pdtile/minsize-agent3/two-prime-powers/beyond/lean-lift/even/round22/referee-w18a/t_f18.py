"""The points of the enumeration of Proposition 7 (d) at which F is 18 or 17 (general case), up to the order of the classes."""
import itertools
def F(p1, p2, q1, q3, r2, r3):
    return q1 * r2 + min(q3, r3) + p1 * r3 + min(p2, r2) + p2 * q3 + min(p1, q1)
pairs4 = [(a, b) for a in range(5) for b in range(5) if a + b <= 4]
def canon(pt):
    # M[c][k] = number of elements of M_c in K_k; pt = (p1,p2,q1,q3,r2,r3): M_3 in K_1,K_2; M_2 in K_1,K_3; M_1 in K_2,K_3
    p1, p2, q1, q3, r2, r3 = pt
    M = {3: {1: p1, 2: p2}, 2: {1: q1, 3: q3}, 1: {2: r2, 3: r3}}
    best = None
    for perm in itertools.permutations((1, 2, 3)):
        f = dict(zip((1, 2, 3), perm))
        N = {f[c]: {f[k]: v for k, v in M[c].items()} for c in M}
        t = (N[3][1], N[3][2], N[2][1], N[2][3], N[1][2], N[1][3])
        if best is None or t < best:
            best = t
    return best
seen = {}
for (p1, p2) in pairs4:
    for (q1, q3) in pairs4:
        for (r2, r3) in pairs4:
            sums = (p1 + p2, q1 + q3, r2 + r3)
            if sums == (4, 4, 4):
                continue
            if (q1 == 4 and r2 == 4) or (p1 == 4 and r3 == 4) or (p2 == 4 and q3 == 4):
                continue
            if not all(s in (0, 2, 3, 4) for s in sums):
                continue
            f = F(p1, p2, q1, q3, r2, r3)
            assert f == F(*canon((p1, p2, q1, q3, r2, r3)))
            if f >= 17:
                seen.setdefault(f, set()).add(canon((p1, p2, q1, q3, r2, r3)))
for f in sorted(seen, reverse=True):
    print('F =', f, ': points up to the order of the classes (p1,p2,q1,q3,r2,r3), with |M_3|,|M_2|,|M_1|:')
    for pt in sorted(seen[f]):
        print('   ', pt, (pt[0] + pt[1], pt[2] + pt[3], pt[4] + pt[5]))

# the referee's refinement: the largest F by the number of sets of four elements (sums in {0,2,3,4})
best = {}
for (p1, p2) in pairs4:
    for (q1, q3) in pairs4:
        for (r2, r3) in pairs4:
            sums = (p1 + p2, q1 + q3, r2 + r3)
            if not all(s in (0, 2, 3, 4) for s in sums):
                continue
            k4 = sum(1 for s in sums if s == 4)
            key = '%d sets of four' % k4
            if k4 == 2:
                third = [s for s in sums if s != 4][0]
                key += ', the third set ' + ('empty' if third == 0 else 'not empty')
            f = F(p1, p2, q1, q3, r2, r3)
            if f > best.get(key, (-1,))[0]:
                best[key] = (f, (p1, p2, q1, q3, r2, r3))
for key in sorted(best):
    print('largest F with', key, ':', best[key][0], 'at', best[key][1])
