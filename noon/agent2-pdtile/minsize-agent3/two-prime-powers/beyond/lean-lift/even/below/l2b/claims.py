# claims.py -- the side numbers that the text quotes and that no other output holds (exact fractions, rounded up)
from l2lib import *

T = load('circ', maxsize=602)
m = 601
u = Fr(T.NU[m], T.M[m])
k, n, o = odd_row(T, (597, 3, 1))
print('601, row (597,3,1): row number %s; number of (O6) %s  (bound for os 0.55)' % (dec(Fr(T.NU[m] + n, T.M[m])), dec(Fr(T.NU[m] + o, T.M[m]))))
r5 = R5(T, 597, 3)
print('601, row (597,3,1): NU + (R5) alone %s' % dec(Fr(T.NU[m] + r5, T.M[m])))
k, n, o = odd_row(T, (599, 2))
print('601, row (599,2): row number %s; with Remark O7 %s' % (dec(Fr(T.NU[m] + n, T.M[m])), dec(Fr(T.NU[m] + o, T.M[m]))))
# the limit of the family (11,11) of Ef
pp = Fr(PP(T, 11, 11), 1 << 22); bb = Fr(T.b[11] * T.b[11], 1 << 22)
print('pp(11,11) = %s (PP(11,11) = %d), beta_11^2 = %s' % (dec(pp, 7), PP(T, 11, 11), dec(bb, 7)))
print('limit of Ef (11,11): nu + 0.190110 + pp(11,11) + beta_11^2/4 = %s' % dec(T.nu + T.uA + pp + bb / 4))
print('the family (11,11) at 602: nu + ubar(591)*R(602,11) + (pp + beta^2/4)*R(602,22) = %s' % dec(Fam(T, 602).Ef(11, 11)))
# beta bound with Ubar = 0.2442
PI = Fr(314159, 100000)
print('(1 + 0.2392)*sqrt(2/pi) < %s' % dec(Fr(12392, 10000) * sqrt_up(2 / PI), 5))
print('(5/4)*sqrt(2/pi) < %s; (3/4)*sqrt(2/pi) < %s' % (dec(Fr(5, 4) * sqrt_up(2 / PI), 5), dec(Fr(3, 4) * sqrt_up(2 / PI), 5)))
# the integer row (598,2,2) of 602 with nu = 0.02 (the planner's heavy-hyp-L-wide.out has 0.21772)
T2 = load('circ', maxsize=602, nu=Fr(1, 50))
k, n = even_row(T2, (598, 2, 2))
print('602, row (598,2,2) with nu = 1/50: %s (not rounded up: %.6f)' % (dec(Fr(T2.NP[602] + n, T2.M[602])), float(Fr(T2.NP[602] + n, T2.M[602]))))
k, n = even_row(T, (598, 2, 2))
print('602, row (598,2,2) with nu = 0.016281: %s' % dec(Fr(T.NP[602] + n, T.M[602])))
# the two terms of the minima G
for m0, s0 in ((602, 202), (602, 201), (601, 202), (601, 201)):
    a, b = s0 * (m0 - s0), Fr(2 * m0 * m0, 9)
    print('G(%d,%d): s0*(m0-s0) = %d, 2*m0^2/9 = %s, G = %s' % (m0, s0, a, dec(b, 1), dec(min(Fr(a), b) / (m0 + 1), 3)))
# ubar at the sizes used
for r in (201, 451, 571, 591, 601, 1919):
    print('ubar(%d) = %s' % (r, dec(T.uA + T.uB / r)))
print('RESULT: claims printed')
