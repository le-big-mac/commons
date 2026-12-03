# Test: from the numbers of the smaller sizes, T200's table (I circ) at every size from 18 to 200.
import sys, time
sys.path.insert(0, '/home/agent3/lean/lift-check/even/below/referee-l2ac')
from rl_rules import *

t0 = time.time()
N, head, tab = base_numbers()
print('head line:', head)
nrows = 0
bad = []
diff_rows = []
for m in range(18, 201):
    c = tab[m]
    best = None
    besto = None
    for sp in splits(m):
        nrows += 1
        if m % 2 == 0:
            cv = cover_even(sp)
            assert sum(cv) == 1, (m, sp, cv)
            kind, num = row_even(N, m, sp)
            if best is None or num > best[0]:
                best = (num, sp, kind)
        else:
            cv = cover_odd(sp)
            assert sum(cv) == 1, (m, sp, cv)
            kind, num, o6 = row_odd(N, m, sp)
            assert o6 <= num
            if best is None or num > best[0]:
                best = (num, sp, kind)
            if besto is None or o6 > besto[0]:
                besto = (o6, sp, kind)
    if m % 2 == 0:
        X = Z(m) + best[0]
        N.b[m] = X
        ok = (X == int(c[3]) and best[0] == int(c[6]))
        closes = X * X * m < 4 ** m
        if not ok or (closes != (c[12] == 'yes')):
            bad.append((m, X, c[3], best))
        if '(' + ','.join(map(str, best[1])) + ')' != c[4]:
            diff_rows.append((m, best[1], c[4]))
    else:
        N.b[m] = best[0]
        N.os[m] = besto[0]
        ok = (best[0] == int(c[3]) and best[0] == int(c[6]) and besto[0] == int(c[7]))
        if not ok:
            bad.append((m, best, besto, c[3], c[7]))
        if '(' + ','.join(map(str, best[1])) + ')' != c[4]:
            diff_rows.append((m, best[1], c[4]))
        if '(' + ','.join(map(str, besto[1])) + ')' != c[8]:
            diff_rows.append((m, 'os', besto[1], c[8]))
        assert besto[0] <= best[0]
print('first splits of the sizes 18 to 200:', nrows)
print('sizes with a number other than the file\'s:', bad)
print('sizes where my largest row is another split than the file names (ties possible):', diff_rows)
print('all even:', all(v % 2 == 0 for d in (N.NP, N.NUo, N.b, N.os) for v in d.values()))
print('seconds', round(time.time() - t0, 1))
