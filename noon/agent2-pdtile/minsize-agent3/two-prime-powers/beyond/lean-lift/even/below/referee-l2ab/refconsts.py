# refconsts.py -- referee: (U0)-(U6) on the table; the eighteen constants in exact fractions with every root rounded up;
# the lists of the plan's I9; (5/4) sqrt(2/pi).
from fractions import Fraction as F
import reflib as rl
from reflib import M, Z, ubar, sq_up, up6

T = rl.Tab()
ev = list(range(2, 201, 2)); od = list(range(1, 200, 2)); od3 = list(range(3, 200, 2))


def top(pairs):
    r, v = max(pairs, key=lambda t: t[1])
    return '%.6f at %d' % (float(v), r)


print('(1) the uniform constants on the table, comparisons in integers')
u0 = all(T.tb[r] >= Z(r) for r in ev)
u1 = all(4 * (T.tb[r] - Z(r)) <= Z(r) for r in ev)
u2 = all(5 * T.tb[r] <= 4 * M(r) for r in od)
u3 = all(5 * T.tos[r] <= 3 * M(r) and T.tos[r] <= T.tb[r] for r in od3)
u4 = all(40 * T.tNP[r] <= Z(r) for r in ev)
u5 = all(25 * T.tNUo[r] <= 6 * M(r) for r in od)
od101 = list(range(101, 200, 2))
u6 = all(4 * T.tb[r] <= 3 * M(r) and 20 * T.tos[r] <= 11 * M(r) for r in od101)
print(' U0', u0)
print(' U1', u1, 'largest O/Z', top([(r, F(T.tb[r] - Z(r), Z(r))) for r in ev]))
print(' U2', u2, 'largest b/M odd', top([(r, F(T.tb[r], M(r))) for r in od]), 'equality at',
      [r for r in od if 5 * T.tb[r] == 4 * M(r)])
print(' U3', u3, 'largest os/M', top([(r, F(T.tos[r], M(r))) for r in od3]))
print(' U4', u4, 'largest NP/Z', top([(r, F(T.tNP[r], Z(r))) for r in ev]))
print(' U5', u5, 'largest NU/M odd', top([(r, F(T.tNUo[r], M(r))) for r in od]))
print(' U6', u6, 'largest b/M 101..199', top([(r, F(T.tb[r], M(r))) for r in od101]), 'largest os/M 101..199',
      top([(r, F(T.tos[r], M(r))) for r in od101]))
# the least odd r0 from which (U6) holds on the table at every larger odd size
bad_b = [r for r in od if 4 * T.tb[r] > 3 * M(r)]
bad_os = [r for r in od3 if 20 * T.tos[r] > 11 * M(r)]
print(' b(r) > (3/4)M(r) at odd r =', bad_b)
print(' os(r) > (11/20)M(r) at odd r =', bad_os)
# even NU: Z + NP <= (41/40) Z follows from U4; os(r) <= O(r) for odd table sizes is in u3
# above 200
nu = rl.NUF
print(' above 200: nu <= 1/40:', nu <= F(1, 40), '; ubar(201) =', float(ubar(201)), '<= 6/25:', ubar(201) <= F(6, 25),
      '; 3/4 <= 4/5, 11/20 <= 3/5, 11/20 <= 3/4')
assert u0 and u1 and u2 and u3 and u4 and u5 and u6

print('(2) the eighteen constants (my own formulas; 2/pi and every root rounded up)')
TH = F(636619773, 10 ** 9)          # 2/pi < 0.636619773
from math import pi
assert 2 / pi < 0.636619773 - 1e-10
sq = sq_up
c = {}
K1 = F(4, 5) ** 2 - (F(4, 5) - F(3, 5)) ** 2 / 2 + F(1, 4) * F(4, 5) ** 2
K2 = F(3, 4) ** 2 - (F(3, 4) - F(11, 20)) ** 2 / 2 + F(1, 4) * F(3, 4) ** 2
KB = F(3, 4) ** 2 - (F(3, 4) - F(11, 20)) ** 2 / 2
print(' K1 =', K1, float(K1), ' K2 =', K2, float(K2), ' KB =', KB, float(KB), ' 0.62 =',
      F(4, 5) ** 2 - (F(4, 5) - F(3, 5)) ** 2 / 2)
c['H1'] = nu
c['H5'] = nu + F(41, 40) * F(6, 25) * F(1, 2) * sq(F(2 * 603, 602))
c['H2'] = nu + F(9, 16) * sq(TH * F(603, 202 * 400))
c['H3'] = nu + KB * sq(TH * F(603, 201 * 401))
c['H4'] = nu + sq(TH * max(F(603, 202 * 400), F(9 * 603, 2 * 602 ** 2))) + nu * (
    2 * sq(F(3, 2)) + sq(TH * F(603, 102 * 500)))
c['H6a1'] = nu + ubar(573) * sq(F(20, 19)) + K1 * sq(F(20, 19)) * TH * sq(F(600, 401 * 792))
c['H6b1'] = nu * (1 + sq(F(10))) + (ubar(201) + K1 * sq(TH * (F(1, 102) + F(1, 31) + F(1, 102 * 31)))) * sq(
    TH * F(603 * 400, 19 * 602 ** 2))
