# single checks of numbers of the text's parts 0, 3.4, 5 and 7 (referee's own)
import sys, time, json
from fractions import Fraction as Fr
sys.path.insert(0, '/home/agent3/lean/lift-check/even/below/referee-l2ac')
import rl_rules2 as L
from rl_rules2 import M, Z

what = sys.argv[1:]
CIRC = '/home/agent3/lean/lift-check/even/below/t200/numbers-200-circ.tsv'
t0 = time.time()
N, head, tab = L.table_numbers(path=CIRC)
NU_ = Fr(16281, 10 ** 6)


def d6(num, den=1, mode='near'):
    v = Fr(num, den)
    return L.dec6(v.numerator, v.denominator, mode)


def R(m, t):
    return Fr(M(m - t) << t, M(m))


def ub(r, c=Fr(85, 100)):
    return Fr(190110, 10 ** 6) + c / r


if 'a' in what:
    # 1. the row (199, 2) of 201 and (201, 2) of 203, with and without Remark O7
    for m in (201, 203, 205):
        k, num, o6 = L.row_odd(N, m, (m - 2, 2))
        print('row', (m - 2, 2), 'of', m, ': number', d6(num, M(m)), ' (O6) with Remark O7', d6(o6, M(m)),
              ' number above 11/20:', 20 * num > 11 * M(m))
    # 2. odd m from 201 to 600: the largest row with a class of one element other than (m-2,1,1); and rows without
    best = None
    best2 = None
    for m in range(201, 601, 2):
        Mm = M(m)
        for c in range(2, (m - 1) // 2 + 1):
            sp = (m - 1 - c, c, 1)
            k, num, o6 = L.row_odd(N, m, sp)
            if best is None or num * best[1] > best[0] * Mm:
                best = (num, Mm, m, sp)
    print('odd m 201..600, rows (a, c, 1) with c >= 2: largest number', d6(best[0], best[1]), 'at', best[3], 'of', best[2])
    # 3. the signs of the constants of part 3.4
    bad = []
    be = lambda t: Fr(N.b[t], 2 ** t)
    ze = lambda t: Fr(Z(t), 2 ** t)
    for c in range(2, 201, 2):
        if Fr(5, 4) * be(c) - ze(c) < 0:
            bad.append(('F2', c))
    for z in range(2, 101, 2):
        for y in range(z, 201 - z, 2):
            if ze(y + z) - 2 * ze(y) * ze(z) + Fr(5, 4) * be(y) * be(z) < 0:
                bad.append(('F4', y, z))
            if ze(y + z) - ze(y) * ze(z) < 0:
                bad.append(('F4 E', y, z))
    for z in range(3, 101, 2):
        for y in range(z, 201 - z, 2):
            if Fr(Z(y + z), 2 ** (y + z)) - 2 * Fr(M(y) * M(z), 2 ** (y + z)) < 0:
                bad.append(('G3', y, z))
    for t in range(3, 200, 2):
        if N.os[t] > N.b[t]:
            bad.append(('os', t))
    print('constants of part 3.4 with a negative sign:', bad)
    # 4. test 1's four numbers against the file
    print('file: X(198)', tab[198][3], tab[198][4], ' X(200)', tab[200][3], tab[200][4])
    print('file: b(199)', tab[199][3], tab[199][4], ' os(199)', tab[199][7], tab[199][8])
    # 5. the factor of the plan's I9 at (201, 25)
    y, z = 201, 25
    f = Fr(L.PP(N, y, z) + Fr(1, 4) * N.B(y) * N.B(z), M(y) * M(z))
    print('factor (PP(y,z) + b(y) b(z)/4)/(M(y) M(z)) at (201, 25):', d6(f))
    cnt = 0
    tot = 0
    big = None
    for z in range(3, 200, 2):
        y = max(z, 202 - z)
        if y % 2 == 0:
            y += 1
        f = Fr(L.PP(N, y, z) + Fr(1, 4) * N.B(y) * N.B(z), M(y) * M(z))
        tot += 1
        if f > Fr(69, 100):
            cnt += 1
        if big is None or f > big[0]:
            big = (f, y, z)
    print('  the same for the', tot, 'pairs (least odd y >= z with y + z >= 202; z = 3..199): above 0.69:', cnt,
          ' largest', d6(big[0]), 'at', big[1:])

if 'b' in what:
    # part 7: thresholds in the family (11, 11) at 602
    m, y, z = 602, 11, 11
    NPyz = N.NP[y + z]
    kz = min(Fr(1), Fr(2 * M(z) + NPyz, 2 ** (z + 1)))
    print('k for (11,11):', kz, ' (2 M(11) + NP(22))/2^12 =', d6(2 * M(z) + NPyz, 2 ** (z + 1)))
    Rz, Ryz = R(m, z), R(m, y + z)
    pp = Fr(L.PP(N, y, z), 2 ** (y + z))
    bb = Fr(N.b[y] * N.b[z], 2 ** (y + z))
    def F(nu, c, Ubar, u0add=Fr(0)):
        return nu + (ub(m - z, c) + u0add) * kz * Rz + (pp + Ubar * bb) * Ryz
    base = F(NU_, Fr(85, 100), Fr(1, 4))
    print('F(602) of (11,11):', d6(base), ' room against 1/4:', d6(Fr(1, 4) - base, 1, 'down'))
    # nu
    numax = Fr(1, 4) - (base - NU_)
    print('largest nu for which F <= 1/4:', d6(numax, 1, 'down'), '(rounded down)')
    # c
    slope = kz * Rz / (m - z)
    cmax = Fr(85, 100) + (Fr(1, 4) - base) / slope
    print('largest c in 0.190110 + c/r:', d6(cmax, 1, 'down'), '(rounded down); growth', d6(cmax - Fr(85, 100), 1, 'down'),
          ' F at c = 7:', d6(F(NU_, Fr(7), Fr(1, 4))), ' F at 7.01 above 1/4:', F(NU_, Fr(701, 100), Fr(1, 4)) > Fr(1, 4))
    # the constant term
    grow0 = (Fr(1, 4) - base) / (kz * Rz)
    print('the constant term 0.190110 may grow by', d6(grow0, 1, 'down'), '(rounded down)')
    # Ubar
    Umin = (NU_ + ub(m - z) * kz * Rz + pp * Ryz) / (1 - bb * Ryz)
    print('least Ubar for (11,11) at 602:', d6(Umin, 1, 'up'), '(rounded up)')
    # the limit: every R -> 1, ubar -> 0.190110
    for Ub, name in ((Fr(1, 4), '1/4'), (Fr(253314, 10 ** 6), '0.253314')):
        nulim = Ub * (1 - bb) - Fr(190110, 10 ** 6) * kz - pp
        print('limit of (11,11): nu <=', d6(nulim, 1, 'down'), 'for Ubar =', name)
    # hand constants: growth of c
    import math
    def rt(q, d=30):
        q = Fr(q)
        s = math.isqrt((q.numerator * 10 ** (2 * d)) // q.denominator) + 1
        return Fr(s, 10 ** d)
    TWO_PI = Fr(636619773, 10 ** 9)
    mx = max(Fr(602, 201 * 400), Fr(9 * 602, 2 * 601 ** 2))
    def J4a(c):
        return ub(601, c) + ub(401, c) * rt(Fr(3 * 602, 2 * 601)) + Fr(5, 4) * rt(TWO_PI * mx)
    def H6a1(c):
        return NU_ + ub(573, c) * rt(Fr(20, 19)) + Fr(78, 100) * rt(Fr(20, 19)) * TWO_PI * rt(Fr(600, 401 * 792))
    sJ = J4a(Fr(185, 100)) - J4a(Fr(85, 100))
    sH = H6a1(Fr(185, 100)) - H6a1(Fr(85, 100))
    print('J4a at c = 7:', d6(J4a(Fr(7)), 1, 'up'), ' growth allowed:', d6((Fr(11, 20) - J4a(Fr(85, 100))) / sJ, 1, 'down'))
    print('H6a1 at c = 7:', d6(H6a1(Fr(7)), 1, 'up'), ' growth allowed:', d6((Fr(1, 4) - H6a1(Fr(85, 100))) / sH, 1, 'down'))
    print('(U5) ubar(201) <= 6/25 up to c =', d6((Fr(6, 25) - Fr(190110, 10 ** 6)) * 201, 1, 'down'))
    print('(5/4) sqrt(2/pi) =', d6(Fr(5, 4) * rt(TWO_PI), 1, 'up'), ' sqrt(pi/2) - 1: 1/sqrt(2/pi) - 1 >=',
          d6(1 / rt(TWO_PI) - 1, 1, 'down'))

if 'c' in what:
    # the exact rows of the families of the kind F6a at every even size from 1100 to 1300: the largest
    best = None
    for m in range(1100, 1302, 2):
        Mm = M(m)
        bm = None
        for z in range(3, 101, 2):
            for y in range(z, 201 - z, 2):
                sp = (m - y - z, y, z)
                num = L.row_even(N, m, sp)[1]
                if bm is None or num > bm[0]:
                    bm = (num, sp)
        if best is None or bm[0] * best[1] > best[0] * Mm:
            best = (bm[0], Mm, m, bm[1])
        if m % 20 == 0 or 1170 <= m <= 1200:
            print('  ', m, d6(bm[0], Mm), bm[1])
    print('even sizes 1100 to 1300, rows of one large even class and two odd classes (y + z <= 200): largest',
          L.dec6(best[0], best[1]), '(nearest)', L.dec6(best[0], best[1], 'up'), '(up) at', best[3], 'of', best[2])

if 'd' in what:
    # single rows far out
    for m in (10000, 20000, 100000):
        for fam in ((11, 11), (191, 11), (101, 101)):
            y, z = fam
            x = m - y - z if fam == (11, 11) else m - 202
            if fam != (11, 11):
                assert x + y + z == m or True
            sp = tuple(sorted((m - y - z, y, z), reverse=True))
            num = L.row_even(N, m, sp)[1]
            print('row', sp, 'of', m, d6(num, M(m)), ' seconds', round(time.time() - t0, 1))
            sys.stdout.flush()
        mo = m + 1
        sp = (mo - 202, 190, 12)
        k, num, o6 = L.row_odd(N, mo, sp)
        print('row', sp, 'of', mo, d6(num, M(mo)), d6(o6, M(mo)), ' seconds', round(time.time() - t0, 1))
        sys.stdout.flush()
if 'e' in what:
    # part 7: "the Rules themselves, in the limit of the family (11,11), allow nu <= 0.030393 for U = 1/4":
    # the exact row (1164, 17, 9) of 1190 with other nu, against Z(m)/4
    m, sp = 1190, (1164, 17, 9)
    Mm = M(m)
    for nu in ((16281, 10 ** 6), (29000, 10 ** 6), (29227, 10 ** 6), (29228, 10 ** 6), (29300, 10 ** 6), (30393, 10 ** 6)):
        N2, _, _ = L.table_numbers(path=CIRC, nu=nu)
        num = L.row_even(N2, m, sp)[1]
        print('nu =', d6(nu[0], nu[1]), ': exact row', sp, 'of', m, '=', d6(num, Mm), ' within Z(m)/4:', 4 * num <= Mm)
    # the same with U = 0.253314 for the sizes above 200
    for nu in ((30393, 10 ** 6), (31000, 10 ** 6), (32000, 10 ** 6), (32500, 10 ** 6), (33000, 10 ** 6), (33613, 10 ** 6)):
        N2, _, _ = L.table_numbers(path=CIRC, nu=nu, Ubar=(253314, 10 ** 6))
        num = L.row_even(N2, m, sp)[1]
        print('U = 0.253314, nu =', d6(nu[0], nu[1]), ': exact row', sp, 'of', m, '=', d6(num, Mm),
              ' within 0.253314 Z(m):', 10 ** 6 * num <= 253314 * Mm)

if 'f' in what:
    # the least nu (in millionths) at which an exact heavy row passes Z(m)/4, U = 1/4, table (I circ)
    for m, sp in ((1182, (1156, 17, 9)), (1190, (1164, 17, 9)), (3800, (3778, 11, 11)), (100000, (99978, 11, 11))):
        Mm = M(m)
        first = None
        last_ok = None
        for k in range(29000, 30500):
            N2, _, _ = L.table_numbers(path=CIRC, nu=(k, 10 ** 6))
            num = L.row_even(N2, m, sp)[1]
            if 4 * num > Mm:
                first = k
                break
            last_ok = k
        print('row', sp, 'of', m, ': within Z(m)/4 up to nu =', last_ok, '/ 10^6; above Z(m)/4 from nu =', first, '/ 10^6')
        sys.stdout.flush()
    # and with U = 0.253314 above 200
    for m, sp in ((1182, (1156, 17, 9)), (1190, (1164, 17, 9))):
        Mm = M(m)
        first = None
        last_ok = None
        for k in range(32000, 33700, 5):
            N2, _, _ = L.table_numbers(path=CIRC, nu=(k, 10 ** 6), Ubar=(253314, 10 ** 6))
            num = L.row_even(N2, m, sp)[1]
            if 10 ** 6 * num > 253314 * Mm:
                first = k
                break
            last_ok = k
        print('U = 0.253314: row', sp, 'of', m, ': within 0.253314 Z(m) up to nu =', last_ok, '/ 10^6; above from nu =', first,
              '/ 10^6 (steps of 5)')

print('seconds', round(time.time() - t0, 1))
