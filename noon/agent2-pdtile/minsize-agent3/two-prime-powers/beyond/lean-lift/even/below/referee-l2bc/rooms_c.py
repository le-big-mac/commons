# The rooms of the estimates of (P3) and of the family (11,11), rounded DOWN and UP at six places.
from math import isqrt
from fractions import Fraction as F
PI_LO = F(314159, 100000)        # the author's pi
PI_HI = F(314160, 100000)
def rt_up(fr, P=10 ** 15):
    n = fr.numerator * P * P; d = fr.denominator
    q = -((-n) // d); s = isqrt(q)
    if s * s < q: s += 1
    return F(s, P)
def rt_dn(fr, P=10 ** 15):
    return F(isqrt(fr.numerator * P * P // fr.denominator), P)
def dn(fr):
    n = fr.numerator * 10 ** 6 // fr.denominator
    return '0.%06d' % n
def up(fr):
    n = -((-fr.numerator * 10 ** 6) // fr.denominator)
    return '0.%06d' % n
nu = F(16281, 10 ** 6); U = F(1, 4)
def ub(r): return F(19011, 100000) + F(17, 20) / r
w = F(4, 5); th = F(5, 4)
for name, v in (('v* = 0.584457', F(584457, 10 ** 6)),):
    K3 = (w * w + 2 * w * v - v * v) / 2 + (th - 1) * w * w
    # upper value of the estimate (roots up, pi from below) and a lower value (roots down, pi from above)
    hi = nu + ub(571) * rt_up(F(20, 19)) + K3 * F(3, 8) * rt_up(F(2 * 573) / (PI_LO * 101 * 471)) * rt_up(F(20, 19))
    lo = nu + ub(571) * rt_dn(F(20, 19)) + K3 * F(3, 8) * rt_dn(F(2 * 573) / (PI_HI * 101 * 471)) * rt_dn(F(20, 19))
    print("(f')2a: the estimate lies between %s and %s (nine places: %.9f, %.9f); its room 1/4 - estimate lies between %.9f and %.9f; rounded down %s, rounded up %s"
          % (dn(lo), up(hi), float(lo), float(hi), float(U - hi), float(U - lo), dn(U - hi), up(U - hi)))
    hi2 = nu + ub(201) * rt_up(F(2 * 2021) / (PI_LO * 201 * 1819)) + nu * rt_up(F(20, 19)) + K3 * F(1, 2) * rt_up(F(2) / (102 * PI_LO)) * rt_up(F(10, 9) * F(2021, 2020))
    print("(f')2b: estimate %.9f; room %.9f; rounded down %s, rounded up %s" % (float(hi2), float(U - hi2), dn(U - hi2), up(U - hi2)))
    hi3 = nu + ub(1919) * rt_up(F(20, 19)) + K3 * F(1, 2) * rt_up(F(2) / (102 * PI_LO)) * rt_up(F(10, 9) * F(2021, 2020))
    print("(f')2b first form: estimate %.9f; room %.9f; rounded down %s, rounded up %s" % (float(hi3), float(U - hi3), dn(U - hi3), up(U - hi3)))
print('RESULT rooms_c done')
