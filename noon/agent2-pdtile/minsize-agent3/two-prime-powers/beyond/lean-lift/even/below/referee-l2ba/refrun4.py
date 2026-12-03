# refrun4.py LO HI [cmp] -- every first split of every size from LO to HI by my own rules (reflib.py), (*) in integers;
# with "cmp": each row's number also held against the author's l2lib.py (read only; imported, not changed), row by row.
import sys, time
from fractions import Fraction as Fr
from reflib import Num, splits, up6

lo, hi = int(sys.argv[1]), int(sys.argv[2])
cmp_ = 'cmp' in sys.argv
T = Num(hi)
M, Z = T.M, T.Z
if cmp_:
    sys.path.insert(0, '/home/agent3/lean/lift-check/even/below/l2b')
    import l2lib
    L = l2lib.load('circ', maxsize=hi)
    for r in range(1, hi + 1):
        assert L.b[r] == T.b[r] and L.O[r] == T.O[r]
        if r % 2 == 0:
            assert L.NP[r] == T.NP[r]
        assert L.NU[r] == T.NU[r]
        if r % 2 == 1 and r >= 3:
            assert L.os[r] == T.os[r]
t0 = time.time()
nrows = 0; fails = 0; ndiff = 0
best = {}
for m in range(lo, hi + 1):
    T._rows.clear()
    if cmp_:
        L.C.clear()
    for sp in splits(m):
        nrows += 1
        if m % 2 == 0:
            k, row = T.even_row(sp)
            if cmp_ and l2lib.even_row(L, sp)[1] != row:
                ndiff += 1
            tot = T.NP[m] + row
            if 4 * tot > Z[m]:
                fails += 1
            key = (tot * 10**9 // Z[m], m, sp)
            if key > best.get(k, (-1,)):
                best[k] = key
        else:
            res = T.odd_row(sp)
            k, row, osn = res[0], res[1], res[2]
            if cmp_:
                lr = l2lib.odd_row(L, sp)
                if lr[1] != row or lr[2] != osn:
                    ndiff += 1
            tot = T.NU[m] + row; tos = T.NU[m] + osn
            if 4 * tot > 3 * M[m] or 20 * tos > 11 * M[m]:
                fails += 1
            key = (tot * 10**9 // M[m], m, sp)
            if key > best.get(k, (-1,)):
                best[k] = key
            key = (tos * 10**9 // M[m], m, sp)
            if key > best.get(k + '/os', (-1,)):
                best[k + '/os'] = key
print('sizes %d to %d: first splits %d; rows that fail (*): %d%s; seconds %.0f'
      % (lo, hi, nrows, fails, ('; rows whose number differs from the author\'s l2lib.py: %d' % ndiff) if cmp_ else '', time.time() - t0))
for k in sorted(best):
    v, m, sp = best[k]
    print('    %-6s largest share (cut at nine places) 0.%09d at the size %d, row %s' % (k, v, m, sp))
print('RESULT: done')
