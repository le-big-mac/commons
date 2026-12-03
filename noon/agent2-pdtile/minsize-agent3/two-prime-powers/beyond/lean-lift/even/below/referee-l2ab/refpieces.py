# refpieces.py -- referee: the single inequalities on c and R that the hand estimates of part 3.5 use, each formed in
# exact integers for every row of its case (2/pi is replaced by a LOWER value, so a pass here is a pass for the text).
# usage: refpieces.py full|mixed|pick m [m ...]
import sys
from fractions import Fraction as F
import refrows as rr
from reflib import M

TL = F(636619772, 10 ** 9)      # 2/pi > 0.636619772
from math import pi
assert 2 / pi > 0.636619772 + 1e-10
cnt = {}


def ok(name, cond):
    cnt[name] = cnt.get(name, 0) + 1
    assert cond, ('PIECE FAILS', name)


def Rsq_le(m, t, fr):
    """R(m,t)^2 <= fr"""
    return (M(m - t) << t) ** 2 * fr.denominator <= fr.numerator * M(m) ** 2


def prod_sq_le(a, b, fr):
    """(c_a c_b / c_(a+b))^2 <= fr"""
    return (M(a) * M(b)) ** 2 * fr.denominator <= fr.numerator * M(a + b) ** 2


def pieces(sp):
    m = sum(sp); k = len(sp)
    if m % 2 == 0:
        if k == 1 or (k == 2 and sp[1] == 1):
            return
        if k == 3 and sp[2] == 1:
            a, c = sp[0], sp[1]
            p, q = (a + 1, c + 1) if (a + 1) % 2 == 0 else (c + 1, a + 1)
            assert p % 2 == 0 and q % 2 == 1 and p + q == m + 1
            # c_p c_q / c_m = M(p) M(q) / (2 M(m))
            ok('H5 (c_p c_q/c_m)^2 <= (1/4) 2*603/602', (M(p) * M(q)) ** 2 * 4 * 602 <= 2 * 603 * (2 * M(m)) ** 2)
            return
        if rr.heavy(sp):
            return
        if k == 2:
            a, c = sp
            if a % 2 == 0:
                ok('H2 (c_a c_c/c_m)^2 <= (2/pi) 603/(202*400)', prod_sq_le(a, c, TL * F(603, 202 * 400)))
            else:
                ok('H3 (c_a c_c/c_m)^2 <= (2/pi) 603/(201*401)', prod_sq_le(a, c, TL * F(603, 201 * 401)))
            return
        if all(t % 2 == 0 for t in sp):
            x, y, z = sp
            ok('H4 (c_x c_(y+z)/c_m)^2 <= (2/pi) max', prod_sq_le(x, y + z, TL * max(F(603, 202 * 400), F(9 * 603, 2 * 602 ** 2))))
            ok('H4 R(m,z)^2 <= 3/2', Rsq_le(m, z, F(3, 2)))
            ok('H4 (c_y R(m,y))^2 <= (2/pi) 603/(102*500)', prod_sq_le(y, m - y, TL * F(603, 102 * 500)))
            return
        x = [t for t in sp if t % 2 == 0][0]
        y, z = sorted([t for t in sp if t % 2 == 1], reverse=True)
        if z <= 99 and 20 * z < m:
            ok('H6a1 R(m,z)^2 < 20/19', Rsq_le(m, z, F(20, 19)))
            # (c_z phi)^2 = (M(z) M(x) M(y) / (2^z M(x+y)))^2
            b = TL * TL * F(600, 401 * (z + 1) * (201 - z))
            ok('H6a1 (c_z phi)^2 <= (2/pi)^2 600/(401 (z+1)(201-z))',
               (M(z) * M(x) * M(y)) ** 2 * b.denominator <= b.numerator * (M(x + y) << z) ** 2)
            ok('H6a1 (z+1)(201-z) >= 792, m-z >= 573', (z + 1) * (201 - z) >= 792 and m - z >= 573)
        elif z <= 99:
            ok('H6b1 (c_z R(m,z))^2 <= (2/pi) 603*400/(19*602^2)', prod_sq_le(z, m - z, TL * F(603 * 400, 19 * 602 ** 2)))
            ok('H6b1 R(m,x)^2 <= 10', Rsq_le(m, x, F(10)))
            ok('H6b1 phi^2 <= (2/pi)(1/102+1/31+1/3162)', prod_sq_le(x, y, TL * (F(1, 102) + F(1, 31) + F(1, 3162))))
        elif 40 * z < m:
            ok('H6a2 R(m,z)^2 < 40/39', Rsq_le(m, z, F(40, 39)))
            ok('H6a2 phi <= 52/103', 103 * M(x) * M(y) <= 52 * M(x + y))
            b = TL / 102
            ok('H6a2 c_z^2 <= (2/pi)/102', M(z) ** 2 * b.denominator <= b.numerator * 4 ** z)
            ok('H6a2 m-z >= 3941', m - z >= 3941)
        else:
            ok('H6b2 (c_z R(m,z))^2 <= (2/pi) 603/(101*501)', prod_sq_le(z, m - z, TL * F(603, 101 * 501)))
            ok('H6b2 R(m,x)^2 <= 20', Rsq_le(m, x, F(20)))
            ok('H6b2 phi <= 1', M(x) * M(y) <= M(x + y))
        return
    # odd m
    if k == 1 or (k == 2 and sp[1] == 1):
        return
    if k == 3 and sp[2] == 1:
        a, c = sp[0], sp[1]
        if a % 2 == 0:
            ok('J5ee c_(a+1) c_(c+1) <= c_m', M(a + 1) * M(c + 1) <= 2 * M(m))
        elif c == 1:
            ok('J5o1 Z(m-1)/M(m) <= 602/1202', 1202 * M(m - 1) <= 602 * M(m))
        else:
            p, q = a + 1, c + 1
            b = TL * F(603, 4 * 598)
            ok('J5o3 (c_p c_q/c_m)^2 <= (2/pi) 603/(4*598)', (M(p) * M(q)) ** 2 * b.denominator <= b.numerator * (2 * M(m)) ** 2)
            ok('J5os c_p c_q <= c_m', M(p) * M(q) <= 2 * M(m))
        return
    if rr.heavy(sp):
        return
    if k == 2:
        a, c = sp
        ok('J2 (c_a c_c/c_m)^2 <= (2/pi) 602/(201*400)', prod_sq_le(a, c, TL * F(602, 201 * 400)))
        return
    if all(t % 2 == 1 for t in sp):
        x, y, z = sp
        ok('J3 (c_x c_(y+z)/c_m)^2 <= (2/pi) max', prod_sq_le(x, y + z, TL * max(F(602, 202 * 399), F(9 * 602, 2 * 601 ** 2))))
        ok('J3 R(m,z)^2 <= 3*602/(2*601)', Rsq_le(m, z, F(3 * 602, 2 * 601)))
        ok('J3 (c_y R(m,y))^2 <= (2/pi) 602/(101*500)', prod_sq_le(y, m - y, TL * F(602, 101 * 500)))
        return
    x = [t for t in sp if t % 2 == 1][0]
    y, z = sorted([t for t in sp if t % 2 == 0], reverse=True)
    L = sp[0]
    ok('J4 (c_L c_s/c_m)^2 <= (2/pi) max', prod_sq_le(L, m - L, TL * max(F(602, 201 * 400), F(9 * 602, 2 * 601 ** 2))))
    ok('J4 M(x)M(y)M(z) <= M(L) M(s)', M(x) * M(y) * M(z) <= M(L) * M(m - L))
    if 3 * z <= m:
        ok('J4a R(m,z)^2 <= 3*602/(2*601), m-z >= 401', Rsq_le(m, z, F(3 * 602, 2 * 601)) and m - z >= 401)
    else:
        ok('J4b (c_z R(m,z))^2 <= (2/pi) 9*602/(2*601^2)', prod_sq_le(z, m - z, TL * F(9 * 602, 2 * 601 ** 2)))
        ok('J4b R(m,x)^2 <= 3*602/(2*601)', Rsq_le(m, x, F(3 * 602, 2 * 601)))


mode = sys.argv[1]
for m in [int(t) for t in sys.argv[2:]]:
    n = 0
    for sp in (rr.picks(m) if mode == 'pick' else rr.splits(m, mode)):
        pieces(sp); n += 1
    print('m = %d (%s): %d first splits looked at' % (m, mode, n)); sys.stdout.flush()
tot = 0
for name in sorted(cnt):
    print('   %-62s formed %8d times, no failure' % (name, cnt[name])); tot += cnt[name]
print('%d inequalities, formed %d times in all' % (len(cnt), tot))
