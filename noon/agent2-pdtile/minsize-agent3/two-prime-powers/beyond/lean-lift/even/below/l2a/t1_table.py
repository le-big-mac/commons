# t1_table.py -- test of the row functions on T200's numbers: from the numbers of the smaller sizes (and the size's own
# NP or NU) my rules must give T200's X(m) (even m), b(r) and os(r) (odd r), with the same largest row.
# usage: t1_table.py circ|star FROM TO
import sys, time
import tail_lib as tl

which, lo, hi = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
N = tl.Numbers(which)
raw = open(tl.BELOW + '/t200/numbers-200-%s.tsv' % which, encoding='utf-8').read().rstrip('\n').split('\n')[2:]
rowname = {}
for l in raw:
    f = l.split('\t')
    rowname[int(f[0])] = (f[4], f[8] if len(f) > 8 else '')
t0 = time.time()
bad = 0
nrows = 0
for m in range(lo, hi + 1):
    best = (-1, None); bos = (-1, None)
    for sp, k, v, w in tl.size_rows(N, m):
        nrows += 1
        if v > best[0]:
            best = (v, sp)
        if w is not None and w > bos[0]:
            bos = (w, sp)
    name = '(' + ','.join(str(t) for t in best[1]) + ')'
    if m % 2 == 0:
        ok = (tl.Z(m) + best[0] == N.b[m]) and name == rowname[m][0]
    else:
        nos = '(' + ','.join(str(t) for t in bos[1]) + ')'
        ok = (best[0] == N.b[m]) and (bos[0] == N.os[m]) and name == rowname[m][0] and nos == rowname[m][1]
    if not ok:
        bad += 1
        print('DIFFERS at', m, best, bos, rowname[m])
    if m in (198, 199, 200):
        if m % 2 == 0:
            print('m = %d: my X(m) = Z(m) + largest row = %d at %s; T200: %d at %s; equal: %s' % (
                m, tl.Z(m) + best[0], name, N.b[m], rowname[m][0], tl.Z(m) + best[0] == N.b[m]))
        else:
            print('r = %d: my b(r) = %d at %s, my os(r) = %d at %s; T200: %d, %d; equal: %s' % (
                m, best[0], name, bos[0], nos, N.b[m], N.os[m], best[0] == N.b[m] and bos[0] == N.os[m]))
print('statement %s, sizes %d to %d: %d first splits formed; sizes that differ from T200 (number or largest row): %d; %.1f s' % (
    which, lo, hi, nrows, bad, time.time() - t0))
