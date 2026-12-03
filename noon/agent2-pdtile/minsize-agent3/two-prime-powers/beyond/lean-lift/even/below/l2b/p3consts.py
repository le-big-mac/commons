# p3consts.py -- part (P3): the constants of the table that the hand estimates take (the largest b/Z, b/M,
# os/M over the sizes up to 200) and the final arithmetic of each estimate, in exact fractions with every
# square root rounded UP and pi taken from below (3.14159).
# usage: p3consts.py which [nu=a/b] [uB=a/b]
import sys
from l2lib import *

which = sys.argv[1]
kw = {}
for a in sys.argv[2:]:
    if a.startswith('nu='):
        kw['nu'] = Fr(a[3:])
    if a.startswith('uB='):
        kw['uB'] = Fr(a[3:])
    if a.startswith('U='):
        kw['Ubar'] = Fr(a[2:])
T = load(which, maxsize=602, **kw)
nu, U, W, V = T.nu, T.Ubar, T.Wbar, T.Vbar
PI = Fr(314159, 100000)


def ub(r):
    return T.uA + T.uB / r


th = max((Fr(T.b[r], T.Z[r]), r) for r in range(2, 201, 2))
ws = max((Fr(T.b[r], T.M[r]), r) for r in range(1, 200, 2))
vs = max((Fr(T.os[r], T.M[r]), r) for r in range(1, 200, 2))
print('# P3 constants; table %s; nu = %s, Ubar = %s, ubar(r) = %s + %s/r' % (which, nu, U, T.uA, T.uB))
print('largest b(r)/Z(r), even r <= 200: %s at r = %d' % (dec(th[0]), th[1]))
print('largest b(r)/M(r), odd r <= 199: %s at r = %d' % (dec(ws[0]), ws[1]))
print('largest os(r)/M(r), odd r <= 199: %s at r = %d' % (dec(vs[0]), vs[1]))
thS = max(th[0], 1 + U); wS = max(ws[0], W); vS = max(vs[0], V)
assert vS <= wS
print('theta* = %s, w* = %s, v* = %s (over all sizes: the table up to 200, the hypothesis beyond)' % (dec(thS), dec(wS), dec(vS)))
# the table's numbers of the sizes up to 200 against the constants of the theorem (information)
ex = [r for r in range(2, 201, 2) if Fr(T.b[r], T.Z[r]) > 1 + U]
exw = [r for r in range(1, 200, 2) if Fr(T.b[r], T.M[r]) > W]
exv = [r for r in range(1, 200, 2) if Fr(T.os[r], T.M[r]) > V]
print('even r <= 200 with O(r) > Ubar*Z(r):', ex)
print('odd r <= 199 with b(r) > Wbar*M(r):', exw)
print('odd r <= 199 with os(r) > Vbar*M(r):', exv)
K3 = (wS * wS + 2 * wS * vS - vS * vS) / 2 + (thS - 1) * wS * wS
print('K3 = (w*^2 + 2 w* v* - v*^2)/2 + (theta* - 1) w*^2 = %s' % dec(K3))


def K(n0, c0):
    "c_a c_c / c_(a+c) < K for a >= c >= c0, a + c >= n0 >= 2 c0"
    assert n0 >= 2 * c0
    return sqrt_up(Fr(2 * (n0 + 1)) / (PI * c0 * (n0 - c0)))


def G(m0, s0):
    "p (q + r)/(m + 1) >= G for p >= q >= r, p + q + r = m >= m0, q + r >= s0"
    assert 3 * s0 <= 2 * m0
    return min(Fr(s0 * (m0 - s0)), Fr(2 * m0 * m0, 9)) / (m0 + 1)


def K3c(m0, s0):
    return sqrt_up(2 / (PI * G(m0, s0)))


res = []


def show(name, val, bound, bname):
    ok = val <= bound
    res.append(ok)
    print('%-8s %s <= %s = %s : %s   (room %s)' % (name, dec(val), bname, dec(bound), 'holds' if ok else 'FAILS', dec(bound - val) if ok else '-'))


print('--- even m >= 602, rows that are not heavy; unit Z(m); bound Ubar')
show("(b')", nu + ((1 + U) ** 2 - 1) * K(602, 202), U, 'Ubar')
show("(c')", nu + (W * W + 2 * W * V - V * V) / 2 * K(602, 201), U, 'Ubar')
show("(d')", nu + max(Fr(1), (1 + U) * thS * thS - 1) * K3c(602, 202) + nu * (3 + sqrt_up(Fr(3, 2))), U, 'Ubar')
show("(e')", nu + (1 + nu) * ub(201) * K(603, 201), U, 'Ubar')
r2019 = sqrt_up(Fr(20, 19))
show("(f')1", nu + ub(201) * sqrt_up(Fr(800 * 603) / (19 * PI * 602 * 602)) + nu * sqrt_up(Fr(10)) + K3 * K3c(602, 201), U, 'Ubar')
show("(f')2a", nu + ub(571) * r2019 + K3 * Fr(3, 8) * sqrt_up(Fr(2 * 573) / (PI * 101 * 471)) * r2019, U, 'Ubar')
show("(f')2b", nu + ub(201) * sqrt_up(Fr(2 * 2021) / (PI * 201 * 1819)) + nu * r2019
     + K3 * Fr(1, 2) * sqrt_up(2 / (102 * PI)) * sqrt_up(Fr(2021 * 10, 9 * 2020)), U, 'Ubar')
old2b = nu + ub(1919) * r2019 + K3 * Fr(1, 2) * sqrt_up(2 / (102 * PI)) * sqrt_up(Fr(2021 * 10, 9 * 2020))
print("         ((f')2b in its first form, with II <= ubar(1919)*sqrt(20/19) from (R6): %s; not used)" % dec(old2b))
print('--- odd m >= 601, rows that are not heavy; unit M(m); bound Vbar (so Wbar as well)')
show("(O2')", ub(601) + (1 + U) * W * K(601, 201), V, 'Vbar')
show("(O3')", ub(601) + (1 + W * wS * wS) * K3c(601, 202) + nu * (3 + sqrt_up(Fr(3 * 602, 2 * 601))), V, 'Vbar')
IIa = ub(451) * sqrt_up(Fr(4 * 602, 3 * 601))
IIb = ub(201) * sqrt_up(Fr(32 * 602) / (3 * PI * 601 * 601)) + nu * sqrt_up(Fr(2 * 602, 601))
print('         (O4\'): II <= %s (z <= m/4) or %s (z > m/4)' % (dec(IIa), dec(IIb)))
show("(O4')", ub(601) + max(IIa, IIb) + thS * thS * wS * K3c(601, 201), V, 'Vbar')
show("(O5')", ub(601) + (1 + nu) ** 2 * K(602, 201), V, 'Vbar')
print('--- the rows (m), (m-1,1): nu <= Ubar: %s; ubar(201) = %s <= Vbar: %s' % (nu <= U, dec(ub(201)), ub(201) <= V))
res.append(nu <= U); res.append(ub(201) <= V)
# (1 + Ubar)*sqrt(2/pi) < 1
c = (1 + U) * sqrt_up(2 / PI)
print('(1 + Ubar)*sqrt(2/pi) < %s' % dec(c, 5)); res.append(c < 1)
print('RESULT:', 'every estimate of (P3) holds' if all(res) else 'AN ESTIMATE FAILS')
