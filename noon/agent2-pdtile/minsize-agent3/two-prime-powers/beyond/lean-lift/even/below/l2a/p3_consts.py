# p3_consts.py -- part (P3): (1) the five uniform constants on T200's table (sizes up to 200), in exact integers;
# (2) the constants of the hand estimates, each against the constant of the hypothesis; (3) the planner's constant
# 0.69 of I9 against the table's classes; (4) the consequence (1 + U) sqrt(2/pi).
# usage: p3_consts.py circ|star [NU_NUMERATOR]
import sys
from fractions import Fraction as F
import tail_lib as tl
import hand_lib as hl

which = sys.argv[1]
nu = F(int(sys.argv[2]), 1000000) if len(sys.argv) > 2 else hl.NU
N = tl.Numbers(which)
print('# statement %s, nu = %s' % (which, nu))
print('(1) the uniform constants on the table (sizes 1 to 200), exact comparisons in integers')


def top(vals):
    r, v = max(vals, key=lambda t: t[1])
    return '%.6f at %d' % (float(v), r)


ev = range(2, 201, 2); od = range(1, 200, 2)
ok0 = all(N.b[r] >= tl.Z(r) for r in ev)
print('  U0  b(r) >= Z(r) for every even r <= 200: %s' % ok0)
ok1 = all(4 * (N.b[r] - tl.Z(r)) <= tl.Z(r) for r in ev)
print('  U1  O(r) <= Z(r)/4 for every even r <= 200: %s; largest O(r)/Z(r) = %s' % (
    ok1, top([(r, F(N.b[r] - tl.Z(r), tl.Z(r))) for r in ev])))
ok2 = all(5 * N.b[r] <= 4 * tl.M(r) for r in od)
print('  U2  b(r) <= (4/5) M(r) for every odd r <= 199: %s; largest b(r)/M(r) = %s; equality at r = %s' % (
    ok2, top([(r, F(N.b[r], tl.M(r))) for r in od]), [r for r in od if 5 * N.b[r] == 4 * tl.M(r)]))
od3 = range(3, 200, 2)
ok3 = all(5 * N.os[r] <= 3 * tl.M(r) and N.os[r] <= N.b[r] for r in od3)
print('  U3  os(r) <= (3/5) M(r) and os(r) <= b(r) for every odd r from 3 to 199: %s; largest os(r)/M(r) = %s' % (
    ok3, top([(r, F(N.os[r], tl.M(r))) for r in od3])))
ok4 = all(40 * N.NP[r] <= tl.Z(r) for r in ev)
print('  U4  NP(r) <= Z(r)/40 for every even r <= 200: %s; largest NP(r)/Z(r) = %s' % (
    ok4, top([(r, F(N.NP[r], tl.Z(r))) for r in ev])))
ok5 = all(25 * N.NUo[r] <= 6 * tl.M(r) for r in od)
print('  U5  NU(r) <= (6/25) M(r) for every odd r <= 199: %s; largest NU(r)/M(r) = %s' % (
    ok5, top([(r, F(N.NUo[r], tl.M(r))) for r in od])))
od101 = range(101, 200, 2)
ok6 = all(4 * N.b[r] <= 3 * tl.M(r) and 20 * N.os[r] <= 11 * tl.M(r) for r in od101)
print('  U6  b(r) <= (3/4) M(r) and os(r) <= (11/20) M(r) for every odd r from 101 to 199: %s; largest b(r)/M(r) = %s; largest os(r)/M(r) = %s' % (
    ok6, top([(r, F(N.b[r], tl.M(r))) for r in od101]), top([(r, F(N.os[r], tl.M(r))) for r in od101])))
print('  the same five above 200 by the hypothesis: 1/4; 3/4 <= 4/5; 11/20 <= 3/5; nu = %s <= %s (the constant of (U4)): %s; ubar(201) = %.6f <= 6/25: %s'
      % (nu, hl.NU1, nu <= hl.NU1, float(hl.ubar(201)), hl.ubar(201) <= hl.U1))
print('  table sizes at which the constants W = 3/4, V = 11/20 of the hypothesis do NOT hold: b(r) > (3/4) M(r) at odd r = %s; '
      'os(r) > (11/20) M(r) at odd r = %s' % ([r for r in od if 4 * N.b[r] > 3 * tl.M(r)],
                                               [r for r in od3 if 20 * N.os[r] > 11 * tl.M(r)]))
print('(2) the constants of the hand estimates (every root and 2/pi rounded up)')
c = hl.constants(nu)
allok = ok0 and ok1 and ok2 and ok3 and ok4 and ok5 and ok6 and nu <= hl.NU1
tgt = {'H': hl.UB, 'J': hl.WB}
for name in sorted(c):
    if name in ('K1', 'K2', 'KB'):
        print('  %-5s = %s = %.6f' % (name, c[name], float(c[name])))
        continue
    if name[0] == 'H':
        t = hl.UB
    elif name in ('J5o1', 'J5o3'):
        t = hl.WB                      # bounds for the row's number only; their (O6) number is J5os
    else:
        t = hl.VB                      # bounds the row's number and the (O6) number; V < W
    good = c[name] <= t
    allok &= good
    up = -((-c[name].numerator * 10 ** 6) // c[name].denominator)          # the constant rounded UP at six places
    dn = ((t - c[name]).numerator * 10 ** 6) // (t - c[name]).denominator   # the room rounded DOWN at six places
    print('  %-5s <= %d.%06d   against %s = %.6f: %s   room %s0.%06d' % (name, up // 10 ** 6, up % 10 ** 6, t, float(t), good,
                                                                    '' if dn >= 0 else '-', abs(dn)))
print('  every hand constant within its bound, and the comparisons (U0) to (U6) hold: %s' % allok)
print('(3) the planner\'s I9: "III <= 0.69 c_x c_y c_z / c_m" with W = 3/4, V = 11/20 for the two odd classes')
W, V, U = hl.WB, hl.VB, hl.UB
worst = (F(0), None)
cnt = 0
tot = 0


def sh(r):
    """(b(r)/M(r), os(r)/M(r)) as the row takes them: the table up to 199, (W, V) above 200."""
    if r <= 200:
        return F(N.b[r], tl.M(r)), F(N.os[r], tl.M(r))
    return W, V


for z in range(3, 200, 2):
    for y in sorted(set([max(z, 202 - z), max(z, 202 - z) + 2, 199, 201])):
        if y < z or y % 2 == 0 or y + z < 202:
            continue
        by, sy = sh(y); bz, sz = sh(z)
        k = by * bz - (by - sy) * (bz - sz) / 2 + U * by * bz
        tot += 1
        if k > F(69, 100):
            cnt += 1
        if k > worst[0]:
            worst = (k, (y, z))
print('  the factor (PP(y,z) + U b(y) b(z)) / (M(y) M(z)) for %d pairs of odd classes y >= z, y + z >= 202, z <= 199: above 0.69 for %d '
      'of them; the largest %.6f at (y, z) = %s (with W, V for both classes: %.6f)' % (
          tot, cnt, float(worst[0]), worst[1], float(W * W - (W - V) ** 2 / 2 + U * W * W)))
print('(4) the consequence: (1 + U) c_m < (1 + U) sqrt(2/pi) / sqrt(m), and (1 + U) sqrt(2/pi) < %.6f' % float(
    (1 + hl.UB) * hl.sq(hl.THETA)))
