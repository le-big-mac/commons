# second look, three small things: roundings of 0.698820, 0.541022, 0.735656; where the row (m-202,190,12) meets its form
import sys, time
from fractions import Fraction as Fr
sys.path.insert(0, '/home/agent3/lean/lift-check/even/below/referee-l2ac')
import rl_rules2 as L
from rl_rules2 import M, Z
CIRC = '/home/agent3/lean/lift-check/even/below/t200/numbers-200-circ.tsv'
t0 = time.time()
N, head, tab = L.table_numbers(path=CIRC)


def d6(v, mode='near'):
    v = Fr(v)
    return L.dec6(v.numerator, v.denominator, mode)


# (i) the factor at (201, 25) with W, V for 201
W, V, U = Fr(3, 4), Fr(11, 20), Fr(1, 4)
by, sy = W, V
bz, sz = Fr(N.b[25], M(25)), Fr(N.os[25], M(25))
k = by * bz - (by - sy) * (bz - sz) / 2 + U * by * bz
print('(i) factor at (201, 25): down', d6(k, 'down'), 'near', d6(k), 'up', d6(k, 'up'))
# (ii) with 7 for 0.85: the rows (202, 5) of 207 and (199, 1, 1) of 201
N7, _, _ = L.table_numbers(path=CIRC, uc=(7, 1))
k_, num, o6 = L.row_odd(N7, 207, (202, 5))
print('(ii) c = 7: (O6) of (202, 5) of 207: down', d6(Fr(o6, M(207)), 'down'), 'near', d6(Fr(o6, M(207))), 'up', d6(Fr(o6, M(207)), 'up'))
k_, num, o6 = L.row_odd(N7, 201, (199, 1, 1))
print('     c = 7: number of (199, 1, 1) of 201: down', d6(Fr(num, M(201)), 'down'), 'near', d6(Fr(num, M(201))), 'up', d6(Fr(num, M(201)), 'up'))


# (iii) the row (m - 202, 190, 12) and its form: the first odd size at which they are the same number
def rowform(m):
    k_, num, o6 = L.row_odd(N, m, (m - 202, 190, 12))
    x, y, z = m - 202, 190, 12
    form = N.NU(m) + (N.NU(x + y) << z) + N.B(x) * N.B(y) * N.B(z)
    return num, form


lo, hi = 20001, 30001      # row < form at lo, row = form at hi
assert rowform(lo)[0] < rowform(lo)[1] and rowform(hi)[0] == rowform(hi)[1]
while hi - lo > 2:
    mid = (lo + hi) // 2
    if mid % 2 == 0:
        mid += 1
    if mid >= hi:
        mid = hi - 2
    a, b = rowform(mid)
    if a == b:
        hi = mid
    else:
        lo = mid
print('(iii) row < form at', lo, '; row = form at', hi)
for m in (lo - 2, lo, hi, hi + 2, hi + 4):
    a, b = rowform(m)
    print('     m =', m, 'row', d6(Fr(a, M(m))), 'form', d6(Fr(b, M(m))), 'equal:', a == b)
# is the row equal to the form at every odd size from hi to hi + 400, and falling there?
ok = True
prev = None
for m in range(hi, hi + 402, 2):
    a, b = rowform(m)
    v = Fr(a, M(m))
    if a != b or (prev is not None and not v < prev):
        ok = False
    prev = v
print('     at every odd size from', hi, 'to', hi + 400, 'the row is the form and falls:', ok)
a, b = rowform(hi)
print('     the largest of the row at the sizes formed: ', d6(Fr(a, M(hi)), 'up'), 'at', hi, '(rounded up); J4a constant 0.513526')
print('seconds', round(time.time() - t0, 1))
