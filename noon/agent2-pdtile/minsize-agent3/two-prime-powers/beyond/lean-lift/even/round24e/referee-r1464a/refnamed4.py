# Referee's named pairs for rows with a class of one element (no run of the author's or of mine met a pair there):
# X of 3-split (12,1,1) whose thirteen elements of the class of twelve and one single element are one full group
# at 13 (thirteen equal signs are bad at 13), the two single elements congruent modulo 13; on Z_351 and Z_1053.
import refpairs as R

for n3 in (27, 81):
    n = n3 * 13
    X = [R.crt(0, r, n3, 13) for r in range(1, 13)] + [R.crt(1, 0, n3, 13), R.crt(2, 0, n3, 13)]
    for name, Y in (('three pairs split at level 3, one class modulo 13', [R.crt(r3, 0, n3, 13) for r3 in (0, 0, 9, 9, 18, 18)]),
                    ('three pairs split at level 2', [R.crt(r3, 0, n3, 13) for r3 in (0, 0, 3, 3, 6, 6)]),
                    ('six equal elements', [0] * 6)):
        res = R.analyse(X, Y, n)
        R.record(res, X, Y, n)
        print('Z_%d X = %s (12,1,1), Y %s: |PP| = %d, case %s, frame %d, number %d, %s' % (n, X, name, res[0], res[1], res[3], res[2], res[4]))
    # the same with the class of twelve made of six pairs in six classes modulo 13 (no full group): control
    X2 = [R.crt(0, r, n3, 13) for r in (1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6)] + [R.crt(1, 0, n3, 13), R.crt(2, 0, n3, 13)]
    Y = [R.crt(r3, 0, n3, 13) for r3 in (0, 0, 9, 9, 18, 18)]
    res = R.analyse(X2, Y, n)
    R.record(res, X2, Y, n)
    print('Z_%d control (six pairs): |PP| = %d, case %s' % (n, res[0], res[1]))
R.report()
