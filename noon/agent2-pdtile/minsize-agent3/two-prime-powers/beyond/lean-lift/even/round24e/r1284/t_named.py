"""R1284: named pairs of a class of twelve and a class of eight, counted from the definition with every assertion of
t_pairs.py (analyse).  Built by hand for the numbers of Lemma A128:
 (a) case (C3), X of 3-split (8,2,2) with |II(X) minus F_0| = 114: X_8 u P five pairs in five classes modulo 5, P' in
     the class of P; X_8 is (4,2,2) with j_X = 1 < j_Y = 2 < j_8 = 3; Y is (4,2,2) in one class modulo 5.  Expected 10988.
 (b) the same with the pairs of Y in three classes modulo 5.
 (c) case (C3), X of 3-split (6,4,2), Y (4,2,2), j_X = 1 < j_Y = 2 < j_6 = 3, on Z_81 (no 5).  Expected 10896.
 (d) case (C2): the pair of (a) with the levels of X and Y exchanged (j_Y = 1 < j_X = 2 < j_8 = 4).
 (e) case (C2) with pairs of type B1, on Z_2835 (see below).  Expected 11008.
 (k) the classes X and Y of the multiset known of the row (Z_8505).  Expected 10896.
usage: t_named.py"""
import t_pairs as T


def crt(r81, r5):
    for x in range(r81, 405, 81):
        if x % 5 == r5: return x


def two(x): return [x, x]

named = []
X = two(crt(0, 0)) + two(crt(0, 1)) + two(crt(9, 2)) + two(crt(18, 3)) + two(crt(1, 4)) + two(crt(2, 4))
Y = two(crt(0, 0)) * 2 + two(crt(3, 0)) + two(crt(6, 0))
named.append(('(a)', 405, X, Y, 10988))
Yb = two(crt(0, 0)) * 2 + two(crt(3, 1)) + two(crt(6, 2))
named.append(('(b)', 405, X, Yb, None))
Xc = two(0) + two(27) + two(54) + [3] * 4 + two(6)
Yc = [1] * 4 + two(10) + two(19)
named.append(('(c)', 81, Xc, Yc, 10896))
Xd = two(crt(0, 0)) + two(crt(0, 1)) + two(crt(27, 2)) + two(crt(54, 3)) + two(crt(3, 4)) + two(crt(6, 4))
Yd = two(crt(0, 0)) * 2 + two(crt(1, 0)) + two(crt(2, 0))
named.append(('(d)', 405, Xd, Yd, None))


def crt3(r81, r5, r7, n=2835):
    for x in range(r81, n, 81):
        if x % 5 == r5 and x % 7 == r7: return x

# (e) case (C2) with pairs of type B1: X as in (d), in one class modulo 7; Y in one class modulo 5, with the residues
# 0, 0, 0, 1 / 0, 1 / 0, 1 modulo 7 in its classes of four, two, two (R1084's Remark C (1), one prime).  Expected 11008.
Xe = two(crt3(0, 0, 0)) + two(crt3(0, 1, 0)) + two(crt3(27, 2, 0)) + two(crt3(54, 3, 0)) + two(crt3(3, 4, 0)) + two(crt3(6, 4, 0))
Ye = [crt3(0, 0, 0)] * 3 + [crt3(0, 0, 1)] + [crt3(1, 0, 0), crt3(1, 0, 1)] + [crt3(2, 0, 0), crt3(2, 0, 1)]
named.append(("(e)", 2835, Xe, Ye, 11008))
# (k) the classes X (twelve) and Y (eight) of the multiset known of the row, on Z_8505.  Expected 10896.
from lift25 import XP, YP
named.append(('(k) the classes X, Y of the multiset known of the row:', 8505, [x for x in XP for _ in (0, 1)], [y for y in YP for _ in (0, 1)], 10896))
for tag, n, X, Y, want in named:
    case, sub, P, bound, nN, oS, oY, nW = T.analyse(n, sorted(X), sorted(Y))
    print('%s Z_%d, X = %s, Y = %s: |Pi| = %d; case %s%s, its bound %d (%s); |N\'(X)| = %d, |O*(X)| = %d, |O(Y)| = %d, |W(Y)| = %d' % (
        tag, n, sorted(X), sorted(Y), P, case, sub, bound, 'MET' if P == bound else 'below', nN, oS, oY, nW))
    if want is not None: assert P == want, (tag, P, want)
print('no assertion failed')
