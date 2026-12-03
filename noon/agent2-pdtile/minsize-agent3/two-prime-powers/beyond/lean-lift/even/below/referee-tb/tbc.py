# tbc.py : variant C once more, with os(25..37) and the room at 38; and Statement 4 at 24 alone
from math import isqrt
import tbrules as R
import tbrun as V
T0, _ = V.base(); res0 = V.recursion(T0)
for first in (24, 18):
    T, _ = V.base()
    for m in range(first, 25):
        rows, took = R.form(T, m)
        big = max(n for (_, n, _, _) in rows)
        if m % 2 == 0: T.b[m] = R.Z(m) + big
        else:
            T.b[m] = big; T.os[m] = max(o for (_, _, o, _) in rows); assert T.os[m] <= T.b[m]
    res = V.recursion(T)
    print('from', first, 'os(25..37):', [res[m]['os'] for m in range(25, 39, 2)])
    print('   os differs from the theorem\'s at:', [(m, res0[m]['os'], res[m]['os']) for m in range(25, 39, 2) if res0[m]['os'] != res[m]['os']])
    print('   b(25..37) the theorem\'s:', [res[m]['b'] for m in range(25, 39, 2)] == [res0[m]['b'] for m in range(25, 39, 2)])
    lim = isqrt((4 ** 38 - 1) // 38)
    print('   X(38) =', res[38]['X'], 'room', lim - res[38]['X'], 'largest row', res[38]['at'][0][0], 'X(26..36) the theorem\'s:', all(res[m]['X'] == res0[m]['X'] for m in range(26, 38, 2)))
