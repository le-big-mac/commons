# cmpr200.py NAME -- after my own runs: every row of every size from 18 to 200 against the rule functions of R's
# author (below/r/rules_r.py and rules4_r.py, imported from R's folder; nothing is written there; python -B).
# R's functions take the numbers as arguments; they are handed the numbers of my table (statement NAME).
# Even rows: the three terms E, II other, III (with (R6'') and rule D).  Odd rows: the row's number and the number of
# (O6) WITHOUT Remark O7 (R's function has none).
import sys
import inputs200, core200
import rowsb200 as Bf
from core200 import Sw, splits, Z
sys.path.append(inputs200.BASE + '/below/r')
import rules_r, rules4_r

name = sys.argv[1]
given = inputs200.t24_given()
star, circ = inputs200.sa_rows()
NP = dict(star if name == 'star' else circ)
U = {}
for line in open('u-odd.tsv').read().split('\n')[1:]:
    if line:
        f = line.split('\t')
        U[int(f[0])] = int(f[1])
res = core200.recursion(given, NP, U, 200, both=False, near=False)
H = res['H']
b, osv, npv, nuv = H.bv, H.osv, H.npv, H.nuv
nut = lambda r: nuv[r] if r % 2 else Z(r) + npv[r]
npt = lambda r: nuv[r] if r % 2 else npv[r]
sw = Sw({'D': True, 'R4p': True, 'R6pp': True, 'O7': False})
H.cur = 10 ** 9            # the guard is not at work here: the numbers are those of the finished table
ne = no = 0
de = []
do = []
for s in range(18, 201):
    assert splits(s) == rules_r.splits(s)
    for sp in splits(s):
        if s % 2 == 0:
            lab, E, II, III, N, row = Bf.even_pieces(sp, H, sw)
            e2, ii2, iii2, kind = rules4_r.even_row(sp, b=b, os=osv, nut=nut, npt=npt, with6pp=True, withD=True)
            ne += 1
            if (E, II, III) != (e2, ii2, iii2):
                de.append((sp, (E, II, III), (e2, ii2, iii2)))
        else:
            lab, E, II, III, N, row, osn = Bf.odd_pieces(sp, H, sw)
            ii2, iii2, iio2, kind = rules_r.odd_row(sp, b=b, nut=nut, npt=npt)
            no += 1
            if (row, osn) != (N + ii2 + iii2, N + iio2 + iii2):
                do.append((sp, lab, (row, osn), (N + ii2 + iii2, N + iio2 + iii2)))
print('statement %s: even sizes 18 to 200: E, II other, III equal to R\'s function in %d of %d rows' % (name, ne - len(de), ne))
print('statement %s: odd sizes 19 to 199: the row\'s number and the number of (O6) without Remark O7 equal in %d of %d rows' % (name, no - len(do), no))
for d in de[:5]:
    print('   even difference', d)
kinds = {}
for sp, lab, mine, theirs in do:
    k = (lab, 'mine smaller' if mine[0] < theirs[0] else ('mine larger' if mine[0] > theirs[0] else 'row equal, os differs'))
    kinds.setdefault(k, []).append(sp)
for k, v in kinds.items():
    print('   odd differences of kind %s: %d rows, first %s, last %s' % (k, len(v), v[0], v[-1]))
