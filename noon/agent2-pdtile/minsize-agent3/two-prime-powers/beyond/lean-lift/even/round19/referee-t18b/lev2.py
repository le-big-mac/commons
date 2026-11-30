# Split levels above 1 (of 3) and the heavy structure at level 2 of 5.  A multiset with split level j0 = 2 lies in one
# class modulo 3, so it is 3B + c for a multiset B on the modulus divided by 3, and every set of the text for 3B + c is
# the same set of signings as for B (z -> z^3 maps the roots of order d onto those of order d/3 for 9 | d, and keeps
# the order for 3 not dividing d).  So this is a check of the PROGRAM at level 2, and of the invariance; all clauses
# asserted again on the image.
from ref18core import analyse
KEYS = ['split', 'bad', 'out', 'Np', 'II_out', 'III_out', 'N5_out', 'E', 'Sp', 'cover', 'nc']
tests = [
    ('the brief\'s multiset', [558, 558, 646, 646, 1355, 1355, 1463, 1463, 1555, 1555, 1599, 1599, 1924, 1924, 2037, 2037, 2381, 2381], 2835),
    ('(10,2,2,2,2) with n = (8,6,6)', [7, 9, 14, 14, 24, 28, 35, 39, 49, 49, 54, 56, 69, 70, 77, 91, 98, 99], 105),
    ('(8,4,2,2,2) with 32 + 480', [3, 13, 24, 26, 28, 39, 39, 47, 49, 49, 50, 62, 65, 78, 84, 86, 94, 94], 105),
    ('(6,4,4,2,2) with 16 + 510', [19, 22, 24, 34, 35, 35, 37, 39, 54, 56, 56, 69, 73, 77, 77, 78, 88, 93], 105),
    ('(6,3,3,3,3) on Z_15, n = (8,8,8)', None, 15),
]
for name, B, n in tests:
    if B is None:
        # k_c = (2,1,1,1,1) for each class
        B = [x for c in range(3) for r in (0, 0, 1, 2, 3, 4) for x in range(15) if x % 3 == c and x % 5 == r]
    r0 = analyse(B, n)
    for mult, add, n2, what in ((3, 1, 3 * n, 'split level 2 of 3'), (5, 2, 5 * n, 'structure of 5 one level higher'), (15, 7, 15 * n, 'both')):
        B2 = [(mult * b + add) % n2 for b in B]
        r = analyse(B2, n2)
        assert r['j0'] == (2 if mult % 3 == 0 else 1), r
        for k in KEYS:
            assert (sorted(r[k]) == sorted(r0[k]) if k == 'nc' else r[k] == r0[k]), (name, what, k, r[k], r0[k])
        assert r['cover'] and r['E'] == 7184 and r['Sp'] + r['Np'] <= 552 and r['out'] <= 8984 and r['III_out'] <= 1248
        assert 2 * r['Sp'] <= r['nc'][0] * r['nc'][1] + r['nc'][0] * r['nc'][2] + r['nc'][1] * r['nc'][2]
    print(name, 'on Z_%d' % n, {k: r0[k] for k in KEYS}, ': the same counts for 3B+1, 5B+2, 15B+7')
print('no assertion failed')
