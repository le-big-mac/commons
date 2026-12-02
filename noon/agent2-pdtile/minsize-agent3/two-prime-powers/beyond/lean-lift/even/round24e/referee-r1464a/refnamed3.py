# Referee's named pairs for the case (10,2,2), sub-case (a) (v_Y <= j_10), built to have N'(X_10) not empty:
# X_10 five pairs in the five classes modulo 5 (one full group (2,2,2,2,2)), of 3-split (6,2,2) at level 3,
# Y three pairs split at level 2.  The lemma has 11872 for the sub-case; R1064's Lemma A+ gives 20*428 + 4*816 = 11824.
import refpairs as R

def el(r3, rm, n3, m):
    return R.crt(r3, rm, n3, m)

out = []
for n3, m in ((243, 5), (243, 35), (243, 25)):
    n = n3 * m
    for pp in ((0, 0), (0, 1), (4, 4)):
        for ymode in ('equal', 'delta', 'spread'):
            X = []
            for u, r3 in enumerate((0, 27, 54, 9, 18)):
                X += [el(r3, u, n3, m)] * 2
            X += [el(1, pp[0], n3, m)] * 2 + [el(2, pp[1], n3, m)] * 2
            Y = []
            for t, r3 in enumerate((0, 3, 6)):
                if ymode == 'equal':
                    Y += [el(r3, 0, n3, m)] * 2
                elif ymode == 'delta':
                    Y += [el(r3, 0, n3, m), el(r3, 3 % m, n3, m)]
                else:
                    Y += [el(r3, t, n3, m)] * 2
            res = R.analyse(X, Y, n)
            R.record(res, X, Y, n)
            print('Z_%d P, P\' in the classes %s modulo 5, Y %s: |PP| = %d, case %s, frame %d, number %d, |N\'(X)| = %d, |Z_II| = %d' % (n, pp, ymode, res[0], res[1], res[3], res[2], res[4]['Np'], res[4]['ZII']))
R.report()
