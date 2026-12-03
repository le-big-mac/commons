# look2d.py -- second look: rows of three odd classes of at least three whose row's number is above 11/20 (they too need (O6))
from reflib import *
load_table()
for m, cl in ((601, (595, 3, 3)), (601, (597, 3, 1)), (601, (599, 2)), (601, (597, 4)), (207, (201, 3, 3))):
    k, row, osn = odd_row(cl)
    print(m, cl, k, 'row', dec_up(Fr(NU(m) + row, M(m))), '; number of (O6)', dec_up(Fr(NU(m) + osn, M(m))), '; row above 11/20:', 20 * (NU(m) + row) > 11 * M(m))
n = 0; ex = []
m = 601
for r in range(3, m // 3 + 1, 2):
    for q in range(r, (m - r) // 2 + 1, 2):
        p = m - q - r
        k, row, osn = odd_row((p, q, r))
        assert k == 'O3'
        if 20 * (NU(m) + row) > 11 * M(m):
            n += 1; ex.append((p, q, r))
        assert 20 * (NU(m) + osn) <= 11 * M(m)
print('601: rows of three odd classes of at least three with the row\'s number above 11/20:', n, ex[:6], '; their numbers of (O6) all at most 11/20 (asserted)')
print('RESULT look2d done')
