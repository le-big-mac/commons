"""agent3, 6 Dec 2026, night.  A LOOK after the sheet of the edges was scored.  Mars, stretch by stretch, in the six
years read whole (1483, 1484, 1487, 1488, 1489, 1498): every ten-day stretch that begins on a day whose Julian day
number ends in 3 (Mars's own place of the ten-day count), with its first day, its gain D in minutes of arc, the change
of D from the stretch before, its ten daily steps, and its KIND:
  alike   all ten steps the same;
  spread  not alike, and it passes the straight test of count_planets.py (the odd minutes spread among the days);
  ramp    not alike, the steps never turn back, and it does not pass the straight test, or it passes it only as a
          sorted row (all the smaller steps first, or all the larger first);
  other   none of these (a cell misread or misprinted will do it).
A row "one value then the next" (36 36 36 36 36 36 37 37 37 37) is a ramp here: a line with the odd minutes spread
would not put them together.  Printed per year: the stretches; then the runs of one kind.
usage: stretches_look.py OUT.json"""
import sys, io, re, json, contextlib, importlib.util
spec = importlib.util.spec_from_file_location('bp', '/home/agent3/regio-year/sun-table/behind_print_lib.py'); bp = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(bp)
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'count_planets.py', encoding='utf-8').read(); m = re.search(r'(?ms)^def kind\(V, a0, L\):.*?(?=^def stands)', src); assert m; exec(m.group(0))
out = {}
for Y in (1483, 1484, 1487, 1488, 1489, 1498):
    raw = {}; lab = {}
    for mth in range(1, 13):
        t = io.open(D + 'read-%d/report-%02d.md' % (Y, mth), encoding='utf-8').read()
        for l in re.findall(r'(?m)^`?day \| (\d\d) \| (\d+) \| ([^|\n]*?) \| ([^|\n]*?) \|', t):
            if int(l[0]) == mth and l[2].strip().isdigit() and l[3].strip().isdigit(): j = bp.jdn(Y, mth, int(l[1])); raw[j] = int(l[2]) * 60 + int(l[3]); lab[j] = '%d.%d' % (int(l[1]), mth)
    V = {}; prev = None
    for j in sorted(raw):
        v = raw[j]
        if prev is not None: v += 1800 * round((prev - v) / 1800.0)
        V[j] = v; prev = v
    rows = []; lastD = None
    for a0 in sorted(V):
        if a0 % 10 != 3 or not all(a0 + k in V for k in range(11)): continue
        st = [V[a0 + k + 1] - V[a0 + k] for k in range(10)]; Dd = sum(st); mono = all(x <= y for x, y in zip(st, st[1:])) or all(x >= y for x, y in zip(st, st[1:])); straight = kind(V, a0, 10)
        if len(set(st)) == 1: k = 'alike'
        elif straight and not mono: k = 'spread'
        elif mono: k = 'ramp'
        else: k = 'other'
        rows.append({'from': lab[a0], 'gain': Dd, 'change': None if lastD is None else Dd - lastD, 'steps': st, 'kind': k}); lastD = Dd
    runs = []
    for r in rows:
        if r['kind'] == 'alike' and runs: runs[-1][2] = r['from']; runs[-1][3] += 1; continue
        if runs and runs[-1][0] == r['kind']: runs[-1][2] = r['from']; runs[-1][3] += 1
        else: runs.append([r['kind'], r['from'], r['from'], 1])
    out[str(Y)] = {'stretches': rows, 'runs': runs, 'count': {k: sum(r['kind'] == k for r in rows) for k in ('spread', 'ramp', 'alike', 'other')}}
    print('%d Mars: %d stretches from the place ending in 3: %s' % (Y, len(rows), ', '.join('%s %d' % (k, v) for k, v in out[str(Y)]['count'].items())))
    for r in rows: print('   from %-6s gain %4d (%s)  %-6s  %s' % (r['from'], r['gain'], '   .' if r['change'] is None else '%+4d' % r['change'], r['kind'], ' '.join('%3d' % x for x in r['steps'])))
    print('   runs of one kind (a stretch with all steps alike goes with the run before it): ' + '; '.join('%s from %s to %s (%d)' % (a, b, c, n) for a, b, c, n in runs))
json.dump(out, io.open(sys.argv[1], 'w', encoding='utf-8'), indent=1); print('STRETCHES LOOK DONE')
