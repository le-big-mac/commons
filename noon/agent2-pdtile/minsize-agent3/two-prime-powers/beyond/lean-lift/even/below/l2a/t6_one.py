# t6_one.py -- one family of F6a, piece by piece (a check of my own arithmetic on the family (19, 7) against (11, 11)).
import sys
from fractions import Fraction as F
import tail_lib as tl
N = tl.Numbers('circ', dict(tl.HYP))
nu, U = tl.HYP['nu'], tl.HYP['U']
for (y, z) in ((11, 11), (19, 7), (17, 9), (21, 5), (23, 3), (13, 13), (15, 11)):
    for m in (602, 1200, 3800):
        ub = lambda r: tl.HYP['u'][0] + tl.HYP['u'][1] / r
        pp = F(tl.PP(N, y, z), 2 ** (y + z)); bb = F(N.b[y] * N.b[z], 2 ** (y + z))
        npyz = N.NP[y + z]
        kz = min(F(1), F(2 * tl.M(z) + npyz, 2 ** (z + 1))); ky = min(F(1), F(2 * tl.M(y) + npyz, 2 ** (y + 1)))
        A = min(ub(m - z) * kz * tl.R(m, z), ub(m - y) * ky * tl.R(m, y))
        Fv = nu + A + (pp + U * bb) * tl.R(m, y + z)
        k, v = tl.even_row(N, (m - y - z, y, z))
        print('(%d,%d) m=%d: b(y)=%d os(y)=%d b(z)=%d os(z)=%d NP(y+z)=%d pp=%.6f Ubb=%.6f kz=%.4f ky=%.4f A=%.6f F=%.6f exact=%.6f' % (
            y, z, m, N.b[y], N.os[y], N.b[z], N.os[z], npyz, float(pp), float(U * bb), float(kz), float(ky), float(A), float(Fv),
            float(F(v, tl.M(m)))))
