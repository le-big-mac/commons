"""R1284, after the referees' reports: named pairs of referee r1284a (its report, changes 2 and 4; built by its
ref_build.py, ref_build2.py and ref_x822.py: I copied the residues), counted again here with every assertion of
t_pairs.py (analyse, by r1284lib), and one pair of my own on its class (g1).
 (g1) the referee's class X on Z_405 with N'(X) empty and |II(X) minus F_0| = 114, with the Y of my pair (a): 10988.
 (a2) my X of (a) with Y of 3-split (4,2,2) at level 4: case (C3), (8,2,2), sub-case (ii): 10988.
 (a3) the same with the class (g1): 10988 with N'(X) empty.
 (g2) MINE: the class (g1) with the levels of case (C2) (j_Y = 1 < j_X = 2 < j_8 = 4) and the Y of my pair (d): 10896.
 (h1) case (C2), Y = (4,3,1), Z_15: 5544.   (h2) case (C2), Y = (6,1,1), Z_105: 7392.
 (h3) case (C2), Y = (6,2), N'(X) empty, Z_3645: 6032.   (h8) case (C3), X = (7,4,1), Z_45: 4900.
 (h4), (h5) case (C2), Y = (5,3) and (3,3,2): 5544 each, below their numbers 8268 and 6128.
usage: t_named2.py"""
import t_pairs as T


def crt(res, mods):
    n = 1
    for m in mods: n *= m
    x = 0
    for r, m in zip(res, mods):
        q = n // m; x += r * q * pow(q, -1, m)
    return x % n


def el(mods, *res): return crt(list(res), mods)

named = []
Ya = [0, 0, 0, 0, 165, 165, 330, 330]
g1 = [0, 0, 81, 81, 342, 342, 333, 9, 83, 164, 163, 244]
assert sorted(g1) == sorted(crt([a, c], [81, 5]) for a, c in zip([0, 0, 0, 0, 18, 18, 9, 9, 2, 2, 1, 1], [0, 0, 1, 1, 2, 2, 3, 4, 3, 4, 3, 4]))
named.append(('(g1)', 405, g1, Ya, 10988))
Xa = [0, 0, 18, 18, 81, 81, 164, 164, 244, 244, 252, 252]; Y4 = [0, 0, 0, 0, 135, 135, 270, 270]
named.append(('(a2)', 405, Xa, Y4, 10988))
named.append(('(a3)', 405, g1, Y4, 10988))
g2 = [crt([a, c], [81, 5]) for a, c in zip([0, 0, 0, 0, 54, 54, 27, 27, 3, 3, 6, 6], [0, 0, 1, 1, 2, 2, 3, 4, 3, 4, 3, 4])]
named.append(('(g2)', 405, g2, [0, 0, 0, 0, 245, 245, 325, 325], 10896))
m = [3, 5]
named.append(('(h1)', 15, [0] * 12, [el(m, 0, 1), el(m, 0, 2), el(m, 0, 3), el(m, 0, 4), el(m, 1, 0), el(m, 1, 0), el(m, 1, 0), el(m, 2, 0)], 5544))
m = [3, 5, 7]
named.append(('(h2)', 105, [0] * 12, [el(m, 0, a, b) for a, b in zip([0, 0, 1, 2, 3, 4], [1, 2, 3, 4, 5, 6])] + [el(m, 1, 0, 0), el(m, 2, 0, 0)], 7392))
m = [729, 5]
r81 = [0, 0, 0, 0, 18, 18, 9, 9, 2, 2, 1, 1]; r5 = [0, 0, 1, 1, 2, 2, 3, 4, 3, 4, 3, 4]
named.append(('(h3)', 3645, [el(m, 9 * a, c) for a, c in zip(r81, r5)], [el(m, a, 0) for a in [0, 0, 3, 3, 6, 6, 1, 1]], 6032))
m = [9, 5]
named.append(('(h8)', 45, [0] * 7 + [crt([1, r], m) for r in (1, 2, 3, 4)] + [crt([2, 0], m)], [crt([a, 0], m) for a in (0, 0, 0, 0, 3, 3, 6, 6)], 4900))
named.append(('(h4)', 27, [0] * 12, [0, 0, 0, 3, 6, 1, 4, 7], 5544))
named.append(('(h5)', 45, [0] * 12, [el(m, 1, 0), el(m, 4, 1), el(m, 7, 2), el(m, 2, 0), el(m, 5, 1), el(m, 8, 2), el(m, 0, 3), el(m, 0, 4)], 5544))
for tag, n, X, Y, want in named:
    case, sub, P, bound, nN, oS, oY, nW = T.analyse(n, sorted(X), sorted(Y))
    print('%s Z_%d, X = %s, Y = %s: |Pi| = %d; case %s%s, its bound %d (%s); |N\'(X)| = %d, |O*(X)| = %d, |O(Y)| = %d, |W(Y)| = %d' % (
        tag, n, sorted(X), sorted(Y), P, case, sub, bound, 'MET' if P == bound else 'below', nN, oS, oY, nW), flush=True)
    assert P == want, (tag, P, want)
print('no assertion failed')
