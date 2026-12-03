# Test: from the numbers of the smaller sizes my rule functions must give T200's table (I circ) at every size 18..200.
import sys, hashlib, time
from rlib_c import *

path = sys.argv[1]
t0 = time.time()
print('sha256 of the number file:', hashlib.sha256(open(path, 'rb').read()).hexdigest())
head, rows = read_t200(path)
print('head line:', head.strip())
T = Tab(200)
load_below18(T)
# the "Given" numbers NP(18..24), NU(19..23) against the file's third column
for r in (18, 20, 22, 24):
    assert rows[r]['N'] == NP_GIVEN[r // 2 - 1], r
for r in (19, 21, 23):
    assert rows[r]['N'] == NU_GIVEN[(r - 1) // 2], r
nsplit = 0; bad = 0; sizes = 0; osle = 0
for m in range(18, 201):
    assert m in rows, m
    R = rows[m]
    if m % 2 == 0:
        T.NP[m] = R['N']; T.NU[m] = T.Z[m] + R['N']; T.P[m] = R['N']
        best = -1; brow = None
        for sp in splits(m):
            nsplit += 1
            k, num = T.even_row(m, sp)
            if num > best:
                best, brow = num, sp
        X = T.Z[m] + T.NP[m] + best
        ok = (X == R['b']) and (T.NP[m] + best == R['lnum'])
        if not ok:
            bad += 1; print('DIFF even', m, X, R['b'], brow, R['lrow'])
        # closes
        assert X * X * m < 4 ** m, m
        T.b[m] = X; T.O[m] = X - T.Z[m]
    else:
        T.NU[m] = R['N']; T.P[m] = R['N']
        best = -1; bos = -1; brow = None; borow = None
        for sp in splits(m):
            nsplit += 1
            k, num, osn = T.odd_row(m, sp)
            assert osn <= num, (m, sp)
            if num > best:
                best, brow = num, sp
            if osn > bos:
                bos, borow = osn, sp
        bb = T.NU[m] + best; oo = T.NU[m] + bos
        ok = (bb == R['b']) and (oo == R['os']) and (bb == R['lnum'])
        if not ok:
            bad += 1; print('DIFF odd', m, bb, R['b'], oo, R['os'], brow, R['lrow'], borow, R['osrow'])
        assert oo <= bb
        osle += 1
        T.b[m] = bb; T.O[m] = bb; T.os[m] = oo
    sizes += 1
# evenness of everything
ev = all(v % 2 == 0 for lst in (T.b, T.os, T.NP, T.NU) for v in lst if v is not None)
print('sizes compared:', sizes, 'first splits formed:', nsplit, 'sizes that differ:', bad, 'os<=b asserted at odd sizes:', osle)
print('all numbers even:', ev)
# constants for all sizes: largest b/Z at even sizes, b/M and os/M at odd sizes, on the table 1..200
from fractions import Fraction as F
be = max((F(T.b[r], T.Z[r]), r) for r in range(2, 201, 2))
bo = max((F(T.b[r], T.M[r]), r) for r in range(1, 201, 2))
oo = max((F(T.os[r], T.M[r]), r) for r in range(3, 201, 2))
def six(fr):
    n = fr.numerator * 10 ** 6
    return '%d/1e6 (down) %s exact=%s' % (n // fr.denominator, 'exact' if n % fr.denominator == 0 else 'up %d' % (n // fr.denominator + 1), fr if fr.denominator < 10**6 else '')
print('largest b/Z even:', be[1], six(be[0]))
print('largest b/M odd:', bo[1], six(bo[0]), 'all sizes with that value:', [r for r in range(1, 201, 2) if F(T.b[r], T.M[r]) == bo[0]])
print('largest os/M odd:', oo[1], six(oo[0]))
print('odd sizes with b > 3/4 M:', [r for r in range(1, 201, 2) if 4 * T.b[r] > 3 * T.M[r]])
print('odd sizes with os > 11/20 M:', [r for r in range(3, 201, 2) if 20 * T.os[r] > 11 * T.M[r]])
print('even sizes with O > 1/4 Z:', [r for r in range(2, 201, 2) if 4 * T.O[r] > T.Z[r]])
# largest O/Z, NP/Z, NU/M
oz = max((F(T.O[r], T.Z[r]), r) for r in range(2, 201, 2)); print('largest O/Z even:', oz[1], six(oz[0]))
print('RESULT t200test: differ =', bad, 'seconds %.1f' % (time.time() - t0))
