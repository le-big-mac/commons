# look2b.py -- second look: the numbers of the text's test 9, formed again by my own rule functions (reflib.py)
from reflib import *
load_table()
def share(m, cl):
    if m % 2 == 0:
        k, row = even_row(cl); return Fr(NP(m) + row, M(m))
    k, row, osn = odd_row(cl); return Fr(NU(m) + row, M(m))
TEXT_E = {20000: ('0.191902', '0.196992'), 30000: ('0.214136', '0.213459'), 40000: ('0.214113', '0.213295'),
          60000: ('0.214089', '0.213131'), 100000: ('0.214071', '0.213000')}
TEXT_O = {20001: ('0.371998', '0.376775'), 30001: ('0.394199', '0.394057'), 40001: ('0.394163', '0.394022'),
          60001: ('0.394127', '0.393987'), 100001: ('0.394098', '0.393958')}
MINE = {20000: '0.196992', 30000: '0.214136', 40000: '0.214113', 60000: '0.214089', 100000: '0.214071',
        20001: '0.376775', 30001: '0.394199', 40001: '0.394163', 60001: '0.394127', 100001: '0.394098'}   # my first look's largest rows
n = 0
for m, (t1, t2) in TEXT_E.items():
    a = dec_up(share(m, (m - 214, 201, 13))); b_ = dec_up(share(m, (m - 202, 191, 11)))
    assert (a, b_) == (t1, t2), (m, a, b_)
    assert max(a, b_) == MINE[m]
    n += 2
    print(m, a, b_, 'equal to the text; the larger is my first look\'s number')
for m, (t1, t2) in TEXT_O.items():
    a = dec_up(share(m, (m - 214, 202, 12))); b_ = dec_up(share(m, (m - 202, 190, 12)))
    assert (a, b_) == (t1, t2), (m, a, b_)
    assert max(a, b_) == MINE[m]
    n += 2
    print(m, a, b_, 'equal to the text; the larger is my first look\'s number')
print('single rows formed and asserted equal to the text:', n)
# the blocks: rows of mixed parity with 201 to 230 elements in the two small classes and the smaller from 2 to 41
for m in (30000, 30001):
    best = (Fr(0), None); cnt = 0
    for t in range(201, 231):
        for r in range(2, 42):
            q = t - r
            if q < r:
                continue
            p = m - t
            cl = (p, q, r)
            odd = [s for s in cl if s % 2 == 1]
            if m % 2 == 0 and len(odd) != 2:
                continue
            if m % 2 == 1 and len(odd) != 1:
                continue
            if 1 in cl:
                continue
            cnt += 1
            v = share(m, cl)
            if v > best[0]:
                best = (v, cl)
    print('m = %d: rows of the block %d; largest %s at %s' % (m, cnt, dec_up(best[0]), best[1]))
    assert cnt == 900
    assert (dec_up(best[0]), best[1]) == (('0.214136', (29786, 201, 13)) if m == 30000 else ('0.394199', (29787, 202, 12)))
print('RESULT look2b: the twenty single rows and the two blocks of 900 are as test 9 says')
