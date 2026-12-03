# Numbers of the last replacements of text a, formed again: the 0.69 factor, Remark O7 from 203 on, the form of J4a and its row,
# the thresholds of nu at 1182, single even rows.
from fractions import Fraction as F
from rules_lib import *
print('T24 own os(15) in inputs200.out:', T24_OS15, '| os(15), os(17) taken:', tos[15], tos[17])
# (1) the factor of I9
W, V = F(3, 4), F(11, 20)
def sh(y):
    if y > 200: return W, V
    return F(tb[y], M(y)), F(min(tos[y], tb[y]), M(y))
def factor(y, z, ox=F(1, 4)):
    by, sy = sh(y); bz, sz = sh(z)
    return by * bz - (by - sy) * (bz - sz) / 2 + ox * by * bz
pairs = [(y, z) for y in range(3, 202, 2) for z in range(3, y + 1, 2) if y + z >= 202]
tab = [p for p in pairs if p[0] <= 199]
above = sorted([(factor(y, z), y, z) for (y, z) in pairs if factor(y, z) > F(69, 100)], reverse=True)
print('(1) pairs:', len(pairs), 'of two table sizes:', len(tab), '| above 0.69:', [(y, z, float(f)) for f, y, z in above])
f25 = factor(201, 25); print('    factor at (201,25) =', f25, '=', float(f25), '| equals 908519/1300075:', f25 == F(908519, 1300075), '| 0.698820 < it < 0.698821:', F(698820, 10**6) < f25 < F(698821, 10**6))
mt = max((factor(y, z), y, z) for (y, z) in tab); print('    largest of two table sizes: %.6f at' % float(mt[0]), mt[1:], '| any above 0.69:', mt[0] > F(69, 100))
# (2) even class of table size
cnt = {}; mx = (0, None); mo = (0, None); nbelow = 0; ntot = 0
for z in (7, 25, 27, 29):
    xs = [x for x in range(2, 201, 2) if x + z >= 201]
    cnt[z] = len(xs)
    for x in xs:
        oz = F(O(x), Z(x)); mo = max(mo, (oz, x))
        f = factor(201, z, oz); mx = max(mx, (f, (x, z)))
        for y in (201, 203, 401, 1001):
            ntot += 1
            III = Z(x) * PP(y, z) + O(x) * O(y) * O(z)
            if 100 * III < 69 * Z(x) * M(y) * M(z): nbelow += 1
print('(2) even table sizes in such rows:', cnt, 'sum', sum(cnt.values()), '| smallest x:', min(x for x in range(2, 201, 2) if x + 29 >= 201))
print('    largest O(x)/Z(x) there: %s (down) %s (up) at x = %d' % (dec(mo[0].numerator, mo[0].denominator), dec(mo[0].numerator, mo[0].denominator, up=True), mo[1]))
print('    largest factor with the table O(x): %s (down) %s (up) at' % (dec(mx[0].numerator, mx[0].denominator), dec(mx[0].numerator, mx[0].denominator, up=True)), mx[1])
print('    exact III number below 0.69 Z(x)M(y)M(z), y in 201, 203, 401, 1001: %d of %d' % (nbelow, ntot))
res = []
for x in (202, 400, 2000):
    for z in (7, 25, 27, 29):
        for y in (201, 203, 401, 1001):
            III = Z(x) * PP(y, z) + O(x) * O(y) * O(z)
            res.append(100 * III > 69 * Z(x) * M(y) * M(z))
print('    x = 202, 400, 2000 (hypothesis O(x)), the four z, y in 201, 203, 401, 1001: III above 0.69 Z M M at %d of %d' % (sum(res), len(res)))
# (3) Remark O7 at every odd m >= 203
bad = 0; first = None; least = None
for m in range(203, 3002, 2):
    num = NU(m) + 2 * b(m - 2)          # (O2) with b(2) = 2; the number of (O6) without the remark is the row's number
    assert tb[2] == 2
    if not 20 * num > 11 * M(m): bad += 1
    if not num * 10**6 > (190110 + 375000) * M(m) - 3 * 10**6: bad += 1
    q = F(num, M(m)); least = q if least is None else min(least, q)
