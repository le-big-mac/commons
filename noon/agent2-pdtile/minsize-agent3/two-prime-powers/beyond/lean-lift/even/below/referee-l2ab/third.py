# third.py -- referee l2ab, second look: (A) where the largest factor of two table sizes stands; (B) the row
# (m - 202, 190, 12) and the form that J4a bounds, at every odd m of a stretch and on a grid, with the size at which
# the row meets the form; (C) the growths of part 7 at the eighteen constants; (D) the row (1156, 17, 9) of 1182.
import sys
from fractions import Fraction as F
import reflib as rl
import refrows as rr
from reflib import M, Z, sq_up

T = rr.T
sq = sq_up
TH = F(636619773, 10 ** 9)

print('(A) the plan\'s I9 factor')


def sh(r):
    if r <= 200:
        return F(T.tb[r], M(r)), F(T.tos[r], M(r))
    return F(3, 4), F(11, 20)


def fac(y, z):
    by, sy = sh(y); bz, sz = sh(z)
    return by * bz - (by - sy) * (bz - sz) / 2 + F(1, 4) * by * bz


allp = [(y, z) for z in range(3, 202, 2) for y in range(max(z, 202 - z), 202, 2)]
assert all(y % 2 == 1 and z % 2 == 1 and y >= z >= 3 and y + z >= 202 for y, z in allp)
both = [(y, z) for y, z in allp if y <= 199]
ab = sorted([(fac(y, z), y, z) for y, z in allp if fac(y, z) > F(69, 100)], reverse=True)
mx = max((fac(y, z), y, z) for y, z in both)
assert len(allp) == 2600 and len(both) == 2500 and [(y, z) for _, y, z in ab] == [(201, 25), (201, 27), (201, 7), (201, 29)]
assert (mx[1], mx[2]) == (177, 25) and all(fac(y, z) <= F(69, 100) for y, z in both)
up = lambda fr: -((-fr.numerator * 10 ** 6) // fr.denominator) / 1e6
print('    2600 pairs, 2500 of two table sizes; above 0.69 exactly: %s' % [(y, z, up(k)) for k, y, z in ab])
print('    least constant of the form (rounded up) %.6f; largest of two table sizes %.6f (rounded up) at (%d, %d); nearest %.6f'
      % (up(ab[0][0]), up(mx[0]), mx[1], mx[2], float(mx[0])))
print('    asserted: the counts 2600 and 2500, the four pairs and their order, the place (177, 25), none of two table sizes above 0.69')
print('    the factor at (201, 25) to nine places (nearest): %.9f; is 0.698820 at least the factor: %s; is 0.698821: %s'
      % (float(ab[0][0]), F(698820, 10 ** 6) >= ab[0][0], F(698821, 10 ** 6) >= ab[0][0]))
print('    the factor at (201, 25) as a fraction: %s' % ab[0][0])

print('(B) the row (m - 202, 190, 12), odd m: row = least number by the rules, form = NU(m) + NU(m-12) 2^12 + b b b')


def rf(m):
    r = rr.odd_row((m - 202, 190, 12))
    assert r[0] == 'J4a'
    return r[2], r[1]          # row, form


dense_hi = 3001
prev = None
nfall = nrise = 0
for m in range(601, dense_hi + 1, 2):
    row, form = rf(m)
    assert row < form
    if prev is not None:
        pm, prow, pform = prev
        assert form * M(pm) < pform * M(m), ('form does not fall', m)
        assert row * M(pm) > prow * M(m), ('row does not rise', m)
        nfall += 1; nrise += 1
    prev = (m, row, form)
print('    every odd m from 601 to %d: the form falls strictly from m to m + 2 (%d steps), the row rises strictly (%d steps), row < form: asserted'
      % (dense_hi, nfall, nrise))
# the size at which the row meets the form: bisection on "row == form" between 3001 and 100001
lo, hi = 3001, 100001
assert rf(lo)[0] < rf(lo)[1] and rf(hi)[0] == rf(hi)[1]
while hi - lo > 2:
    mid = (lo + hi) // 2
    if mid % 2 == 0:
        mid += 1
    if mid >= hi:
        mid = hi - 2
    r, f = rf(mid)
    if r == f:
        hi = mid
    else:
        lo = mid
mstar = hi
print('    by bisection: row < form at m = %d, row = form at m = %d' % (lo, mstar))
# around the meeting size, every odd m: before it the row rises and is below the form, from it on row = form and falls
prev = None
for m in range(mstar - 400, mstar + 402, 2):
    row, form = rf(m)
    assert (row == form) == (m >= mstar), m
    if prev is not None:
        pm, prow, pform = prev
        assert form * M(pm) < pform * M(m)
        if m < mstar:
            assert row * M(pm) > prow * M(m)
        if m > mstar:
            assert row * M(pm) < prow * M(m)
    prev = (m, row, form)
print('    every odd m from %d to %d: row = form exactly from %d on and not before; the form falls at every step; the row rises before %d and falls after: asserted'
      % (mstar - 400, mstar + 400, mstar, mstar))
dn = lambda a, m: (a * 10 ** 9 // M(m)) / 1e9
for m in (601, 1001, 10001, 20001, mstar - 2, mstar, mstar + 2, 30001, 50001, 100001):
    row, form = rf(m)
    print('    m = %6d  row %.9f  form %.9f  %s' % (m, dn(row, m), dn(form, m), 'row = form' if row == form else ''))
# a grid over the whole stretch: the form falls from each grid size to the next; the row rises up to mstar and falls after
grid = list(range(3001, 100002, 500))
prev = None
for m in grid:
    row, form = rf(m)
    if prev is not None:
        pm, prow, pform = prev
        assert form * M(pm) < pform * M(m)
        if m <= mstar:
            assert row * M(pm) > prow * M(m)
        if pm >= mstar:
            assert row * M(pm) < prow * M(m)
    prev = (m, row, form)
print('    grid of %d sizes from %d to %d in steps of 500: the form falls from each to the next; the row rises up to %d and falls from there: asserted'
      % (len(grid), grid[0], grid[-1], mstar))
sys.stdout.flush()

print('(C) the eighteen constants as functions of nu, of the 0.85 and of the constant term 0.190110')


def consts(nu=F(16281, 10 ** 6), c=F(85, 100), w0=F(190110, 10 ** 6)):
    ub = lambda r: w0 + c / r
    K1 = F(39, 50); K2 = F(1093, 1600); KB = F(217, 400)
    d = {}
    d['H1'] = nu
    d['H5'] = nu + F(41, 40) * F(6, 25) * F(1, 2) * sq(F(2 * 603, 602))
    d['H2'] = nu + F(9, 16) * sq(TH * F(603, 202 * 400))
    d['H3'] = nu + KB * sq(TH * F(603, 201 * 401))
    d['H4'] = nu + sq(TH * max(F(603, 202 * 400), F(9 * 603, 2 * 602 ** 2))) + nu * (2 * sq(F(3, 2)) + sq(TH * F(603, 102 * 500)))
    d['H6a1'] = nu + ub(573) * sq(F(20, 19)) + K1 * sq(F(20, 19)) * TH * sq(F(600, 401 * 792))
    d['H6b1'] = nu * (1 + sq(F(10))) + (ub(201) + K1 * sq(TH * (F(1, 102) + F(1, 31) + F(1, 3162)))) * sq(TH * F(603 * 400, 19 * 602 ** 2))
    d['H6a2'] = nu + ub(3941) * sq(F(40, 39)) + K2 * F(52, 103) * sq(TH / 102) * sq(F(40, 39))
    d['H6b2'] = nu * (1 + sq(F(20))) + (ub(201) + K1) * sq(TH * F(603, 101 * 501))
    u601 = ub(601)
    rho = sq(F(3 * 602, 2 * 601))
    e3 = sq(TH * max(F(602, 202 * 399), F(9 * 602, 2 * 601 ** 2)))
    e4 = sq(TH * max(F(602, 201 * 400), F(9 * 602, 2 * 601 ** 2)))
    d['J1'] = u601
    d['J2'] = u601 + F(15, 16) * sq(TH * F(602, 201 * 400))
    d['J3'] = u601 + (1 + F(64, 125)) * e3 + nu * (F(7, 4) * rho + sq(TH * F(602, 101 * 500)))
    d['J4a'] = u601 + ub(401) * rho + F(5, 4) * e4
    d['J4b'] = u601 + ub(201) * sq(TH * F(9 * 602, 2 * 601 ** 2)) + nu * rho + F(5, 4) * e4
    d['J5ee'] = u601 + F(6, 25) ** 2
    d['J5o1'] = u601 + (1 + nu) * F(602, 1202)
    d['J5o3'] = u601 + (1 + nu) * F(41, 40) * sq(TH * F(603, 4 * 598))
    d['J5os'] = u601 + ((1 + nu) * F(41, 40) - 1)
    d['U5'] = ub(201)
    return d


TG = lambda k: F(1, 4) if k[0] == 'H' else (F(3, 4) if k in ('J5o1', 'J5o3') else (F(6, 25) if k == 'U5' else F(11, 20)))
base = consts()
assert all(rl.up6(base[k]) == rr.C6[k] for k in rr.C6)
fails = lambda d: sorted(k for k in d if d[k] > TG(k))
c0 = F(85, 100)
for label, kw_ok, kw_bad, who in [
        ('the 0.85 grows by 7.72 / 7.73', dict(c=c0 + F(772, 100)), dict(c=c0 + F(773, 100)), 'J4a'),
        ('the 0.85 grows by 8.37 / 8.38', dict(c=c0 + F(837, 100)), dict(c=c0 + F(838, 100)), 'H6a1'),
        ('the 0.85 becomes 10.02 / 10.03', dict(c=F(1002, 100)), dict(c=F(1003, 100)), 'U5'),
        ('the constant term grows by 0.013207 / 0.013208', dict(w0=F(190110 + 13207, 10 ** 6)), dict(w0=F(190110 + 13208, 10 ** 6)), 'H6a2'),
        ('nu = 0.029656 / 0.029657', dict(nu=F(29656, 10 ** 6)), dict(nu=F(29657, 10 ** 6)), 'H6a2'),
        ('nu = 0.030177 / 0.030178', dict(nu=F(30177, 10 ** 6)), dict(nu=F(30178, 10 ** 6)), 'H6b2'),
        ('nu = 0.031285 / 0.031286', dict(nu=F(31285, 10 ** 6)), dict(nu=F(31286, 10 ** 6)), 'H6a1')]:
    a, b = consts(**kw_ok), consts(**kw_bad)
    print('    %-46s %-5s within at the first: %s; above at the second: %s; all that are above at the first: %s; at the second: %s'
          % (label, who, a[who] <= TG(who), b[who] > TG(who), fails(a), fails(b)))
sys.stdout.flush()

print('(D) the row (1156, 17, 9) of 1182 with another nu (it is heavy: a row of (P2), family (17, 9))')
for num in (16281, 29215, 29216):
    rl.NUF = F(num, 10 ** 6)
    T2 = rl.Tab()
    m, x, y, z = 1182, 1156, 17, 9
    n = T2.NP(m) + min(T2.R6(x, y, z), T2.R6pp(x, y, z)) + Z(x) * T2.PP(y, z) + T2.O(x) * T2.O(y) * T2.O(z)
    takes_nu_only_in_NP_m = (n - T2.NP(m))
    print('    nu = %.6f: number / Z(m) = %.9f (nearest); within Z(m)/4: %s'
          % (num / 1e6, float(F(n, M(m))), 4 * n <= M(m)))
    if num == 16281:
        rest0 = takes_nu_only_in_NP_m
    else:
        assert takes_nu_only_in_NP_m == rest0
print('    asserted: the row without NP(m) is the same integer at the three values of nu (it takes nu through NP(m) only)')
rl.NUF = F(16281, 10 ** 6)
