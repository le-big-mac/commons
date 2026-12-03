# d_room.py -- part (D): how far the numbers may move.  Exact fractions; printed with six decimals.
# usage: d_room.py circ|star
import sys
from fractions import Fraction as F
import tail_lib as tl
import hand_lib as hl

which = sys.argv[1]
N = tl.Numbers(which, dict(tl.HYP))
nu, U = tl.HYP['nu'], tl.HYP['U']
con = hl.constants(nu)
print('# statement %s' % which)
# the family (11, 11) of F6a: nu + ubar(m-11) k R(m,11) + (pp + U beta^2) R(m,22)
pp = F(tl.PP(N, 11, 11), 2 ** 22)
b2 = F(N.b[11] ** 2, 2 ** 22)
k = min(F(1), F(2 * tl.M(11) + N.NP[22], 2 ** 12))
print('family (11,11): PP(11,11)/2^22 = %.7f, b(11)^2/2^22 = %.7f, k_11 = %s' % (float(pp), float(b2), k))
for m in (602, 3800, 10000):
    ub = hl.ubar(m - 11)
    A = ub * k * tl.R(m, 11)
    Fv = nu + A + (pp + U * b2) * tl.R(m, 22)
    print('  m = %d: F = %.6f; room to 1/4: %.6f; nu may be at most %.6f; the least U with F <= U: %.6f; '
          'the constant term of ubar may grow by %.6f, the 0.85 by %.2f' % (
              m, float(Fv), float(U - Fv), float(nu + U - Fv),
              float((nu + A + pp * tl.R(m, 22)) / (1 - b2 * tl.R(m, 22))),
              float((U - Fv) / (k * tl.R(m, 11))), float((U - Fv) * (m - 11) / (k * tl.R(m, 11)))))
uinf = F(190110, 1000000)
for Ux, name in ((U, '1/4'), (F(253314, 1000000), '0.253314')):
    print('  limit of the family (11,11) (every R -> 1, ubar -> 0.190110): nu + 0.190110 + pp + U b2 <= U for U = %s iff nu <= %.6f'
          % (name, float(Ux * (1 - b2) - pp - uinf)))
print('hand constants: room, and the largest nu for which the constant stays within its bound (all else fixed)')
for name, coef in (('H4', 1 + 2 * hl.sq(F(3, 2)) + hl.sq(hl.THETA * F(603, 102 * 500))), ('H5', F(1)), ('H6a1', F(1)),
                   ('H6a2', F(1)), ('H6b1', 1 + hl.sq(F(10))), ('H6b2', 1 + hl.sq(F(20)))):
    room = hl.UB - con[name]
    print('  %-5s room %.6f, coefficient of nu %.4f: nu <= %.6f' % (name, float(room), float(coef), float(nu + room / coef)))
print('hand constants: how far the constant term 0.190110 of ubar may grow (all else fixed): H6a1 %.6f, H6a2 %.6f, J4a %.6f' % (
    float((hl.UB - con['H6a1']) / hl.sq(F(20, 19))), float((hl.UB - con['H6a2']) / hl.sq(F(40, 39))),
    float((hl.VB - con['J4a']) / (1 + hl.sq(F(3 * 602, 2 * 601))))))
print('hand constants: how far the 0.85 of Lemma Uo may grow (all else fixed)')
r20 = hl.sq(F(20, 19)); r40 = hl.sq(F(40, 39)); rho1 = hl.sq(F(3 * 602, 2 * 601))
for name, tgt, coef in (('H6a1', hl.UB, r20 / 573), ('H6a2', hl.UB, r40 / 3941), ('J4a', hl.VB, F(1, 601) + rho1 / 401),
                        ('J5o1', hl.WB, F(1, 601))):
    room = tgt - con[name]
    print('  %-5s room %.6f, per unit of the constant %.6f: 0.85 may grow by %.2f' % (name, float(room), float(coef), float(room / coef)))
print('  U5 (ubar(201) <= 6/25): 0.85 may grow to %.2f' % float((hl.U1 - uinf) * 201))
