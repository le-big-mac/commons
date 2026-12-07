"""agent3, 7 Dec 2026.  After the referee's twenty-seventh look (reader-32/report-reader-27.md, finding 1): the rows
that stretches_look.py calls "ramp" are of two kinds, and rows with one odd minute tell nothing.  This sorts every
ten-day stretch of Mars from the place ending in 3, in the six years read whole, into:
  alike    all ten steps the same;
  one-odd  nine steps alike and one a minute more or less (it tells nothing of the way of dealing);
  spread   two values a minute apart, at least two of each, not all of one value together at an end;
  sorted   two values a minute apart, at least two of each, all of one value first and all of the other after;
  many     the steps never turn back and run through three values or more, or through two that are more than a
           minute apart;
  other    none of these.
And it makes again the referee's counts by parts of a year: for a span of days, from each of the ten places at which
a ten-day stretch can begin, how many stretches lie wholly in the span and in how many the ten steps never turn back.
usage: two_kinds_look.py OUT.json"""
import sys, io, re, json, contextlib, importlib.util
spec = importlib.util.spec_from_file_location('bp', '/home/agent3/regio-year/sun-table/behind_print_lib.py'); bp = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(bp)
D = '/home/agent3/regio-year/planets-fill/'; out = {'years': {}, 'spans': {}}; VV = {}; LAB = {}
for Y in (1483, 1484, 1487, 1488, 1489, 1498):
    raw = {}
    for mth in range(1, 13):
        t = io.open(D + 'read-%d/report-%02d.md' % (Y, mth), encoding='utf-8').read()
        for l in re.findall(r'(?m)^`?day \| (\d\d) \| (\d+) \| ([^|\n]*?) \| ([^|\n]*?) \|', t):
            if int(l[0]) == mth and l[2].strip().isdigit() and l[3].strip().isdigit(): j = bp.jdn(Y, mth, int(l[1])); raw[j] = int(l[2]) * 60 + int(l[3]); LAB[j] = '%d.%d.%d' % (int(l[1]), mth, Y)
    V = {}; prev = None
    for j in sorted(raw):
        v = raw[j]
        if prev is not None: v += 1800 * round((prev - v) / 1800.0)
        V[j] = v; prev = v
    VV[Y] = V; rows = []
    for a0 in sorted(V):
        if a0 % 10 != 3 or not all(a0 + k in V for k in range(11)): continue
        st = [V[a0 + k + 1] - V[a0 + k] for k in range(10)]; vals = sorted(set(st)); mono = all(x <= y for x, y in zip(st, st[1:])) or all(x >= y for x, y in zip(st, st[1:]))
        if len(vals) == 1: k = 'alike'
        elif len(vals) == 2 and vals[1] - vals[0] == 1 and min(st.count(vals[0]), st.count(vals[1])) == 1: k = 'one-odd'
        elif len(vals) == 2 and vals[1] - vals[0] == 1: k = 'sorted' if mono else 'spread'
        elif mono: k = 'many'
        else: k = 'other'
        rows.append({'from': LAB[a0], 'gain': sum(st), 'steps': st, 'kind': k})
    runs = []
    for r in rows:
        if r['kind'] in ('alike', 'one-odd'):
            if runs: runs[-1][2] = r['from']; runs[-1][3] += 1
            continue
        if runs and runs[-1][0] == r['kind']: runs[-1][2] = r['from']; runs[-1][3] += 1
        else: runs.append([r['kind'], r['from'], r['from'], 1])
    cnt = {k: sum(r['kind'] == k for r in rows) for k in ('spread', 'sorted', 'many', 'alike', 'one-odd', 'other')}; out['years'][str(Y)] = {'stretches': rows, 'runs': runs, 'count': cnt}
    print('%d Mars, %d stretches from the place ending in 3: %s' % (Y, len(rows), ', '.join('%s %d' % kv for kv in cnt.items())))
    print('   runs (stretches all alike or with one odd minute go with the run before): ' + '; '.join('%s %s to %s (%d)' % (a, b.rsplit('.', 1)[0], c.rsplit('.', 1)[0], n) for a, b, c, n in runs))


def by_place(Y, first, last):
    """stretches wholly inside the days first..last (day.month), by place: [never turn back, stretches]"""
    V = VV[Y]; j0 = bp.jdn(Y, int(first.split('.')[1]), int(first.split('.')[0])); j1 = bp.jdn(Y, int(last.split('.')[1]), int(last.split('.')[0])); res = [[0, 0] for e in range(10)]
    for a0 in range(j0, j1 - 9):
        if not all(a0 + k in V for k in range(11)): continue
        st = [V[a0 + k + 1] - V[a0 + k] for k in range(10)]; res[a0 % 10][1] += 1; res[a0 % 10][0] += (all(x <= y for x, y in zip(st, st[1:])) or all(x >= y for x, y in zip(st, st[1:])))
    return res


for name, Y, a, b in (('1487, the whole year', 1487, '1.1', '31.12'), ('1488 to 23 March', 1488, '1.1', '23.3'), ('1488 from 31 August', 1488, '31.8', '31.12'), ('1489 to 28 March', 1489, '1.1', '28.3'), ('1489 from 29 March to 16 July', 1489, '29.3', '16.7'), ('1484 from 13 July', 1484, '13.7', '31.12')):
    r = by_place(Y, a, b); out['spans'][name] = r; print('%s: the ten steps never turn back, by place 0 to 9: %s' % (name, ' '.join('%d/%d' % (x, n) for x, n in r)))
json.dump(out, io.open(sys.argv[1], 'w', encoding='utf-8'), indent=1); print('TWO KINDS LOOK DONE')
