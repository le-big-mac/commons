# tb3b.py : every row of the sizes 18 to 200, both statements, against the author's files of rows (read through gzip)
import gzip, time
import tbrules as R
import tb3
for which, fname in (('star', 'rows-star.tsv.gz'), ('circ', 'rows-circ.tsv.gz')):
    t0 = time.time()
    T, out = tb3.build(which, keep=True)
    au = {}
    with gzip.open(tb3.D200 + fname, 'rt', encoding='utf-8') as f:
        head = f.readline()
        for l in f:
            c = l.rstrip('\n').split('\t')
            sp = tuple(int(t) for t in c[1].strip('()').split(','))
            au[(int(c[0]), sp)] = c
    tot = diff = evrows = oddrows = splitdiff = 0
    kinds = {}
    seen = set()
    for m in range(18, 201):
        for sp, n, o, p in out[m]['rows']:
            c = au.get((m, sp))
            tot += 1; seen.add((m, sp))
            if c is None:
                diff += 1; print('MISSING in the author\'s file', which, m, sp); continue
            if m % 2 == 0:
                evrows += 1
                got = (int(c[3]), int(c[4]), int(c[5]), int(c[6]), int(c[7]), int(c[8]))
                mine = (p['E'], p['II'], p['III'], T.NP[m], n, n + R.Z(m))
                if got != mine:
                    diff += 1
                    if diff <= 5: print('DIFF', which, m, sp, got, mine)
                if m >= 26:
                    k = 'three even' if all(t % 2 == 0 for t in sp) and len(sp) == 3 else ('one element' if len(sp) == 3 and sp[2] == 1 else ('even + two odd' if len(sp) == 3 else 'one or two classes'))
                    kinds[k] = kinds.get(k, 0) + 1
            else:
                oddrows += 1
                if (int(c[7]), int(c[8])) != (n, o):
                    diff += 1
                    if diff <= 5: print('DIFF', which, m, sp, c[7], c[8], n, o)
    extra = [k for k in au if k not in seen]
    print('statement', which, ': rows compared', tot, '(even sizes', evrows, ', odd sizes', oddrows, ') differences', diff, '| rows of the author\'s file that I did not form:', len(extra),
          '| seconds', round(time.time() - t0, 1))
    print('   rows of the even sizes 26..200 by kind:', kinds, 'sum', sum(kinds.values()), '| rows of the odd sizes 19..199:', sum(out[m]['n'] for m in range(19, 200, 2)),
          '| rows of the even sizes 18..200:', sum(out[m]['n'] for m in range(18, 201, 2)))
