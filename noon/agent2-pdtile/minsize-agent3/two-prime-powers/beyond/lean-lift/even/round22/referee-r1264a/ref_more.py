"""Referee: built multisets (mine). (a) the pair with 3112 on Z_135 and a multiset of the row with |III°| = 18672 on Z_405;
(b) case (C2a) with one further prime: the proof's set of pairs against III° itself."""
import ref_lib as L
import ref_pairs as RP
import ref_22 as R22

crt = RP.crt
# (a) the pair alone on Z_135
x3 = [0, 0, 3, 6, 1, 2]
x5 = [0, 1, 2, 3, 4, 4]
X = [crt(r, 27, a, 5) for r, a in zip(x3, x5) for _ in (0, 1)]
Y = [crt(r, 27, 0, 5) for r in (0, 9, 18) for _ in (0, 1)]
print('(a) the pair on Z_135:', X, Y, RP.check(X, Y, 135, direct=True))
# the multiset on Z_405
x3 = [0, 0, 9, 18, 3, 6]
B = [crt(r, 81, a, 5) for r, a in zip(x3, x5) for _ in (0, 1)] + [crt(r, 81, 0, 5) for r in (1, 28, 55) for _ in (0, 1)] + [crt(2, 81, 1, 5)] * 4
R22.analyse(B, 405, '(a) mine, on Z_405:')
B = [crt(r, 81, a, 5) for r, a in zip(x3, x5) for _ in (0, 1)] + [crt(r, 81, 0, 5) for r in (1, 28, 55) for _ in (0, 1)] + [crt(2, 81, 0, 5)] * 4
R22.analyse(B, 405, '(a) mine, on Z_405, Z in the class of Y modulo 5:')
# (b) case (C2a), one further prime 7: Y three parallel pairs modulo 7
def c3(r, a, b):
    return crt(crt(r, 81, a, 5), 405, b, 7)
x3 = [0, 0, 27, 54, 9, 18]
Xb = [c3(r, a, 0) for r, a in zip(x3, x5) for _ in (0, 1)]
Yb = [c3(r, 0, w) for r in (1, 4, 7) for w in (0, 1)]
Zb = [c3(2, 0, 0)] * 4
print('(b) the pair alone on Z_2835:', RP.check(Xb, Yb, 2835, direct=True))
R22.analyse(Xb + Yb + Zb, 2835, '(b) mine, case (C2a) with the prime 7:')
# (c) case (C1): the X of (a) with Y six equal elements (no split level, O(Y) empty): 20 * 146 expected
Xa = [crt(r, 27, a, 5) for r, a in zip([0, 0, 3, 6, 1, 2], x5) for _ in (0, 1)]
for Yc in ([0] * 6, [0, 0, 0, 0, 27, 27], [0, 0, 0, 0, 5, 5]):
    print('(c) case (C1), Y = %s on Z_135:' % Yc, RP.check(Xa, Yc, 135, direct=True))
RP.report(False)
