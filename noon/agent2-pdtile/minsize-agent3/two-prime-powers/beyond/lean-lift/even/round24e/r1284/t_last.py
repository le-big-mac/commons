"""R1284, after the second looks: referee r1284a's pair (r1) on Z_405 (its second report, change 1), in which pairs of
type B1 come from signings of III°, counted again by my counters:
 the pair by t_pairs.analyse (r1284lib, every assertion of t_pairs.py) and by pairs_forms.count (the forms of exactn.py,
 with the types A, B1, B2);  ASSERTED: |Pi| = 10944 = 7440 + 48 + 3456 by both;
 its lift to twenty-four elements on Z_1215 (X times 3, Y times 3 plus 1, Z four equal elements) by pieces1284, for each
 residue modulo 5 of the class of four;  ASSERTED: |III°| = 65664 = 6 * 10944 in each, so all 48 pairs of type B1 come
 from signings of III°; and for the lift of the pair (d), counted beside it: |III°| = 65760 = 6 * 10960 (no pair of B1).
usage: t_last.py"""
import time
from collections import Counter
import t_pairs as T
import pairs_forms as PF
import pieces1284 as P

t0 = time.time()
X = [0, 0, 27, 27, 81, 81, 84, 84, 249, 249, 378, 378]; Y = [0, 0, 0, 245, 1, 325, 81, 326]; n = 405
case, sub, Pi, bound, nN, oS, oY, nW = T.analyse(n, sorted(X), sorted(Y))
r = PF.count(n, sorted(X), sorted(Y))
assert Pi == r['Pi'] == 10944 and (r['A'], r['B1'], r['B2']) == (7440, 48, 3456), (Pi, r)
print("(r1) Z_%d, X = %s, Y = %s (Y modulo 5: %s): |Pi| = %d = %d (type A) + %d (B1) + %d (B2) by both criteria; case %s%s, its bound %d; |N'(X)| = %d, |O*(X)| = %d, |O(Y)| = %d, |W(Y)| = %d" % (
    n, sorted(X), sorted(Y), [y % 5 for y in Y], Pi, r['A'], r['B1'], r['B2'], case, sub, bound, nN, oS, oY, nW), flush=True)
Xd = X; Yd = [0, 0, 0, 0, 245, 245, 325, 325]
for tag, YY, PiY, want in (('(r1)', Y, 10944, 65664), ('(d)', Yd, 10960, 65760)):
    for t in range(5):                           # the class of four: 2 modulo 3, each residue t modulo 5
        zz = next(c for c in range(2, 1215, 3) if c % 5 == t)
        B = [3 * x for x in Xd] + [3 * y + 1 for y in YY] + [zz] * 4
        res = P.pieces(sorted(Counter(B).items()), 1215)
        assert res['split'] == (12, 8, 4) and res['E'] == P.E1284 and res['IIIo'] == want == 6 * PiY, (tag, zz, res['IIIo'])
        print("%s lifted to twenty-four elements on Z_1215, Z four equal elements at %d (%d modulo 5): %d bad signings; E %d, S' %d, III° %d = 6 * %d, N' %d  [%d s]" % (
            tag, zz, zz % 5, res['total'], res['E'], res['Sp'], res['IIIo'], PiY, res['Np'], time.time() - t0), flush=True)
print('no assertion failed')
