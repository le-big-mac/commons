# referee eb: further comparisons on the table (integers)
import re
from math import comb, isqrt
E = '/home/agent3/lean/lift-check/even/'
rows = {}
for ln in open(E + 'below/t200/numbers-200-circ.tsv', encoding='utf-8'):
    if ln[0] in '#s':
        continue
    f = ln.rstrip('\n').split('\t'); rows[int(f[0])] = f
inp = open(E + 'below/t200/inputs200.out', encoding='utf-8').read()
g = lambda name: eval(re.search(r'^%s (\{.*?\})' % re.escape(name), inp, re.M).group(1))
bg, NPg, NUg, osg = g('T24 Given b'), g('NP'), g('NU'), g('os')
# typed by me from T200's "Given" (4) as its final text prints it
NP_typed = [0, 0, 0, 0, 2, 8, 34, 136, 544, 2178, 8206, 30928]
NU_typed = [0, 0, 2, 8, 26, 92, 330, 1202, 4448, 16668, 62838, 240278]
os_typed = [0, 2, 8, 30, 124, 626, 4384]
print('NP(2..24) of inputs200.out == T200 (4):', [NPg[r] for r in range(2, 25, 2)] == NP_typed)
print('NU(1..23) of inputs200.out == T200 (4):', [NUg[r] for r in range(1, 24, 2)] == NU_typed)
print('os(3..15) of inputs200.out == T200 (4):', [osg[r] for r in range(3, 16, 2)] == os_typed)
b = {r: bg[r] for r in range(1, 18)}
for r in range(18, 201):
    b[r] = int(rows[r][3])
Z = lambda r: comb(r, r // 2) if r % 2 == 0 else 0
M = lambda r: comb(r, r // 2)
# (U1) of text a on the whole table: 4*(b - Z) <= Z at every even size 2..200
u1 = [m for m in range(2, 201, 2) if not 4 * (b[m] - Z(m)) <= Z(m)]
mx = max(((b[m] - Z(m)) * 10 ** 6 // Z(m), m) for m in range(2, 201, 2))
print('(U1) 4*(b(m)-Z(m)) <= Z(m), even m = 2..200: failing', u1, '| largest (b-Z)/Z rounded down 6 places:', mx)
print('b(m) >= Z(m) at every even m 2..200:', all(b[m] >= Z(m) for m in range(2, 201, 2)))
u2 = [r for r in range(1, 200, 2) if not 5 * b[r] <= 4 * M(r)]
mx2 = max((b[r] * 10 ** 6 // M(r), r) for r in range(1, 200, 2))
print('(U2) 5*b(r) <= 4*M(r), odd r = 1..199: failing', u2, '| largest b/M rounded down 6 places:', mx2,
      '| equal to 4/5 at', [r for r in range(1, 200, 2) if 5 * b[r] == 4 * M(r)])
u6 = [r for r in range(101, 200, 2) if not 4 * b[r] <= 3 * M(r)]
print('(U6) 4*b(r) <= 3*M(r), odd r = 101..199: failing', u6, '| odd r <= 199 with 4*b(r) > 3*M(r):', [r for r in range(1, 200, 2) if 4 * b[r] > 3 * M(r)])
# one constant for every m <= 200: b(m)^2 * m * 10^12 < 997355^2 * 4^m  (0.997355 < (5/4)sqrt(2/pi))
c1 = [m for m in range(1, 201) if not b[m] ** 2 * m * 10 ** 12 < 997355 ** 2 * 4 ** m]
print('b(m)*sqrt(m)/2^m < 0.997355 at every m = 1..200: failing', c1)
c2 = [m for m in range(1, 200, 2) if not b[m] ** 2 * m * 10 ** 12 < 598413 ** 2 * 4 ** m]
print('b(r)*sqrt(r)/2^r < 0.598413 at every odd r = 1..199: failing', c2)
# os numbers: os(15), os(17) of the file header against the clause (os): os <= b
print('os(15) = 3538 <= b(15) =', b[15], ':', 3538 <= b[15], '| os(17) = 13072 <= b(17) =', b[17], ':', 13072 <= b[17])
print('os(r) <= b(r) for the given pairs r = 3..13:', all(osg[r] <= b[r] for r in range(3, 14, 2)))
print('RESULT: eb_more done')
