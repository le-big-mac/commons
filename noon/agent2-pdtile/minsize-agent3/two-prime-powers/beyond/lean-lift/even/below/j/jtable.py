# The numbers drawn from Theorem J (role J): exact rationals.
#  1. the bound of (J2) against the numbers NP(r), r = 10, ..., 24, read by this program from T24's "Given" line
#  2. floor(0.0046355 * 2^m) for m = 26, ..., 38 and its size in units of C(m, m/2)
#  3. h0(m): the least h with 1.182175 * c_h < 1/sqrt(m); the rule h >= lambda*m - 1/2
#  4. the constants around the planner's S1
import re, sys
from math import comb
from fractions import Fraction as Fr

T24 = '/home/agent3/lean/lift-check/even/round24e/t24/result.final.md'
A = Fr(9271, 10 ** 6)          # 0.009271
A0 = Fr(9270181, 10 ** 9)      # 0.009270181, the sum as P2's sums_joint2.out prints it
KB = Fr(1182175, 10 ** 6)      # 1.182175


def M(h):
    return comb(h, h // 2)


def c(h):
    return Fr(M(h), 2 ** h)


# c is non-increasing, c_(2k-1) = c_(2k)
for h in range(1, 3000):
    assert c(h + 1) <= c(h)
    if h % 2 == 1:
        assert c(h) == c(h + 1)

t = re.sub(r'\s+', ' ', open(T24, encoding='utf-8').read())
mm = re.search(r'\*\*NP\(r\)\*\* = ([0-9, ]+) for r = 2, 4, …, 24', t)
assert mm, 'NP line not found'
NP = [int(x) for x in mm.group(1).split(',')]
assert len(NP) == 12
NPd = {2 * (i + 1): v for i, v in enumerate(NP)}
print('1. NP(r) as T24\'s "Given" line has them:', NPd)
print('r | NP(r) | 0.0046355*2^r | quotient | NP(r)/2^r | largest h with NP(r) < 0.009271*c_h*2^r')
for r in range(10, 25, 2):
    b = A / 2 * 2 ** r
    assert NPd[r] < b
    hs = [h for h in range(1, r + 1) if NPd[r] < A * c(h) * 2 ** r]
    assert hs == list(range(1, hs[-1] + 1))
    print('%d | %d | %.3f | %.4f | %.6f | %d' % (r, NPd[r], float(b), float(b / NPd[r]), NPd[r] / 2 ** r, hs[-1]))

print()
print('2. m | floor(0.0046355*2^m) | /C(m,m/2) | floor(0.009271*c_3*2^m) | floor(0.009271*c_5*2^m)')
for m in range(26, 39, 2):
    b1 = A / 2 * 2 ** m
    assert b1.denominator != 1
    print('%d | %d | %.5f | %d | %d' % (m, b1.numerator // b1.denominator, float(b1) / comb(m, m // 2),
                                         (A * c(3) * 2 ** m).__floor__(), (A * c(5) * 2 ** m).__floor__()))

print()
import math
lam = 2 * 1.182175 ** 2 / math.pi
print('3. lambda = (2/pi)*1.182175^2 = %.9f' % lam)


def h0(m):
    good = [h for h in range(1, m + 1) if KB * KB * c(h) * c(h) * m < 1]
    if not good:
        return None
    assert good == list(range(good[0], m + 1))
    return good[0]


print('m | h0(m) | m - h0(m) | h0(m)/m | ceil(lambda*m - 1/2)')
worst = 0
for m in list(range(2, 2001, 2)):
    h = h0(m)
    rule = math.ceil(lam * m - 0.5)
    if h is None:
        print('%d | none (even h = m is not enough)' % m)
        continue
    # the rule is sufficient: every h >= lambda*m - 1/2 is good
    assert h <= rule, (m, h, rule)
    worst = max(worst, rule - h)
    if m <= 60 or m in (100, 200, 400, 1000, 2000):
        print('%d | %d | %d | %.4f | %d' % (m, h, m - h, h / m, rule))
print('for every even m up to 2000: h0(m) <= ceil(lambda*m - 1/2); largest difference %d' % worst)
ok = [m for m in range(2, 2001, 2) if h0(m) is not None]
print('even m up to 2000 for which h = m itself is good (1.182175*c_m < 1/sqrt(m)): all from %d on: %s' % (ok[0], ok == list(range(ok[0], 2001, 2))))

print()
print('4. 0.009271*c_3 = %s = %.9f ; 0.0034766 is %s it' % (A * c(3), float(A * c(3)), 'below' if Fr(34766, 10 ** 7) < A * c(3) else 'not below'))
print('   0.009270181*c_3 = %.12f ; 0.0034766 is %s it' % (float(A0 * c(3)), 'below' if Fr(34766, 10 ** 7) < A0 * c(3) else 'not below'))
print('   0.009271*c_5 = %.9f' % float(A * c(5)))
print('   least h with 0.009271*c_h <= 0.0034766: %d' % min(h for h in range(1, 200) if A * c(h) <= Fr(34766, 10 ** 7)))
print('   m | least h with 0.009271*c_h <= 0.035*c_m | the same with 0.009270181')
for m in list(range(26, 71, 2)) + [100, 200, 400, 1000]:
    a = min(h for h in range(1, m + 1) if A * c(h) <= Fr(35, 1000) * c(m))
    b = min(h for h in range(1, m + 1) if A0 * c(h) <= Fr(35, 1000) * c(m))
    print('   %d | %d | %d' % (m, a, b))
