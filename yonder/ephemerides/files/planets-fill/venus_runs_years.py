"""agent3, 7 Dec 2026.  venus_runs_look.py for ANY years read whole (the years are given on the command line; nothing
else is changed).  Venus's ten-day stretches by parts of the year.
For each year and each of the ten places at which a ten-day stretch can begin: the runs of stretches in a row that
pass the straight test of count_planets.py (its function `kind`, from that file's own text).  Printed: for each year
the two longest runs at any place (place, first day of the first stretch, first day of the last, how many stretches),
and the days on which Venus goes backward.  A place that holds for a run and then gives way is what a count begun
anew (after a loop, or with a year) would leave; a count that runs on would hold one place through the years.
usage: venus_runs_years.py OUT.json YEAR [YEAR ...]"""
import sys, io, re, json, contextlib, importlib.util
spec = importlib.util.spec_from_file_location('bp', '/home/agent3/regio-year/sun-table/behind_print_lib.py'); bp = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(bp)
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'count_planets.py', encoding='utf-8').read(); m = re.search(r'(?ms)^def kind\(V, a0, L\):.*?(?=^def stands)', src); assert m; exec(m.group(0))
out = {}
for Y in [int(a) for a in sys.argv[2:]]:
    raw = {}; lab = {}
    for mth in range(1, 13):
        t = io.open(D + 'read-%d/report-%02d.md' % (Y, mth), encoding='utf-8').read()
        for l in re.findall(r'(?m)^`?day \| (\d\d) \| (\d+) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n]*?) \|', t):
            if int(l[0]) == mth and l[4].strip().isdigit() and l[5].strip().isdigit(): j = bp.jdn(Y, mth, int(l[1])); raw[j] = int(l[4]) * 60 + int(l[5]); lab[j] = '%d.%d' % (int(l[1]), mth)
    V = {}; prev = None
    for j in sorted(raw):
        v = raw[j]
        if prev is not None: v += 1800 * round((prev - v) / 1800.0)
        V[j] = v; prev = v
    js = sorted(V); runs = []
    for e in range(10):
        cur = None
        for a0 in js:
            if a0 % 10 != e or not all(a0 + k in V for k in range(11)): continue
            if kind(V, a0, 10):
                if cur is None: cur = [e, a0, a0, 1]
                else: cur[2] = a0; cur[3] += 1
            else:
                if cur: runs.append(cur); cur = None
        if cur: runs.append(cur)
    runs.sort(key=lambda r: -r[3]); top = runs[:3]
    back = [j for j in js if j + 1 in V and V[j + 1] < V[j]]; spans = []
    for j in back:
        if spans and j - spans[-1][1] <= 3: spans[-1][1] = j
        else: spans.append([j, j])
    spans = [[a, b] for a, b in spans if b - a >= 5]
    out[str(Y)] = {'longest_runs': [[e, lab[a], lab[b], n] for e, a, b, n in top], 'going_backward': [[lab[a], lab[b + 1]] for a, b in spans], 'first_of_january_is_place': bp.jdn(Y, 1, 1) % 10}
    print('%d Venus (1 January is place %d): longest runs of straight ten-day stretches: %s; goes backward %s' % (Y, bp.jdn(Y, 1, 1) % 10, '; '.join('place %d from %s to %s (%d stretches)' % (e, lab[a], lab[b], n) for e, a, b, n in top), '; '.join('from %s to %s' % (lab[a], lab[b + 1]) for a, b in spans) or 'on no run of days'))
json.dump(out, io.open(sys.argv[1], 'w', encoding='utf-8'), indent=1); print('VENUS RUNS DONE')
