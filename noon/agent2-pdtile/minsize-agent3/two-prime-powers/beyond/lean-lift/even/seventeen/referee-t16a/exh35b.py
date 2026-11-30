# Referee: ALL multisets of sixteen elements of Z_35 whose classes modulo 5 have the given sizes (one full group at level 1
# of 5), up to the symmetries of the count (any permutation of the classes modulo 5 that keeps the sizes, any permutation
# of the classes modulo 7: the vanishing at 5, 7, 35 depends only on the 5 x 7 table of multiplicities up to these).
# For each: exact N' (signings outside sum 0 bad at 5, 7 or 35), N_5, and, when N' > N_5, the whole checker.
# usage: exh35.py 4,4,4,2,2 [part of parts, e.g. 0/2]
import sys, time, itertools
import numpy as np
import rlib, rcheck

rows = tuple(int(x) for x in sys.argv[1].split(','))
part, parts = (int(x) for x in sys.argv[2].split('/')) if len(sys.argv) > 2 else (0, 1)
t0 = time.time()
perms = [p for p in itertools.permutations(range(5)) if all(rows[p[i]] == rows[i] for i in range(5))]
res35 = [[rlib.crt((r, c), (5, 7)) for c in range(7)] for r in range(5)]


def fill(row, blocks, cols):
    """orderly generation: the columns equal so far form blocks; in each block the new entries do not increase"""
    if row == 5:
        yield cols
        return
    total = rows[row]
    order = [c for b in blocks for c in b]
    bound = {}
    for b in blocks:
        for i, c in enumerate(b):
            bound[c] = b[i - 1] if i else None

    def rec(pos, rem, vals):
        if pos == 7:
            if rem == 0:
                yield vals
            return
        c = order[pos]
        mx = rem if bound[c] is None else min(rem, vals[bound[c]])
        for x in range(mx, -1, -1):
            vals[c] = x
            yield from rec(pos + 1, rem - x, vals)
        vals[c] = 0

    for vals in rec(0, total, [0] * 7):
        nb = []
        for b in blocks:
            cur = [b[0]]
            for c in b[1:]:
                if vals[c] == vals[cur[0]]:
                    cur.append(c)
                else:
                    nb.append(cur)
                    cur = [c]
            nb.append(cur)
        yield from fill(row + 1, nb, [cols[c] + (vals[c],) for c in range(7)])


E, _, _, ssum = rlib.signs(16)
ntab = ncanon = ndone = 0
hist = {}
by7 = {}
fails = 0
worst = (0, None)
for cols in fill(0, [list(range(7))], [()] * 7):
    ntab += 1
    key = tuple(sorted(cols, reverse=True))
    canon = True
    for p in perms:
        img = tuple(sorted((tuple(col[p[i]] for i in range(5)) for col in cols), reverse=True))
        if img > key:
            canon = False
            break
    if not canon:
        continue
    ncanon += 1
    if ncanon % parts != part:
        continue
    ndone += 1
    B = [res35[r][c] for c in range(7) for r in range(5) for _ in range(cols[c][r])]
    bad = rlib.badsets(B, 35)
    F0 = bad[1]
    n5 = 2 * int((bad[5] & ~F0).sum())
    npr = 2 * int(((bad[5] | bad[7] | bad[35]) & ~F0).sum())
    extra = npr - n5
    hist[extra] = hist.get(extra, 0) + 1
    if extra > 8:
        fails += 1
        print('FAILURE: N\' = %d, N_5 = %d: %s' % (npr, n5, sorted(B)), flush=True)
    if True:
        f, fo, fr, info = rcheck.analyse(B, 35)
        k = ('N_7x not empty' if info['N7x'] else 'N_7x empty', extra, info['N7c'], info['N7x_out'])
        by7[k] = by7.get(k, 0) + 1
        if f or fo or fr:
            fails += 1
            print('FAILURE:', f, fo, fr, sorted(B), flush=True)
        if extra > worst[0]:
            worst = (extra, sorted(B))
print('classes %s modulo 5 on Z_35: tables up to the order of the columns %d; up to the symmetries %d; counted in this part (%d/%d) %d; seconds %.0f; failures %d'
      % (rows, ntab, ncanon, part, parts, ndone, time.time() - t0, fails))
print('number of multisets by |N\'| - |N_5|:', dict(sorted(hist.items())))
print('all multisets by (N_7x empty or not, |N\'| - |N_5|, |N_7c|, |N_7x minus N_5|):')
for k in sorted(by7, key=str):
    print('  ', k, by7[k])
print('largest |N\'| - |N_5|: %d at %s' % worst)
print('false positives of the modular filter:', rlib.FALSEPOS[0])
