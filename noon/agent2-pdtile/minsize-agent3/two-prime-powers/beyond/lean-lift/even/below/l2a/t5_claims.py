# t5_claims.py -- test of the pieces of the hand estimates of part (P3), one by one, in exact arithmetic: each
# intermediate inequality on the numbers c and R that the text claims for a whole range is formed for every member of
# the range at the sizes given (and for the claims without m on a rectangle of class sizes).
# All quantities are quotients of the integers M: c_a c_b / c_(a+b) = M(a) M(b) / M(a+b), R(m,t) = M(m-t) 2^t / M(m).
# Compared exactly: a quotient p/q against a bound B (a fraction rounded up) as p <= B q.
# usage: t5_claims.py SIZE [SIZE ...]
import sys, time
from fractions import Fraction as F
import tail_lib as tl
import hand_lib as hl

M = tl.M
sq, TH = hl.sq, hl.THETA
res = {}


def chk(name, p, q, bound):
    """p/q <= bound ?  keeps the count, the failures and the largest quotient relative to the bound."""
    ok = p * bound.denominator <= bound.numerator * q
    r = res.setdefault(name, [0, 0, 0.0])
    r[0] += 1
    r[1] += (not ok)
    v = (p / q) / float(bound)
    if v > r[2]:
        r[2] = v


t0 = time.time()
# ---- claims without m ----
b52 = F(52, 103)
for x in range(2, 401, 2):
    for y in range(101, 1000, 2):
        chk('phi = c_x c_y / c_(x+y) <= 52/103 (x even >= 2, y odd >= 101)', M(x) * M(y), M(x + y), b52)
phi1 = sq(TH * (F(1, 102) + F(1, 31) + F(1, 102 * 31)))
for x in range(102, 601, 2):
    for y in range(31, 600, 2):
        chk('phi <= sqrt((2/pi)(1/102 + 1/31 + 1/3162)) (x even >= 102, y odd >= 31)', M(x) * M(y), M(x + y), phi1)
for z in range(101, 2000, 2):
    chk('c_z <= sqrt(2/(102 pi)) (z odd >= 101)', M(z), 2 ** z, sq(TH / 102))
for a in range(1, 300):
    for b in range(1, 300):
        chk('(F6) M(a) M(b) <= M(a+b)', M(a) * M(b), M(a + b), F(1))
