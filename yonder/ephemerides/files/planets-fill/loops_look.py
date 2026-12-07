"""agent3, 6 Dec 2026, night.  Mars's loops in the six years read whole, dated from the readings: for each year, the
spans of days on which Mars's place falls from one day to the next (it goes backward), by first and last such day;
and beside them, from stretches-look.json, the runs of ten-day stretches of the kind "ramp" (the daily step changing
evenly) that are three stretches long or longer, by first day of the first stretch and last day of the last.  A span
of going backward that touches the first or the last day of a year runs on in the year beside it.
usage: loops_look.py OUT.json"""
import sys, io, re, json, contextlib, importlib.util
spec = importlib.util.spec_from_file_location('bp', '/home/agent3/regio-year/sun-table/behind_print_lib.py'); bp = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(bp)
D = '/home/agent3/regio-year/planets-fill/'; S = json.load(open(D + 'stretches-look.json')); out = {}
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
    js = sorted(V); back = [j for j in js if j + 1 in V and V[j + 1] < V[j] and not (j - 1 in V and j + 2 in V and abs(V[j + 1] - V[j]) > 30)]          # a fall of more than half a degree in a day is an odd cell, not a turn
    spans = []
    for j in back:
        if spans and j - spans[-1][1] <= 3: spans[-1][1] = j
        else: spans.append([j, j])
    spans = [[a, b] for a, b in spans if b - a >= 5]
    rows = S[str(Y)]['stretches']; runs = []; cur = None
    for i, r in enumerate(rows):
        if r['kind'] == 'ramp' or (r['kind'] in ('alike', 'other') and cur is not None):
            if cur is None: cur = [i, i]
            if r['kind'] == 'ramp': cur[1] = i
        else:
            if cur is not None: runs.append(cur); cur = None
    if cur is not None: runs.append(cur)
    runs = [(a, b) for a, b in runs if sum(rows[i]['kind'] == 'ramp' for i in range(a, b + 1)) >= 3]
    out[str(Y)] = {'going_backward': [[lab[a], lab[b + 1]] for a, b in spans], 'runs_of_ramps': [[rows[a]['from'], rows[b]['from'], sum(rows[i]['kind'] == 'ramp' for i in range(a, b + 1)), b - a + 1] for a, b in runs], 'kinds': S[str(Y)]['count']}
    print('%d: Mars goes backward %s; runs of ramps (three or more): %s; kinds of its %d stretches: %s' % (Y, '; '.join('from %s to %s' % (a, b) for a, b in out[str(Y)]['going_backward']) or 'on no run of days', '; '.join('stretches beginning %s to %s (%d ramps among %d stretches)' % tuple(x) for x in out[str(Y)]['runs_of_ramps']) or 'none', len(rows), ', '.join('%s %d' % kv for kv in S[str(Y)]['count'].items())))
json.dump(out, io.open(sys.argv[1], 'w', encoding='utf-8'), indent=1); print('LOOPS LOOK DONE')
