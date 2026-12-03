# tests200.py -- tests (1) and (2) of the brief, before anything is claimed.
import time
import inputs200, core200
import rowsa200 as A
import rowsb200 as Bf
from core200 import Hand, Sw, splits, cover_even, Z

given = inputs200.t24_given()
gB, gNP, gNU, gOS = given
U = {}
for line in open('u-odd.tsv').read().split('\n')[1:]:
    if line:
        f = line.split('\t')
        U[int(f[0])] = int(f[1])

# ---- test (1): J's numbers for NP(26..38) -> T26's statement (I)
J, XI, bIe, oddI, o15, o17 = inputs200.t26_numbers()
t0 = time.time()
res = core200.recursion(given, J, U, 38)
bad = 0
for m in range(26, 39, 2):
    ok = res[m]['X'] == XI[m] and res[m]['closes']
    bad += not ok
    print('test 1: X(%d) = %d  T26 X_I: %d  %s' % (m, res[m]['X'], XI[m], 'equal' if ok else 'DIFFERENT'))
for m in (18, 20, 22, 24):
    ok = res[m]['X'] == bIe[m]
    bad += not ok
    print('test 1: b(%d) = %d  T26 b_I: %d  %s' % (m, res[m]['X'], bIe[m], 'equal' if ok else 'DIFFERENT'))
for r in range(19, 38, 2):
    mine = (res[r]['b'], res[r]['os'], res[r]['NU'])
    ok = mine == oddI[r]
    bad += not ok
    print('test 1: r = %d (b, os, NU) = %s  T26: %s  %s' % (r, mine, oddI[r], 'equal' if ok else 'DIFFERENT'))
ok = (res[('os', 15)][0], res[('os', 17)][0]) == (o15, o17)
bad += not ok
print('test 1: os(15), os(17) by the rule = %d, %d  T26: %d, %d  %s; their rows: %s, %s' % (
    res[('os', 15)][0], res[('os', 17)][0], o15, o17, 'equal' if ok else 'DIFFERENT', res[('os', 15)][1], res[('os', 17)][1]))
nrows = sum(res[s]['rows'] for s in range(18, 39))
print('test 1: rows formed twice (functions A and B, asserted equal), sizes 18 to 38: %d' % nrows)
print('test 1: what the recursion took of T24\'s "Given":',
      ' '.join('%s:%s' % (k, sorted(t for kk, t in res['took_given'] if kk == k)) for k in ('b', 'NP', 'NU', 'os')))
print('TEST 1: %s (differences: %d); %.1f s' % ('PASSED' if bad == 0 else 'FAILED', bad, time.time() - t0))
assert bad == 0

# ---- test (2): T24's printed table at twenty-four with the numbers of T24's "Given"
tab = inputs200.t24_table()
H = Hand()
H.bv = dict(gB); H.npv = dict(gNP); H.nuv = dict(gNU); H.osv = dict(gOS)
H.cur = 24
assert sorted(tab) == sorted(splits(24))
for dflag in (True, False):
    opt = {'D': dflag, 'R4p': True, 'R6pp': False, 'O7': True}
    diff = 0
    cells = 0
    for sp in splits(24):
        hit = cover_even(sp)
        assert len(hit) == 1
        lab, E, II, III, N, row = Bf.even_pieces(sp, H, Sw(opt))
        assert A.even_row(sp, H, opt) == row
        mine = [E, II, III, N, row]
        first, two = tab[sp]
        cells += 5
        if mine != first:
            diff += 1
            print('test 2: row', sp, 'mine', mine, 'T24', first)
    print('test 2 (rule D %s, (R6) alone in the rows of mixed parity): rows that differ from T24\'s printed table: %d of 61 '
          '(five columns: equal sums, II other, III, N\', row; %d cells; the first number where a cell has two)' % (
              'on' if dflag else 'off', diff, cells))
    assert diff == 0
opt = dict(core200.ALL_ON)
smaller = []
for sp in splits(24):
    lab, E, II, III, N, row = Bf.even_pieces(sp, H, Sw(opt))
    assert A.even_row(sp, H, opt) == row
    if row != tab[sp][0][4]:
        assert row < tab[sp][0][4]
        smaller.append((sp, row))
print('test 2: with (R6\'\') beside (R6): rows smaller than T24\'s first number: %d: %s' % (len(smaller), smaller))
print('test 2: largest row at 24 with (R6\'\') beside (R6) and T24\'s "Given":', max((Bf.even_pieces(sp, H, Sw(opt))[5], sp) for sp in tab))
print('TEST 2: PASSED')
