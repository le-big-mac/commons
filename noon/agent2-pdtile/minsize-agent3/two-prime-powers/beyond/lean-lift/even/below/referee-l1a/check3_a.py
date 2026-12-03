# check3_a.py (referee l1a, second look): three claims of my own answer, asserted.
from fractions import Fraction as Fr
from math import comb, isqrt
c = {r: Fr(comb(r, r // 2), 2 ** r) for r in range(1, 260)}
def R(m, t): return c[m - t] / c[m]
# (a) a check at an odd m serves every larger m; a check at an even m serves m + 1 exactly for even t
n = 0
for m in range(1, 200, 2):
    for t in range(0, m):
        base = R(m, t)
        for m2 in range(m + 1, m + 41):
            n += 1
            assert R(m2, t) <= base, (m, m2, t)
ne = 0
for m in range(2, 200, 2):
    for t in range(0, m):
        ne += 1
        assert (R(m + 1, t) > R(m, t)) == (t % 2 == 1), (m, t)
print('(a) R(m\', t) <= R(m, t) for every odd m <= 199, every t <= m - 1 and every m\' from m + 1 to m + 40 (%d cases): asserted; for even m <= 198: R(m+1, t) > R(m, t) exactly for odd t (%d pairs): asserted' % (n, ne))
# (b) where the lower bound (iv) stops being above 0.190110
gap = Fr(190110, 10 ** 6) - Fr(1901091159, 10 ** 10)
def low(r): return Fr(79341, 10 ** 5) / (r + 2)
r = 897001
while low(r) > gap: r += 2
assert low(r - 2) > gap >= low(r)
print('(b) 0.1901091159 + 0.79341/(r+2) > 0.190110 for every odd r up to %d and not at %d: asserted' % (r - 2, r))
# (c) the listing to 60 with the count bound: W_60 + 7.7 * 2^(-20), rounded up at the ninth place
w = {}
for line in open('w_a.txt'):
    k, cc = line.split(); w[int(k)] = int(cc)
W60 = sum(Fr(w[k], 2 ** (k - 1)) for k in range(4, 61)) + Fr(77, 10) / 2 ** 20
up9 = -((-W60.numerator * 10 ** 9) // W60.denominator)
assert up9 == 190116460
print('(c) W_60 + 7.7*2^(-20) rounded up at the ninth place is 0.190116460: asserted')
