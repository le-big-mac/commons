# Single rows and small numbers that the text and the author's account name, by my rule functions.
import sys
from fractions import Fraction as F
from lazy_c import *
path = sys.argv[1]
def six(fr):
    n = fr.numerator * 10 ** 6
    d = -((-n) // fr.denominator)
    return '%d.%06d' % (d // 10 ** 6, d % 10 ** 6)
def sixd(fr):
    n = fr.numerator * 10 ** 6
    d = n // fr.denominator
    return '%d.%06d' % (d // 10 ** 6, d % 10 ** 6)
T = TabLazy(path)
def row(m, sp, T=T):
    if m % 2 == 0:
        k, num = T.even_row(m, sp)
        return k, F(T.NP[m] + num, T.M[m]), None
    k, num, osn = T.odd_row(m, sp)
    return k, F(T.NU[m] + num, T.M[m]), F(T.NU[m] + osn, T.M[m])
for m, sp in [(601, (597, 3, 1)), (601, (599, 2)), (601, (599, 1, 1)), (201, (199, 1, 1)), (207, (202, 5)), (602, (598, 2, 2)), (602, (580, 11, 11)),
              (3800, (3598, 191, 11)), (10000, (9798, 191, 11)), (3800, (3778, 11, 11)), (10000, (9978, 11, 11)), (600, (574, 13, 13)), (206, (202, 2, 2))]:
    k, r, o = row(m, sp)
    print('%d %s kind %s: row %s (rounded up; down %s)%s' % (m, sp, k, six(r), sixd(r), '' if o is None else '; number of (O6) %s' % six(o)))
# (597,3,1) of 601: NU + (R5) alone, and the (O6) number
m = 601
print('601 (597,3,1): NU + (R5) alone:', six(F(T.NU[m] + T.R5(597, 3), T.M[m])))
# (599,2) of 601 without Remark O7 (the row's number) and with it
print('601 (599,2): b(2)*b(599) + NU:', six(F(T.NU[m] + T.b[2] * T.b[599], T.M[m])), '; b(2)*os(599) + NU:', six(F(T.NU[m] + T.b[2] * T.os[599], T.M[m])))
# os of the row (m-2,2) at every odd m 201..2001 without Remark O7: above 11/20?
cnt = 0; tot = 0
for m in range(203, 2002, 2):
    tot += 1
    if 20 * (T.NU[m] + T.b[2] * T.b[m - 2]) > 11 * T.M[m]: cnt += 1
print('odd m from 203 to 2001: the row (m-2,2) without Remark O7 above (11/20) M(m) at %d of %d sizes' % (cnt, tot))
# pp(11,11), limit of Ef(11,11)
PP = T.PP(11, 11)
lim = F(16281, 10 ** 6) + F(19011, 100000) + F(PP, 2 ** 22) + F(T.b[11] ** 2, 2 ** 22) / 4
print('PP(11,11) =', PP, 'pp =', float(F(PP, 2 ** 22)), 'beta_11^2 =', float(F(T.b[11] ** 2, 2 ** 22)), 'limit of Ef(11,11):', six(lim), '(down %s)' % sixd(lim))
# with nu = 1/50: the row (598,2,2) of 602
T2 = TabLazy(path, Consts(nu=F(1, 50)))
k, r, o = row(602, (598, 2, 2), T2)
print('602 (598,2,2) with nu = 1/50: row %s (down %s)' % (six(r), sixd(r)))
# exact rooms
print('rooms: 1/4 - Ef(11,11) at 602 is formed in p2; ubar(601) =', six(F(19011, 100000) + F(17, 20) / 601), 'ubar(201) =', six(F(19011, 100000) + F(17, 20) / 201))
# the planner's constant (W^2 + 2WV - V^2)/2 + U W^2
W, V, U = F(3, 4), F(11, 20), F(1, 4)
print('(W^2+2WV-V^2)/2 + U*W^2 =', (W * W + 2 * W * V - V * V) / 2 + U * W * W, float((W * W + 2 * W * V - V * V) / 2 + U * W * W))
# count of first splits 603..800
print('first splits of the sizes 603 to 800:', sum(sum(1 for _ in splits(m)) for m in range(603, 801)))
print('first splits of the sizes 201 to 602:', sum(sum(1 for _ in splits(m)) for m in range(201, 603)))
print('RESULT claims_c done')
