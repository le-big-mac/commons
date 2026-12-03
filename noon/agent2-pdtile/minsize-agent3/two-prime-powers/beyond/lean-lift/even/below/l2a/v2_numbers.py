# v2_numbers.py -- the revision after the referees: the referees' own findings formed again by my row functions, and
# the allowed growths of part 7 rounded DOWN (to the side that closes).  Exact integers and fractions.
import time
from fractions import Fraction as F
import tail_lib as tl
import hand_lib as hl

t0 = time.time()
HYP = dict(tl.HYP)
N = tl.Numbers('circ', dict(HYP))
nu, U = HYP['nu'], HYP['U']


def dn(x, d):
    """x rounded DOWN at d places, as a string."""
    q = (x.numerator * 10 ** d) // x.denominator
    return '%d.%0*d' % (q // 10 ** d, d, q % 10 ** d)


def up(x, d):
    q = -((-x.numerator * 10 ** d) // x.denominator)
    return '%d.%0*d' % (q // 10 ** d, d, q % 10 ** d)


print('(1) referee l2ac: the largest exact heavy row with one large even class and two odd classes, EVERY even size 1100..1300')
best = (0, 1, None, None)
persize = {}
for m in range(1100, 1301, 2):
    Mm = tl.M(m)
    top = (0, None)
    for z in range(3, 101, 2):
        for y in range(z, 201 - z, 2):
            k, v = tl.even_row(N, (m - y - z, y, z))
            if v > top[0]:
                top = (v, (m - y - z, y, z))
    persize[m] = top
    if top[0] * best[1] > best[0] * Mm:
        best = (top[0], Mm, m, top[1])
print('    101 even sizes, 2450 families each: largest %s (rounded to the nearest: %.6f) at m = %d, the row %s; room to 1/4, rounded down: %s' % (
    up(F(best[0], best[1]), 6), best[0] / best[1], best[2], best[3], dn(F(1, 4) - F(best[0], best[1]), 6)))
for m in (1180, 1182, 1184, 1190):
    print('    m = %d: largest %.6f at %s' % (m, persize[m][0] / tl.M(m), persize[m][1]))
print('(2) referee l2ac: from which nu the exact row is above U Z(m) (the row takes nu through NP(m) only at its cap)')
for sp, Uv, nus in (((1156, 17, 9), F(1, 4), (29215, 29216)), ((1164, 17, 9), F(1, 4), (29226, 29227)),
                    ((1156, 17, 9), F(253314, 10 ** 6), (32445, 32450))):
    for nn in nus:
        h = dict(HYP); h['nu'] = F(nn, 10 ** 6); h['U'] = Uv
        Nx = tl.Numbers('circ', h)
        k, v = tl.even_row(Nx, sp)
        m = sum(sp)
        print('    row %s of %d, U = %s, nu = %s: number / Z(m) = %.6f; within U Z(m): %s' % (
            sp, m, Uv, F(nn, 10 ** 6), v / tl.M(m), v * Uv.denominator <= Uv.numerator * tl.M(m)))
print('(3) referee l2ab: where the plan\'s 0.69 fails: all pairs of odd classes y >= z >= 3, y + z >= 202 (201 stands for every y above 200)')
W, V = HYP['W'], HYP['V']


def sh(r):
    if r <= 200:
        return F(N.b[r], tl.M(r)), F(N.os[r], tl.M(r))
    return W, V


pairs = []
for z in range(3, 202, 2):
    for y in range(z, 202, 2):
        if y + z < 202:
            continue
        by, sy = sh(y); bz, sz = sh(z)
        pairs.append((by * bz - (by - sy) * (bz - sz) / 2 + U * by * bz, y, z))
above = sorted([p for p in pairs if p[0] > F(69, 100)], reverse=True)
tt = [p for p in pairs if p[1] <= 199]
print('    %d pairs in all (%d of two table sizes); above 0.69: %s; the largest of two table sizes: %.6f at (%d, %d); '
      'the largest with both classes of at least 101: %.6f' % (
          len(pairs), len(tt), ', '.join('(%d, %d) %.6f' % (p[1], p[2], float(p[0])) for p in above),
          float(max(tt)[0]), max(tt)[1], max(tt)[2], float(max(p for p in pairs if p[2] >= 101)[0])))
print('(4) referee l2ab: the row (m - 202, 190, 12) of odd sizes: the exact row rises, the form that J4a bounds falls')
for m in (601, 1001, 10001, 100001):
    sp = (m - 202, 190, 12)
    k, v, w = tl.odd_row(N, sp)
    form = N.gNU(m) + (N.gNU(m - 12) << 12) + N.gb(m - 202) * N.b[190] * N.b[12]
    print('    m = %d: exact row / M(m) = %.6f; form NU(m) + NU(x+y) 2^z + b(x) b(y) b(z), / M(m) = %.6f' % (
        m, v / tl.M(m), form / tl.M(m)))
lim = 2 * F(190110, 10 ** 6) + W * F(N.b[190] * N.b[12], 2 ** 202)
print('    limit of the form: 2 * 0.190110 + (3/4) b(190) b(12) / 2^202 = %s (rounded up)' % up(lim, 6))


class LogN(tl.Numbers):
    def __init__(self, *a):
        super().__init__(*a)
        self.log = set()

    def gb(self, r):
        if r > 200:
            self.log.add(('b', r))
        return super().gb(r)

    def gos(self, r):
        if r > 200:
            self.log.add(('os', r))
        return super().gos(r)

    def gNP(self, r):
        if r > 200:
            self.log.add(('NP', r))
        return super().gNP(r)

    def gNU(self, r):
        if r > 200 and r % 2 == 1:
            self.log.add(('NU', r))
        return super().gNU(r)


print('(5) referee l2aa: which numbers of sizes above 200 the rows of 201 to 208 take')
L = LogN('circ', dict(HYP))
for m in range(201, 209):
    L.log = set()
    n = 0
    for sp, k, v, w in tl.size_rows(L, m):
        n += 1
    assert all(r <= m for kind, r in L.log) and all(kind in ('NP', 'NU') for kind, r in L.log if r == m)
    by = {}
    for kind, r in sorted(L.log):
        by.setdefault(kind, []).append(r)
    print('    m = %d (%d rows): %s' % (m, n, '; '.join('%s of %s' % (kind, by[kind]) for kind in sorted(by))))
print('(6) the allowed growths of part 7, each rounded DOWN (the value printed still closes)')
pp = F(tl.PP(N, 11, 11), 2 ** 22); b2 = F(N.b[11] ** 2, 2 ** 22)
R11, R22 = tl.R(602, 11), tl.R(602, 22)
Fv = nu + hl.ubar(591) * R11 + (pp + U * b2) * R22
room = U - Fv
print('    family (11,11) at 602: F = %s (rounded up); room %s; nu at most %s; the 0.85 may grow by %s (to %s); the constant term '
      '0.190110 may grow by %s; the least U: %s (rounded up)' % (
          up(Fv, 6), dn(room, 6), dn(nu + room, 6), dn(room * 591 / R11, 2), dn(F(85, 100) + room * 591 / R11, 2), dn(room / R11, 6),
          up((nu + hl.ubar(591) * R11 + pp * R22) / (1 - b2 * R22), 6)))
uinf = F(190110, 10 ** 6)
print('    limit of the family (11,11) alone: nu at most %s for U = 1/4 and %s for U = 0.253314' % (
    dn(U * (1 - b2) - pp - uinf, 6), dn(F(253314, 10 ** 6) * (1 - b2) - pp - uinf, 6)))
con = hl.constants(nu)
r20, r40, rho1 = hl.sq(F(20, 19)), hl.sq(F(40, 39)), hl.sq(F(3 * 602, 2 * 601))
print('    hand constants, the largest nu with the constant within 1/4 (all else fixed): H6a2 %s, H6b2 %s, H6a1 %s' % (
    dn(nu + (hl.UB - con['H6a2']), 6), dn(nu + (hl.UB - con['H6b2']) / (1 + hl.sq(F(20))), 6), dn(nu + (hl.UB - con['H6a1']), 6)))
print('    hand constants, growth of the 0.85: J4a %s, H6a1 %s; (U5) ends at %s; growth of the constant term: H6a2 %s, H6a1 %s, J4a %s' % (
    dn((hl.VB - con['J4a']) / (F(1, 601) + rho1 / 401), 2), dn((hl.UB - con['H6a1']) / (r20 / 573), 2), dn((hl.U1 - uinf) * 201, 2),
    dn((hl.UB - con['H6a2']) / r40, 6), dn((hl.UB - con['H6a1']) / r20, 6), dn((hl.VB - con['J4a']) / (1 + rho1), 6)))
print('(7) Remark O7 at the row (m - 2, 2): the row\'s number (the (O6) number without the remark) / M(m)')
for m in (201, 203, 205, 601):
    k, v, w = tl.odd_row(N, (m - 2, 2))
    print('    m = %d: without the remark %.6f (within 11/20: %s); with it %.6f' % (m, v / tl.M(m), 20 * v <= 11 * tl.M(m), w / tl.M(m)))
print('(8) referee l2ac: odd sizes 201 to 599, the largest number of a row other than (m - 2, 1, 1)')
bo = (0, 1, None)
for m in range(201, 600, 2):
    Mm = tl.M(m)
    for sp, k, v, w in tl.size_rows(N, m):
        if sp == (m - 2, 1, 1):
            continue
        if v * bo[1] > bo[0] * Mm:
            bo = (v, Mm, sp)
print('    %.6f at the row %s of %d' % (bo[0] / bo[1], bo[2], sum(bo[2])))
print('%.1f s' % (time.time() - t0))
