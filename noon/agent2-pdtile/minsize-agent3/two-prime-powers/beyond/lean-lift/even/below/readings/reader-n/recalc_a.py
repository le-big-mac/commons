"""Reader of numbers, section 50: the table to 200 (statement circ) and the comparison with the old table, exact integers."""
import io, sys
from fractions import Fraction as F
from math import isqrt, comb
circ = '/home/agent3/lean/lift-check/even/below/t200/numbers-200-circ.tsv'
old = '/home/agent3/lean/lift-check/even/quarter/two/lo2_exact_46.out'
rows = {}
hdr = None
for l in io.open(circ, encoding='utf-8'):
    if l.startswith('#'): continue
    r = l.rstrip('\n').split('\t')
    if not r[0].isdigit():
        hdr = r; continue
    rows[int(r[0])] = r
print('columns:', len(hdr)); 
for i, h in enumerate(hdr): print('  col', i, h)
ms = sorted(rows)
print('sizes in file:', len(ms), 'from', ms[0], 'to', ms[-1], 'even:', sum(1 for m in ms if m % 2 == 0), 'odd:', sum(1 for m in ms if m % 2))
assert ms == list(range(ms[0], ms[-1] + 1))
def fl(num, den, m, d):   # floor(num/den*sqrt(m)*10^d)
    return isqrt(num * num * m * 10 ** (2 * d) // (den * den))
def exact_sq(num, den, m, d):  # is num/den*sqrt(m)*10^d an integer?
    v = fl(num, den, m, d); return v * v * den * den == num * num * m * 10 ** (2 * d)
# 1. every m in file: b(m)^2 * m < 4^m
bad = [m for m in ms if not int(rows[m][3]) ** 2 * m < 4 ** m]
print('b(m)^2*m < 4^m fails at:', bad, ' (checked', len(ms), 'sizes, even and odd)')
# 2. even 26..200: share
ev = [m for m in range(26, 201, 2)]
print('even sizes 26..200:', len(ev))
sh = {m: fl(int(rows[m][3]), 2 ** m, m, 7) for m in ev}
mx = max(ev, key=lambda m: F(int(rows[m][3]) ** 2 * m, 4 ** m))
mn = min(ev, key=lambda m: F(int(rows[m][3]) ** 2 * m, 4 ** m))
print('largest share X*sqrt(m)/2^m over even 26..200: floor7 = %.7f at m = %d' % (sh[mx] / 1e7, mx))
print('least share: floor7 = %.7f at m = %d' % (sh[mn] / 1e7, mn))
top = sorted(ev, key=lambda m: -F(int(rows[m][3]) ** 2 * m, 4 ** m))[:6]
print('top six:', [(m, sh[m] / 1e7) for m in top])
# also over all even sizes in file (18..200)
evall = [m for m in ms if m % 2 == 0]
mxa = max(evall, key=lambda m: F(int(rows[m][3]) ** 2 * m, 4 ** m))
print('largest over all even sizes in file (%d sizes, %d..%d): %.7f at %d' % (len(evall), evall[0], evall[-1], fl(int(rows[mxa][3]), 2 ** mxa, mxa, 7) / 1e7, mxa))
# the file's own columns: share rounded up, largest X, closes
d1 = d2 = d3 = 0
for m in evall:
    X = int(rows[m][3]); up = fl(X, 2 ** m, m, 5) + 1
    if '%.5f' % (up / 1e5) != rows[m][10]: d1 += 1; print('  share column differs at', m, rows[m][10], up / 1e5)
    lim = isqrt((4 ** m - 1) // m)
    while (lim + 1) ** 2 * m < 4 ** m: lim += 1
    while lim ** 2 * m >= 4 ** m: lim -= 1
    if str(lim) != rows[m][11]: d2 += 1; print('  largest-X column differs at', m)
    if rows[m][12] != 'yes': d3 += 1; print('  closes column not yes at', m, rows[m][12])
print('file columns against my own: share-rounded-up differences', d1, '; largest-X differences', d2, '; closes not yes', d3)
# odd sizes: b(r)^2 r < 4^r, and b(r) against (3/4) M(r)
od = [m for m in ms if m % 2]
print('odd sizes in file:', len(od), od[0], od[-1], '; b(r) <= (3/4)*M(r) fails at', [r for r in od if not 4 * int(rows[r][3]) <= 3 * comb(r, r // 2)][:20])
print('even sizes: X(m) <= (5/4)*C(m,m/2) fails at', [m for m in evall if not 4 * int(rows[m][3]) <= 5 * comb(m, m // 2)])
print('even sizes: X(m) >= C(m,m/2) fails at', [m for m in evall if not int(rows[m][3]) >= comb(m, m // 2)])
rat = {m: F(int(rows[m][3]), comb(m, m // 2)) for m in evall}
mr = max(evall, key=lambda m: rat[m]); print('largest X(m)/C(m,m/2): %.6f at %d ; least %.6f at %d ; at 200: %.6f' % (float(rat[mr]), mr, float(min(rat.values())), min(evall, key=lambda m: rat[m]), float(rat[200])))
print('X(m)/C(m,m/2) for 26..46:', [(m, round(float(rat[m]), 4)) for m in range(26, 47, 2)])
# 3. constants
# pi bounds
PL, PU = F(314159265358979323846, 10 ** 20), F(314159265358979323847, 10 ** 20)
# (25/16)*(2/pi) against 0.997356^2 and 0.997355^2
v_lo, v_up = F(25, 16) * 2 / PU, F(25, 16) * 2 / PL
a, b = F(997356, 10 ** 6) ** 2, F(997355, 10 ** 6) ** 2
print('(25/16)*(2/pi) in [%.12f, %.12f]; 0.997356^2 = %.12f ; 0.997355^2 = %.12f' % (float(v_lo), float(v_up), float(a), float(b)))
print('(5/4)*sqrt(2/pi) < 0.997356 :', v_up < a, ' ; > 0.997355 :', v_lo > b)
import math
print('float: sqrt(2/pi) = %.9f ; (5/4)*sqrt(2/pi) = %.9f' % (math.sqrt(2 / math.pi), 1.25 * math.sqrt(2 / math.pi)))
print('0.9395 and 0.9433 against the ends: sqrt(2/pi) <= 0.9395 <= 0.9433 <= (5/4)sqrt(2/pi):', math.sqrt(2 / math.pi) < 0.9395 < 0.9433 < 1.25 * math.sqrt(2 / math.pi))
# c_m about 0.80/sqrt(m)
for m in (2, 10, 26, 200, 1000, 10 ** 5): print('  c_m*sqrt(m) at m = %d: %.6f' % (m, fl(comb(m, m // 2), 2 ** m, m, 7) / 1e7))
# (5/4) c_m sqrt(m) < 0.997356 for even m: c_m*sqrt(m) increasing to sqrt(2/pi)
# 4. the comparison at 26..46
T2 = {}
for l in io.open(old, encoding='utf-8'):
    p = [x.strip() for x in l.split('|')]
    if len(p) >= 6 and p[0].isdigit(): T2[int(p[0])] = (F(p[4].split('=')[0].strip()), p)
print('old file: sizes', min(T2), 'to', max(T2), 'count', len(T2))
res = []
for m in range(26, 47, 2):
    t = T2[m][0]; X = int(rows[m][3])
    o4 = fl(t.numerator, t.denominator, m, 4); n4 = fl(X, 2 ** m, m, 4)
    # nearest rounding too
    o5 = fl(t.numerator, t.denominator, m, 6); n5 = fl(X, 2 ** m, m, 6)
    res.append((m, o4, n4, o5, n5, t > F(X, 2 ** m)))
    print('  m = %d old %.6f new %.6f  new<old %s  ratio old/new %.4f  T2 = %s  new below 1: %s old above 1: %s' % (m, o5 / 1e6, n5 / 1e6, t > F(X, 2 ** m), float(t / F(X, 2 ** m)), t, X * X * m < 4 ** m, t * t * m > 1))
print('sizes compared:', len(res))
print('old: least floor4 %.4f at %d, largest floor4 %.4f at %d' % (min(r[1] for r in res) / 1e4, min(res, key=lambda r: r[1])[0], max(r[1] for r in res) / 1e4, max(res, key=lambda r: r[1])[0]))
print('new: least floor4 %.4f at %d, largest floor4 %.4f at %d' % (min(r[2] for r in res) / 1e4, min(res, key=lambda r: r[2])[0], max(r[2] for r in res) / 1e4, max(res, key=lambda r: r[2])[0]))
print('old 6 places: least %.6f largest %.6f ; new 6 places: least %.6f largest %.6f' % (min(r[3] for r in res) / 1e6, max(r[3] for r in res) / 1e6, min(r[4] for r in res) / 1e6, max(r[4] for r in res) / 1e6))
print('new below old at every size:', all(r[5] for r in res))
# old table against c_m: is old T2 the full bound for beta (level 0 + prime powers + composite)?
for m in (26, 46):
    p = T2[m][1]; print('  old row', m, ':', ' | '.join(p[:6]))
    print('     level0 + pp + composite == T2:', F(p[1]) + F(p[2].replace('*', '').strip()) + F(p[3]) == T2[m][0], ' level 0 == c_m:', F(p[1]) == F(comb(m, m // 2), 2 ** m))