print('(3) row (m-2, 2) without Remark O7, odd m 203..3001: failures of "> 11/20 M(m)" or of the inequality:', bad, '| least share %.6f' % float(least))
print('    at 203: %s ; at 601: %s ; at 201 (table b(199)): %s ; below 11/20 at 201: %s' % (dec(NU(203) + 2 * b(201), M(203)), dec(NU(601) + 2 * b(599), M(601)), dec(NU(201) + 2 * b(199), M(201)), 20 * (NU(201) + 2 * b(199)) < 11 * M(201)))
print('    M(m-2)/M(m) == (m+1)/(4m) at 203, 1001:', F(M(201), M(203)) == F(204, 812), F(M(999), M(1001)) == F(1002, 4004), '| 0.190110+3/8-11/20 =', F(190110, 10**6) + F(3, 8) - F(11, 20), '| 0.015110 M(203) > 3:', 15110 * M(203) > 3 * 10**6)
# (4) the form of J4a for (m-202, 190, 12) and the row
def form(m): return NU(m) + NU(m - 12) * 2**12 + b(m - 202) * b(190) * b(12)
print('(4) form at 601, 1001, 10001, 24519, 100001:', [dec(form(m), M(m)) for m in (601, 1001, 10001, 24519, 100001)])
rows = {}
for m in (601, 1001, 10001, 24517, 24519, 24521, 30001, 100001):
    r, R6, R6pp = row_odd_mixed(m - 202, 190, 12); rows[m] = r
    print('    m = %6d: row %s (nearest %.6f), form %s, row == form: %s, (R6) == NU(m-12)*2^12: %s, (R6) <= (R6\'\'): %s' % (m, dec(r, M(m)), r / M(m), dec(form(m), M(m)), r == form(m), R6 == NU(m - 12) * 2**12, R6 <= R6pp))
lim = 2 * F(190110, 10**6) + F(3, 4) * F(b(190) * b(12), 2**202)
print('    limit 2*0.190110 + (3/4) b(190) b(12)/2^202 = %.9f | b(190) b(12) <= 2^202: %s' % (float(lim), b(190) * b(12) <= 2**202))
print('    M(601) > 2^590: %s | 2^203/M(601) < 2^-380: %s | 2^203/M(601) < 1.7/(601*603): %s | (1+2^12+b(190)b(12)) < 2^203: %s' % (M(601) > 2**590, 2**203 * 2**380 < M(601), F(2**203, M(601)) < F(17, 10 * 601 * 603), 1 + 2**12 + b(190) * b(12) < 2**203))
nf = 0; steps = 0
for lo, hi in ((601, 3001), (24119, 24919)):
    for m in range(lo, hi, 2):
        steps += 1
        if not form(m + 2) * M(m) < form(m) * M(m + 2): nf += 1
print('    form(m+2)/M(m+2) < form(m)/M(m): steps formed', steps, 'failures', nf)
below = eq = other = 0; rising_until = None; prev = None; firsteq = None
for m in range(24119, 24920, 2):
    r, R6, R6pp = row_odd_mixed(m - 202, 190, 12); fm = form(m)
    if r < fm: below += 1
    elif r == fm:
        eq += 1
        if firsteq is None: firsteq = m
    else: other += 1
    if prev is not None and F(r, M(m)) > prev[1]: rising_until = m
    prev = (m, F(r, M(m)))
print('    odd m 24119..24919: row below form at %d sizes, equal at %d, above at %d; first equal at %s; the row last rises on reaching m = %s' % (below, eq, other, firsteq, rising_until))
# (5) single even rows and the thresholds
for (x, y, z) in ((1156, 17, 9), (1164, 17, 9), (1276, 17, 9), (1072, 13, 13), (5978, 11, 11), (3778, 11, 11)):
    m = x + y + z; r = row_even_mixed(x, y, z)
    print('(5) row (%d,%d,%d) of %d: %s (down), %s (up), nearest %.6f' % (x, y, z, m, dec(r, Z(m)), dec(r, Z(m), up=True), r / Z(m)))
for nu in (29215, 29216):
    reset(nu_n=nu); r = row_even_mixed(1156, 17, 9); print('    nu = 0.%06d, U = 1/4: row of 1182 within Z(m)/4: %s' % (nu, 4 * r <= Z(1182)))
for nu in (32445, 32446, 32447, 32450):
    reset(nu_n=nu, U_n=253314, U_d=10**6); r = row_even_mixed(1156, 17, 9); print('    nu = 0.%06d, U = 0.253314 above 200: row of 1182 within 0.253314 Z(m): %s' % (nu, 10**6 * r <= 253314 * Z(1182)))
reset(nu_n=16281, U_n=1, U_d=4)