r20, r40 = sq(F(20, 19)), sq(F(40, 39))
for m in [int(t) for t in sys.argv[1:]]:
    Mm = M(m)
    if m % 2 == 0:
        e4 = sq(TH * max(F(603, 202 * 400), F(9 * 603, 2 * 602 * 602)))
        g20 = sq(TH * F(603 * 10000, 475 * 602 * 602))
        g101 = sq(TH * F(603, 101 * 501))
        for c in range(202, m // 2 + 1, 2):
            chk('H2: c_a c_c / c_m <= sqrt((2/pi) 603/(202 400))', M(m - c) * M(c), Mm, sq(TH * F(603, 202 * 400)))
        for c in range(201, m // 2 + 1, 2):
            chk('H3: c_a c_c / c_m <= sqrt((2/pi) 603/(201 401))', M(m - c) * M(c), Mm, sq(TH * F(603, 201 * 401)))
        for q in range(1, m + 1, 2):                     # p even, q odd, p + q = m + 1
            p = m + 1 - q
            chk('H5: c_p c_q / c_m <= (1/2) sqrt(2 603/602)', M(p) * M(q), 2 * Mm, F(1, 2) * sq(F(2 * 603, 602)))
        for z in range(2, m // 3 + 1, 2):                # H4: three even classes, y + z >= 202
            chk('H4: R(m,z) <= sqrt(3/2) (z even <= m/3)', M(m - z) << z, Mm, sq(F(3, 2)))
        for s in range(202, 2 * m // 3 + 1, 2):
            chk('H4: c_x c_(y+z) / c_m <= e4 (y + z = s from 202 to 2m/3)', M(m - s) * M(s), Mm, e4)
        for y in range(102, m // 2, 2):
            chk('H4: c_y R(m,y) <= sqrt((2/pi) 603/(102 500)) (y even from 102 to m/2 - 1)', M(y) * M(m - y), Mm,
                sq(TH * F(603, 102 * 500)))
        for z in range(3, m // 2, 2):                    # H6: z the smaller odd class
            if z <= 99 and 20 * z < m:
                chk('H6a1: R(m,z) <= sqrt(20/19)', M(m - z) << z, Mm, r20)
                bnd = r20 * TH * sq(F(600, 401 * 792))
                for x in range(max(2, 201 - z + (201 - z) % 2), m - 2 * z + 1, 2):
                    y = m - z - x
                    if y < max(z, 202 - z):
                        break
                    chk('H6a1: c_x c_y c_z / c_m <= sqrt(20/19) (2/pi) sqrt(600/(401 792))', M(x) * M(y) * M(z), Mm, bnd)
            elif z <= 99:
                chk('H6b1: c_z R(m,z) <= g20', M(z) * M(m - z), Mm, g20)
                for x in range(max(2, 201 - z + (201 - z) % 2), m - 2 * z + 1, 2):
                    chk('H6b1: R(m,x) <= sqrt(10)', M(m - x) << x, Mm, sq(F(10)))
            elif 40 * z < m:
                chk('H6a2: R(m,z) <= sqrt(40/39)', M(m - z) << z, Mm, r40)
            else:
                chk('H6b2: c_z R(m,z) <= sqrt((2/pi) 603/(101 501))', M(z) * M(m - z), Mm, g101)
                for x in (2, 4, m - 2 * z - (m % 2), max(2, (m - 2 * z) // 2 * 2 - 2)):
                    if 2 <= x <= m - 2 * z and x % 2 == 0:
                        chk('H6b2: R(m,x) <= sqrt(20)', M(m - x) << x, Mm, sq(F(20)))
    else:
        rho1 = sq(F(3 * 602, 2 * 601))
        e3 = sq(TH * max(F(602, 202 * 399), F(9 * 602, 2 * 601 * 601)))
        e4o = sq(TH * max(F(602, 201 * 400), F(9 * 602, 2 * 601 * 601)))
        for c in range(201, m // 2 + 1):
            chk('J2: c_a c_c / c_m <= sqrt((2/pi) 602/(201 400))', M(m - c) * M(c), Mm, sq(TH * F(602, 201 * 400)))
        for z in range(2, m // 3 + 1):
            chk('J3, J4a: R(m,z) <= sqrt(3 602/(2 601)) (z <= m/3)', M(m - z) << z, Mm, rho1)
        for s in range(202, 2 * m // 3 + 1, 2):
            chk('J3: c_x c_(y+z) / c_m <= e3 (y + z = s even from 202 to 2m/3)', M(m - s) * M(s), Mm, e3)
        for y in range(101, (m - 3) // 2 + 1, 2):
            chk('J3: c_y R(m,y) <= sqrt((2/pi) 602/(101 500))', M(y) * M(m - y), Mm, sq(TH * F(602, 101 * 500)))
        for s in range(201, 2 * m // 3 + 1):
            chk('J4: c_L c_s / c_m <= e4o (s from 201 to 2m/3)', M(m - s) * M(s), Mm, e4o)
        for z in range(m // 3 + 1, m // 2 + 1):
            if z % 2 == 0:
                chk('J4b: c_z R(m,z) <= sqrt((2/pi) 9 602/(2 601^2)) (z even, m/3 < z < m/2)', M(z) * M(m - z), Mm,
                    sq(TH * F(9 * 602, 2 * 601 * 601)))
        for x in range(1, m // 3 + 1, 2):
            chk('J4b: R(m,x) <= sqrt(3 602/(2 601)) (x odd < m/3)', M(m - x) << x, Mm, rho1)
        for q in range(4, (m + 1) // 2 + 1, 2):          # p + q = m + 1, both even
            p = m + 1 - q
            chk('J5: c_p c_q / c_m <= sqrt((2/pi) 603/(4 598)) (q even >= 4)', M(p) * M(q), 2 * Mm, sq(TH * F(603, 4 * 598)))
        chk('J5: Z(m-1)/M(m) <= 602/1202', M(m - 1), Mm, F(602, 1202))
        for q in range(1, (m + 1) // 2 + 1):
            p = m + 1 - q
            chk('J5: c_p c_q / c_m <= 1 (p + q = m + 1)', M(p) * M(q), 2 * Mm, F(1))
print('sizes %s; %.1f s' % (' '.join(sys.argv[1:]), time.time() - t0))
bad = 0
for name in sorted(res):
    n, f, v = res[name]
    bad += f
    print('  %-86s %8d formed, %d fail; largest (quotient / bound) = %.6f' % (name, n, f, v))
print('claims that failed somewhere: %d' % bad)
