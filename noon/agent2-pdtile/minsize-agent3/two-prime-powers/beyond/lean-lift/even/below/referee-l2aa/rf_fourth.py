# Referee's run 4: (a) my reading of R's rules gives T200's file at the sizes 18..200 (b, os; X - Z);
# (b) every row of the sizes given above 200 within the constants (a part of (P1), by my own row functions).
# usage: rf_fourth.py table | rf_fourth.py p1 FROM TO
import sys, time
from fractions import Fraction as Fr
from rf_lib import *
from rf_second_splits import splits

t0 = time.time()
N = Nums()
if sys.argv[1] == 'table':
    diff = []; nrows = 0
    for m in range(18, 201):
        big = 0; bigo = 0
        for cl in splits(m):
            nrows += 1
            if m % 2 == 0:
                big = max(big, row_even(N, cl))
            else:
                v, w = row_odd(N, cl)
                big = max(big, v); bigo = max(bigo, w)
        if m % 2 == 0:
            if Z(m) + big != TB[m]: diff.append(m)
        else:
            if big != TB[m] or bigo != TOS[m]: diff.append(m)
    print('sizes 18 to 200: %d first splits; sizes at which my rows do not give the file\'s b (X = Z + largest row) or os: %s; %.1f s' % (nrows, diff, time.time() - t0))
else:
    lo, hi = int(sys.argv[2]), int(sys.argv[3])
    tot = 0; be = (Fr(0), None); bo = (Fr(0), None); bs = (Fr(0), None)
    for m in range(lo, hi + 1):
        Mm = M(m)
        for cl in splits(m):
            tot += 1
            if m % 2 == 0:
                v = row_even(N, cl)
                assert 4 * v <= Mm, (m, cl)
                q = Fr(v, Mm)
                if q > be[0]: be = (q, cl)
            else:
                v, w = row_odd(N, cl)
                assert 4 * v <= 3 * Mm and 20 * w <= 11 * Mm, (m, cl)
                q = Fr(v, Mm); qo = Fr(w, Mm)
                if q > bo[0]: bo = (q, cl)
                if qo > bs[0]: bs = (qo, cl)
        if m % 20 == 0:
            print('  reached', m, round(time.time() - t0, 1), 's'); sys.stdout.flush()
    print('sizes %d to %d: %d first splits, every row within its constant (asserted); largest even row %s at %s; largest odd number %s at %s; largest (O6) %s at %s; %.1f s'
          % (lo, hi, tot, dec(be[0]), be[1], dec(bo[0]), bo[1], dec(bs[0]), bs[1], time.time() - t0))
