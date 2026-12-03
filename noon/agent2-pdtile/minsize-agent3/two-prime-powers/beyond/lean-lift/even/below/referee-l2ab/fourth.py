# fourth.py -- referee l2ab, second look: (A) does the plan's 0.69 fail at EVERY row with one odd class above 200 and
# the other of 7, 25, 27, 29 elements?  the factor with the even class's own O(x)/Z(x); exact rows.  (B) the cap at 1182.
from fractions import Fraction as F
import reflib as rl
import refrows as rr
from reflib import M, Z
T = rr.T
print('(A) III / (M(x) M(y) M(z)) for exact rows (x even, y odd above 200, z odd), numbers as the rows take them')
for z in (7, 25, 27, 29, 5, 9, 31):
    lo = 201 - z + ((201 - z) % 2)            # least even x with x + z >= 201
    # the even class of table size: which x in lo..200 give III above 0.69 M M M (y = 201, hypothesis numbers)
    y = 201
    ab = []
    for x in range(lo, 201, 2):
        iii = Z(x) * T.PP(y, z) + T.O(x) * T.O(y) * T.O(z)
        if 100 * iii > 69 * M(x) * M(y) * M(z):
            ab.append(x)
    # the even class above 200: x = 202, 400, 2000
    big = []
    for x in (202, 400, 2000):
        iii = Z(x) * T.PP(y, z) + T.O(x) * T.O(y) * T.O(z)
        big.append((x, 100 * iii > 69 * M(x) * M(y) * M(z), round(float(F(iii, M(x) * M(y) * M(z))), 6)))
    print('    z = %2d: even x of table size from %d to 200: %d sizes, above 0.69 at %d of them %s; x above 200: %s' % (
        z, lo, len(range(lo, 201, 2)), len(ab), ('(%d..%d)' % (ab[0], ab[-1])) if ab else '', big))
print('    largest O(x)/Z(x) for even x from 172 to 200: %.6f; least: %.6f' % (
    max(float(F(T.O(x), Z(x))) for x in range(172, 201, 2)), min(float(F(T.O(x), Z(x))) for x in range(172, 201, 2))))
print('(B) the row (1156, 17, 9) of 1182: (R6) <= (R6\'\'): %s' % (T.R6(1156, 17, 9) <= T.R6pp(1156, 17, 9)))