phi2 = max(F(52, 103), sq(TH * (F(1, 4) + F(1, 101) + F(1, 404))))
print(' phi for H6a2: max(52/103 = %.6f, F4 bound for x >= 4 = %.6f)' % (
    float(F(52, 103)), float(sq(TH * (F(1, 4) + F(1, 101) + F(1, 404))))))
c['H6a2'] = nu + ubar(3941) * sq(F(40, 39)) + K2 * phi2 * sq(TH / 102) * sq(F(40, 39))
c['H6b2'] = nu * (1 + sq(F(20))) + (ubar(201) + K1) * sq(TH * F(603, 101 * 501))
u601 = ubar(601)
c['J1'] = u601
c['J2'] = u601 + F(5, 4) * F(3, 4) * sq(TH * F(602, 201 * 400))
e3 = sq(TH * max(F(602, 202 * 399), F(9 * 602, 2 * 601 ** 2)))
rho = sq(F(3 * 602, 2 * 601))
c['J3'] = u601 + (1 + F(4, 5) ** 3) * e3 + nu * (F(7, 4) * rho + sq(TH * F(602, 101 * 500)))
e4 = sq(TH * max(F(602, 201 * 400), F(9 * 602, 2 * 601 ** 2)))
c['J4a'] = u601 + ubar(401) * rho + F(5, 4) * e4
c['J4b'] = u601 + ubar(201) * sq(TH * F(9 * 602, 2 * 601 ** 2)) + nu * rho + F(5, 4) * e4
c['J5ee'] = u601 + F(6, 25) ** 2
c['J5o1'] = u601 + (1 + nu) * F(602, 1202)
c['J5o3'] = u601 + (1 + nu) * F(41, 40) * sq(TH * F(603, 4 * 598))
c['J5os'] = u601 + ((1 + nu) * F(41, 40) - 1)
text = dict(H1='0.016281', H5='0.190374', H2='0.055053', H3='0.053721', H4='0.126615', H6a1='0.234996',
            H6b1='0.115920', H6a2='0.236625', H6b2='0.173957', J1='0.191525', J2='0.256251', J3='0.332345',
            J4a='0.513526', J4b='0.311283', J5ee='0.249125', J5o1='0.700511', J5o3='0.608832', J5os='0.233213')
tgt = {}
for k in c:
    tgt[k] = F(1, 4) if k[0] == 'H' else (F(3, 4) if k in ('J5o1', 'J5o3') else F(11, 20))
alls = True
for k in text:
    u = up6(c[k])
    mine = '%d.%06d' % (u // 10 ** 6, u % 10 ** 6)
    same = (mine == text[k])
    alls &= same and c[k] <= tgt[k]
    print(' %-5s mine %s  text %s  %s   <= %s: %s' % (k, mine, text[k], 'same' if same else 'DIFFERS', tgt[k], c[k] <= tgt[k]))
print(' all eighteen equal to the text at six places (rounded up) and within their bounds:', alls)
print(' (5/4) sqrt(2/pi) <=', float(F(5, 4) * sq(TH)), '< 0.997356:', F(5, 4) * sq(TH) < F(997356, 10 ** 6))

print('(3) the plan\'s I9: factor (PP(y,z) + (1/4) b(y) b(z))/(M(y) M(z)), shares of the table up to 199, (3/4, 11/20) above')


def sh(r):
    if r <= 200:
        return F(T.tb[r], M(r)), F(T.tos[r], M(r))
    return F(3, 4), F(11, 20)


def fac(y, z):
    by, sy = sh(y); bz, sz = sh(z)
    return by * bz - (by - sy) * (bz - sz) / 2 + F(1, 4) * by * bz


# every pair of odd classes y >= z >= 3 with y + z >= 202, y <= 201 (201 stands for every y above 200)
tot = 0; above = []
for z in range(3, 202, 2):
    for y in range(max(z, 202 - z), 202, 2):
        if y % 2 == 0:
            continue
        tot += 1
        k = fac(y, z)
        if k > F(69, 100):
            above.append((float(k), y, z))
above.sort(reverse=True)
print(' pairs formed (all odd y >= z >= 3, y + z >= 202, y <= 201):', tot, '; above 0.69:', len(above))
print(' the pairs above 0.69:', [(y, z, round(k, 6)) for k, y, z in above])
print(' largest factor over all these pairs: %.6f; below 0.78: %s' % (above[0][0] if above else 0, all(k < 0.78 for k, _, _ in above)))
# the author's 390 pairs
tot2 = 0; ab2 = []
for z in range(3, 200, 2):
    for y in sorted(set([max(z, 202 - z), max(z, 202 - z) + 2, 199, 201])):
        if y < z or y % 2 == 0 or y + z < 202:
            continue
        tot2 += 1
        if fac(y, z) > F(69, 100):
            ab2.append((y, z, round(float(fac(y, z)), 6)))
print(' the author\'s sample:', tot2, 'pairs; above 0.69:', ab2)
# both classes at least 101: factor against 0.683125
mx = max(((fac(y, z), y, z) for z in range(101, 202, 2) for y in range(z, 202, 2)), key=lambda t: t[0])
print(' both >= 101: largest factor %.6f at (%d, %d); <= 1093/1600: %s' % (float(mx[0]), mx[1], mx[2], mx[0] <= K2))
