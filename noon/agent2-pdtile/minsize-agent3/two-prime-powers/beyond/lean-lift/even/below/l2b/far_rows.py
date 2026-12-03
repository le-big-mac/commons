# far_rows.py -- TEST (not part of the proof): the integer rows of single sizes beyond 602, every first split
# (mode all) or the first splits on a grid (mode grid G), with the numbers of the table up to 200 and the
# integer parts of the hypothesised bounds for every size from 201 to m - 1.  Reports the largest share of
# each kind, apart for the heavy rows and for the rows that are not heavy.
# usage: far_rows.py which MODE[:G] m1 m2 ... [nu=a/b]
import sys, time
from l2lib import *

which, mode = sys.argv[1], sys.argv[2]
sizes = [int(a) for a in sys.argv[3:] if a.isdigit()]
kw = {}
for a in sys.argv[3:]:
    if a.startswith('nu='):
        kw['nu'] = Fr(a[3:])
g = int(mode.split(':')[1]) if ':' in mode else 0
T = load(which, maxsize=max(sizes), **kw)
T.iterE = True
print('# TEST far_rows: table %s; nu = %s, Ubar = %s, Wbar = %s, Vbar = %s, ubar(r) = %s + %s/r; mode %s'
      % (which, T.nu, T.Ubar, T.Wbar, T.Vbar, T.uA, T.uB, mode))


def grid_splits(m, g):
    yield (m,)
    for c in range(1, m // 2 + 1):
        yield (m - c, c)
    zs = set(range(1, 41)) | {v for v in range(41, m // 3 + 1) if (v - 40) % g in (0, 1)} | {m // 3 - j for j in range(3)}
    for z in sorted(zs):
        if z < 1 or z > m // 3:
            continue
        top = (m - z) // 2
        ys = set(range(z, z + 4)) | {v for v in range(z, top + 1) if (v - z) % g in (0, 1)} \
            | set(range(198 - z, 206 - z)) | {top - j for j in range(4)}
        for y in sorted(ys):
            if z <= y <= top:
                yield (m - y - z, y, z)


allok = True
for m in sizes:
    t0 = time.time()
    unit = T.M[m]
    best = {}
    n_rows = 0
    it = splits(m) if not g else grid_splits(m, g)
    if m % 2 == 0:
        own = T.NP[m]
        for sp in it:
            n_rows += 1
            k, n = even_row(T, sp)
            key = (k, 'heavy' if heavy(sp) else 'not heavy')
            if n > best.get(key, (-1,))[0]:
                best[key] = (n, sp)
        for key in sorted(best):
            n, sp = best[key]
            sh = Fr(own + n, unit)
            if sh > T.Ubar:
                allok = False
            print('m = %d\t%s\t%s\tlargest share %s\tat %s%s' % (m, key[0], key[1], dec(sh), str(sp).replace(' ', ''), '' if sh <= T.Ubar else '\tABOVE Ubar'))
    else:
        own = T.NU[m]
        for sp in it:
            n_rows += 1
            k, n, o = odd_row(T, sp)
            key = (k, 'heavy' if heavy(sp) else 'not heavy')
            if n > best.get(key, (-1,))[0]:
                best[key] = (n, sp)
            key = (k + '/os', key[1])
            if o > best.get(key, (-1,))[0]:
                best[key] = (o, sp)
        for key in sorted(best):
            n, sp = best[key]
            sh = Fr(own + n, unit)
            lim = T.Vbar if key[0].endswith('/os') else T.Wbar
            if sh > lim:
                allok = False
            print('m = %d\t%s\t%s\tlargest share %s\tat %s%s' % (m, key[0], key[1], dec(sh), str(sp).replace(' ', ''), '' if sh <= lim else '\tABOVE ITS BOUND'))
    print('# m = %d: first splits formed %d (%s); seconds %.1f' % (m, n_rows, 'all' if not g else 'grid %d' % g, time.time() - t0))
    sys.stdout.flush()
print('# RESULT:', 'no row above its bound' if allok else 'A ROW IS ABOVE ITS BOUND')
