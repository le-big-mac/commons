# t_test.py -- test of the rule functions on T200's numbers: every size from 18 to 200 is formed
# again from the numbers of the smaller sizes (and its own NP or NU) and held against T200's file.
import sys, time
from l2lib import *

which = sys.argv[1] if len(sys.argv) > 1 else 'circ'
T = load(which, hyp=False)
t0 = time.time()
nrows = 0; bad = 0; rowdiff = 0
for m in range(18, 201):
    if m % 2 == 0:
        best = -1; bsp = None
        for sp in splits(m):
            nrows += 1
            k, n = even_row(T, sp)
            if n > best:
                best, bsp = n, sp
        X = T.Z[m] + T.NP[m] + best
        fX, frow, fnum = T.file[m]
        ok = (X == fX and T.NP[m] + best == fnum)
        if frow.replace(' ', '') != str(bsp).replace(' ', ''):
            rowdiff += 1
        if not ok:
            bad += 1
            print('DIFFERENT at', m, X, fX, bsp, frow)
        if m in (26, 40, 100, 198, 200):
            print('even', m, 'X =', X, 'largest row', bsp, 'file:', fX, frow, 'equal' if ok else 'DIFFERENT')
    else:
        best = -1; bos = -1; bsp = osp = None
        for sp in splits(m):
            nrows += 1
            k, n, o = odd_row(T, sp)
            assert o <= n
            if n > best:
                best, bsp = n, sp
            if o > bos:
                bos, osp = o, sp
        fb, frow, fos, fosrow = T.file[m]
        ok = (T.NU[m] + best == fb and T.NU[m] + bos == fos)
        if frow.replace(' ', '') != str(bsp).replace(' ', '') or fosrow.replace(' ', '') != str(osp).replace(' ', ''):
            rowdiff += 1
        if not ok:
            bad += 1
            print('DIFFERENT at', m, T.NU[m] + best, fb, T.NU[m] + bos, fos, bsp, osp)
        if m in (19, 25, 199):
            print('odd', m, 'b =', T.NU[m] + best, bsp, 'os =', T.NU[m] + bos, osp, 'file:', fb, frow, fos, fosrow,
                  'equal' if ok else 'DIFFERENT')
print('statement', which, ': sizes 18 to 200 formed again from the smaller sizes:', 183 - bad, 'of 183 sizes equal to the file (X or b, os);',
      'sizes whose largest row (or largest os row) is named otherwise:', rowdiff)
print('first splits formed:', nrows, '(T200 has 233836)')
print('seconds: %.1f' % (time.time() - t0))
assert bad == 0 and nrows == 233836
print('RESULT: TEST ON T200 PASSED')
