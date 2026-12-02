r"""R1464: named pairs for the two numbers of Lemma P that the runs had not met: 11896 (X of 3-split (6,4,4)) and what
the case (10,2,2) allows (11872).  Every assertion of t_pairs24.check (fourth form) is made on each pair.
(1) X of 3-split (6,4,4) on Z_135: X_6 three pairs split at level 2, in three classes modulo 5; D and D' four elements
each, congruent modulo 27 inside each, and two and two in the two other classes modulo 5.  Then X_6 u D and X_6 u D' are
full groups (2,2,2,2,2) at 5, and the signing "+ on X_6, - on D and D'" (sums 6, -4, -4) is bad at 15 and not at 5 or 1:
two signings of Z_II(X) with unequal sums beside the 492 with equal sums.  Y three pairs split at level 3.
(2) The same X with other classes of six Y.   (3) The pair of the generator 'deep' with 11856 for X of 3-split (10,2,2).
It also writes variants2.txt: multisets of twenty-four elements built on the pair of (1), for test_row24.py file.
usage: named2.py"""
import time
import t_pairs24
def crt(a, m, b, k): return (a * k * pow(k, -1, m) + b * m * pow(m, -1, k)) % (m * k)
stats = {}; t0 = time.time(); out = []
r27 = [0, 0, 3, 3, 6, 6, 1, 1, 1, 1, 2, 2, 2, 2]; r5 = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 3, 3, 4, 4]
X = [crt(a, 27, b, 5) for a, b in zip(r27, r5)]
for name, yr, y5 in (('Y three pairs split at level 3, in one class modulo 5', [0, 0, 9, 9, 18, 18], [0] * 6),
                     ('Y three pairs split at level 3, in three classes modulo 5', [0, 0, 9, 9, 18, 18], [0, 0, 1, 1, 2, 2]),
                     ('Y three pairs split at level 3, each pair in the classes 3 and 4 modulo 5', [0, 0, 9, 9, 18, 18], [3, 4] * 3),
                     ('Y three pairs split at level 2 (the level of X_6)', [0, 0, 3, 3, 6, 6], [0] * 6),
                     ('Y of 3-split (3,3), its classes of three split at level 3', [0, 9, 18, 1, 10, 19], [0] * 6)):
    Y = [crt(a, 27, b, 5) for a, b in zip(yr, y5)]
    c, case = t_pairs24.check(X, Y, 135, stats)
    # the same set of pairs by the second arithmetic (the vectors of lib20.py in the place of the forms of exactn)
    import numpy as np, lib20, rl24
    def bad2(C, n):
        S = rl24.SG(len(C)); return {d: (S.sum(axis=1) == 0) if d == 1 else ~np.any(S @ lib20.elem_vecs(C, d) != 0, axis=1) for d in lib20.divisors(n)}
    c2, c0 = t_pairs24.pairs(bad2(X, 135), bad2(Y, 135), rl24.SG(14).sum(axis=1), rl24.SG(6).sum(axis=1))
    assert c2 == c, (c, c2)
    print('(6,4,4) with X_6 u D and X_6 u D\' full groups at 5, %s: Z_135 X = %s Y = %s: |PP| = %d (by the second arithmetic too), case %s' % (name, X, Y, c, case), flush=True)
    if name.startswith('Y three pairs split at level 3, in one class'):
        # twenty-four elements on Z_405: the classes modulo 3 are 3X, 3Y + 1 and four equal elements; and with Z in each class modulo 5
        for z5 in range(5):
            z = crt(2, 81, z5, 5)
            B = [3 * x for x in X] + [(3 * y + 1) % 405 for y in Y] + [z] * 4
            out.append('X, Y of named2 (1) with Z four equal elements in the class %d modulo 5 | 405 | %s' % (z5, ','.join(str(b) for b in sorted(B))))
X2 = [1460, 1460, 1461, 1461, 2679, 2679, 3903, 3903, 4617, 4617, 5856, 5856, 8020, 8020]; Y2 = [0, 0, 2835, 2835, 5670, 5670]
c, case = t_pairs24.check(X2, Y2, 8505, stats)
print('the pair of the run deep-31 with X of 3-split (10,2,2): Z_8505 X = %s Y = %s: |PP| = %d, case %s' % (X2, Y2, c, case))
open('variants2.txt', 'w').write('\n'.join(out) + '\n')
t_pairs24.report(stats, time.time() - t0)
