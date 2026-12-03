# referee eb, second look: Corollary E3 and its remarks, asserted; integers and exact fractions
import re
from math import comb
from fractions import Fraction as Fr
E = '/home/agent3/lean/lift-check/even/'
def table(name):
    rows = {}
    for ln in open(E + 'below/t200/numbers-200-%s.tsv' % name, encoding='utf-8'):
        if ln[0] in '#s':
            continue
        f = ln.rstrip('\n').split('\t'); rows[int(f[0])] = f
    assert sorted(rows) == list(range(18, 201))
    return rows
circ, star = table('circ'), table('star')
t24 = open(E + 'round24e/t24/result.final.md', encoding='utf-8').read().replace('\n', ' ')
hits = re.findall(r'\*\*b\(r\)\*\* = ([0-9, ]+) for r = 1, …, 23', t24)
assert len(hits) == 1
g = [int(x) for x in hits[0].split(',')]
assert len(g) == 23
typed17 = [0, 2, 2, 6, 8, 22, 28, 78, 96, 292, 344, 1078, 1260, 4046, 4654, 15218, 17394]
assert g[:17] == typed17
def bounds(rows):
    b = {r: g[r - 1] for r in range(1, 18)}
    for r in range(18, 201):
        b[r] = int(rows[r][3])
    return b
