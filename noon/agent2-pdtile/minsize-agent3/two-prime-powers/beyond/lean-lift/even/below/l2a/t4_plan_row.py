# t4_plan_row.py -- test against the planner's sparse-3.out: the row (9788, 201, 11) of 10000 with the planner's
# constants of that run (U = 2531/10000, W = 18/25, V = 13/25, nu = 3281/100000); the planner has 0.23107 there, with
# u(r) = U(r)/M(r) from the weights where I take ubar(r).  Also II alone at (9674, 163, 163) (the planner: 0.19175).
from fractions import Fraction as F
import tail_lib as tl

hyp = {'nu': F(3281, 100000), 'U': F(2531, 10000), 'W': F(18, 25), 'V': F(13, 25), 'u': tl.HYP['u']}
N = tl.Numbers('circ', hyp)
m = 10000
sp = (9788, 201, 11)
k, v = tl.even_row(N, sp)
print('row %s of %d with the planner\'s thin constants: kind %s, number / Z(m) = %.5f (the planner: 0.23107)' % (
    sp, m, k, float(F(v, tl.M(m)))))
X, Y, Zc = 9674, 163, 163
ii = tl.two_mixed(N.gNU(X + Y), N.gNU(X + Zc), N.gNP(Y + Zc), X, Y, Zc)
print('II alone at (9674, 163, 163): %.5f (the planner: 0.19175)' % float(F(ii, tl.M(m))))
hyp2 = dict(tl.HYP); hyp2['nu'] = F(1, 50)
N2 = tl.Numbers('circ', hyp2)
for mm, sp in ((600, (596, 2, 2)), (600, (598, 2)), (600, (595, 5)), (600, (398, 172, 30)), (600, (582, 9, 9)), (600, (398, 193, 9)),
               (600, (398, 202)), (600, (399, 201))):
    k, v = tl.even_row(N2, sp)
    print('row %s of %d with nu = 1/50 (wide): %.5f' % (sp, mm, float(F(v, tl.M(mm)))))
