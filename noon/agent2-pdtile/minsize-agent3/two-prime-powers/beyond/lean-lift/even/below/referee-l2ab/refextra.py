# refextra.py -- referee: a few single numbers for the report
import sys
from fractions import Fraction as F
import reflib as rl
import refrows as rr
from reflib import M

T = rr.T
# (1) the rising row (m - 202, 190, 12) of odd sizes: least number by the rules, in units of M(m)
for m in [601, 1001, 10001, 100001] + ([1000001] if len(sys.argv) > 1 else []):
    sp = (m - 202, 190, 12)
    r = rr.odd_row(sp)
    print('(1) m = %d  %s  %s  form %.6f  least %.6f  constant %.6f' % (
        m, sp, r[0], (r[1] * 10 ** 9 // M(m)) / 1e9, (r[2] * 10 ** 9 // M(m)) / 1e9, rr.C6[r[0]] / 1e6))
    sys.stdout.flush()
# (2) its limit: NU(m)/M(m) -> 0.190110, (R6) -> 0.190110 (both orders give the entry 2^z or 2^y), III -> (3/4) b(190) b(12) / 2^202
assert M(12) + T.NP(202) // 2 > 2 ** 12 and M(190) + T.NP(202) // 2 > 2 ** 190
lim = 2 * F(190110, 10 ** 6) + F(3, 4) * F(T.b(190) * T.b(12), 2 ** 202)
print('(2) limit of the row (m - 202, 190, 12): 2 * 0.190110 + (3/4) b(190) b(12) / 2^202 = %.6f' % float(lim))
# (3) the pairs of the plan's I9: how many have both classes of table size, and how many of these are above 0.69
def sh(r):
    if r <= 200:
        return F(T.tb[r], M(r)), F(T.tos[r], M(r))
    return F(3, 4), F(11, 20)


def fac(y, z):
    by, sy = sh(y); bz, sz = sh(z)
    return by * bz - (by - sy) * (bz - sz) / 2 + F(1, 4) * by * bz


both = [(y, z) for z in range(3, 200, 2) for y in range(max(z, 202 - z), 200, 2) if y % 2 == 1]
one = [(201, z) for z in range(3, 202, 2)]
print('(3) pairs with both classes at most 199: %d, above 0.69: %d (largest %.6f); pairs (201, z), z = 3..201: %d, above 0.69: %s' % (
    len(both), sum(1 for y, z in both if fac(y, z) > F(69, 100)), float(max(fac(y, z) for y, z in both)),
    len(one), [z for y, z in one if fac(y, z) > F(69, 100)]))
# (4) (5/4) c_m sqrt(m) at a few even m, against 0.997356 (squared, in integers)
for m in [202, 602, 10002]:
    lhs = F(25, 16) * F(M(m) ** 2 * m, 4 ** m)
    print('(4) m = %d: ((5/4) c_m sqrt(m))^2 = %.9f < 0.997356^2 = %.9f: %s' % (m, float(lhs), 0.997356 ** 2, lhs < F(997356, 10 ** 6) ** 2))