b, bs = bounds(circ), bounds(star)
Z = lambda m: comb(m, m // 2)          # even m
M = lambda r: comb(r, r // 2)
PI_LO, PI_HI = Fr(31415926535, 10 ** 10), Fr(31415926536, 10 ** 10)
def up(num, den, places):               # least s with s/10^places >= num/den
    return -(-num * 10 ** places // den)
# ---- E3 (i), m <= 200
for m in range(1, 201):
    assert b[m] ** 2 * m * 10 ** 12 < 997356 ** 2 * 4 ** m, m
f55 = [m for m in range(1, 201) if not b[m] ** 2 * m * 10 ** 12 < 997355 ** 2 * 4 ** m]
f991 = [m for m in range(1, 201) if not b[m] ** 2 * m * 10 ** 10 < 99049 ** 2 * 4 ** m]
f990 = [m for m in range(1, 201) if not b[m] ** 2 * m * 10 ** 10 < 99048 ** 2 * 4 ** m]
print('E3 (i): b(m)^2*m*10^12 < 997356^2*4^m asserted at each m = 1..200 (200 sizes)')
print('   the same with 997355 at m <= 200: failing', f55, '| with 0.99049: failing', f991, '| with 0.99048: failing', f990)
# ---- the constant above 200
assert Fr(25, 16) * 2 / PI_LO < Fr(997356, 10 ** 6) ** 2
assert Fr(25, 16) * 2 / PI_HI > Fr(997355, 10 ** 6) ** 2
assert Fr(25, 16) * 2 / PI_LO < Fr(99736, 10 ** 5) ** 2
print('constant: 0.997355^2 < (25/16)*(2/pi) < 0.997356^2 < 0.99736^2 asserted (pi between 3.1415926535 and 3.1415926536)')
# (5/4) c_m sqrt m against 0.997356 and 0.997355 at even m > 200
Zc = comb(202, 101); p4 = 4 ** 202; m = 202; n56 = 0; first55 = None
while m <= 20000:
    assert 25 * Zc * Zc * m * 10 ** 12 < 16 * 997356 ** 2 * p4, m
    if first55 is None and not 25 * Zc * Zc * m * 10 ** 12 < 16 * 997355 ** 2 * p4:
        first55 = m
    n56 += 1
    Zc = Zc * (m + 1) * (m + 2) // ((m // 2 + 1) ** 2); p4 *= 16; m += 2
print('(5/4)*c_m*sqrt(m) < 0.997356 asserted at the %d even sizes 202..20000; first even m <= 20000 with (5/4)*c_m*sqrt(m) >= 0.997355: %s' % (n56, first55))
def ge55(m):
    z = comb(m, m // 2)
    return not 25 * z * z * m * 10 ** 12 < 16 * 997355 ** 2 * 4 ** m
lo, hi = 20000, 400000
assert not ge55(lo) and ge55(hi)
while hi - lo > 2:
    mid = (lo + hi) // 4 * 2
    if ge55(mid):
        hi = mid
    else:
        lo = mid
print('   by bisection over even m (the quantity rises with m: L1 2 (a)): (5/4)*c_m*sqrt(m) < 0.997355 at m = %d and >= 0.997355 at m = %d' % (lo, hi))
# ---- E3 (ii)
for name, bb in (('circ', b), ('star', bs)):
    for m in range(2, 201, 2):
        assert Z(m) <= bb[m], m
        assert 4 * (bb[m] - Z(m)) <= Z(m), m
    mx = max((Fr(bb[m] - Z(m), Z(m)), m) for m in range(2, 201, 2))
    print('E3 (ii) %s: Z(m) <= b(m) and 4*(b(m)-Z(m)) <= Z(m) asserted at the %d even sizes 2..200; largest (b-Z)/Z rounded up 6 places: 0.%06d at %d' % (
        name, len(range(2, 201, 2)), up(mx[0].numerator, mx[0].denominator, 6), mx[1]))
mx = max((Fr(b[m] - Z(m), Z(m)), m) for m in range(2, 201, 2)); assert mx[1] == 40 and up(mx[0].numerator, mx[0].denominator, 6) == 249170
mx = max((Fr(bs[m] - Z(m), Z(m)), m) for m in range(2, 201, 2)); assert mx[1] == 30 and up(mx[0].numerator, mx[0].denominator, 6) == 236019
# ---- remark (1): odd sizes
for r in range(1, 200, 2):
    assert b[r] ** 2 * r * 10 ** 12 < 598414 ** 2 * 4 ** r, r
f13 = [r for r in range(1, 200, 2) if not b[r] ** 2 * r * 10 ** 12 < 598413 ** 2 * 4 ** r]
assert Fr(9, 16) * 2 / PI_LO < Fr(598414, 10 ** 6) ** 2 and Fr(9, 16) * 2 / PI_HI > Fr(598413, 10 ** 6) ** 2
print('remark (1): b(r)^2*r*10^12 < 598414^2*4^r asserted at the %d odd sizes 1..199; with 598413 at these sizes: failing %s; 0.598413^2 < (9/16)*(2/pi) < 0.598414^2 asserted' % (len(range(1, 200, 2)), f13))
# ---- remark (2)
for r in range(1, 200, 2):
    assert 5 * b[r] <= 4 * M(r), r
eq = [r for r in range(1, 200, 2) if 5 * b[r] == 4 * M(r)]
assert eq == [5, 7]
print('remark (2): 5*b(r) <= 4*M(r) asserted at the odd sizes 1..199; equality exactly at', eq, '| b(5), M(5), b(7), M(7) =', b[5], M(5), b[7], M(7))
# ---- the six pairs
t24v = g[17:23]; t200v = [int(circ[r][3]) for r in range(18, 24)]
assert t24v == [57604, 65526, 219190, 248462, 836930, 947100] and t200v == [59092, 65832, 224768, 249772, 861204, 953916]
assert all(x >= y for x, y in zip(t200v, t24v))
print('six pairs at 18..23 asserted: T24', t24v, 'T200', t200v, 'each table number at least T24\'s')
assert 9 * 4 < 64 and 9 * 6 < 64 and not 9 * 8 < 64
print('(3/8)^2*m < 1 at 4 and 6, not at 8: asserted')
# ---- E2's comparisons again, asserted
for m in list(range(1, 25)) + list(range(25, 200, 2)) + list(range(26, 201, 2)):
    assert b[m] ** 2 * m < 4 ** m, m
print('b(m)^2*m < 4^m asserted at every m = 1..200')
print('RESULT: eb2_e3 done')
