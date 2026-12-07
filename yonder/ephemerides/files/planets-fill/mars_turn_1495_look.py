"""agent3, 7 Dec 2026.  Mars's ten-day stretches from the place ending in 3 across the turn of 1494 to 1495 (the two
years read by month; kinds_years.py takes a year at a time and so leaves out the stretch that begins on 28 December
1494): from the stretch of 28 November 1494 to that of 6 February 1495, each with its gain, its ten steps and its
kind by the rules of kinds_years.py (its function kind_of, taken from that file's own text); and the first day on
which Mars goes backward in 1495.     usage: mars_turn_1495_look.py OUT.json"""
import sys, io, re, json, contextlib, importlib.util
spec = importlib.util.spec_from_file_location('bp', '/home/agent3/regio-year/sun-table/behind_print_lib.py'); bp = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(bp)
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'kinds_years.py', encoding='utf-8').read(); m = re.search(r'(?ms)^def kind_of\(st\):.*?(?=^for Y in)', src); assert m; exec(m.group(0))
raw = {}; lab = {}
for Y in (1494, 1495):
    for mth in range(1, 13):
        t = io.open(D + 'read-%d/report-%02d.md' % (Y, mth), encoding='utf-8').read()
        for l in re.findall(r'(?m)^`?day \| (\d\d) \| (\d+) \| ([^|\n]*?) \| ([^|\n]*?) \|', t):
            if int(l[0]) == mth and l[2].strip().isdigit() and l[3].strip().isdigit(): j = bp.jdn(Y, mth, int(l[1])); raw[j] = int(l[2]) * 60 + int(l[3]); lab[j] = '%d.%d.%d' % (int(l[1]), mth, Y)
V = {}; prev = None
for j in sorted(raw):
    v = raw[j]
    if prev is not None: v += 1800 * round((prev - v) / 1800.0)
    V[j] = v; prev = v
rows = []
for a0 in range(bp.jdn(1494, 11, 28), bp.jdn(1495, 2, 7)):
    if a0 % 10 != 3 or not all(a0 + k in V for k in range(11)): continue
    st = [V[a0 + k + 1] - V[a0 + k] for k in range(10)]; rows.append({'from': lab[a0], 'gain': sum(st), 'steps': st, 'kind': kind_of(st)}); print('from %-11s gain %4d  %-7s %s' % (lab[a0], sum(st), kind_of(st), ' '.join('%3d' % x for x in st)))
back = [j for j in sorted(V) if j >= bp.jdn(1495, 1, 1) and j + 1 in V and V[j + 1] < V[j]]; first = lab[back[0]]; print('Mars first goes backward in 1495 from %s to the day after' % first)
last_spread = [r for r in rows if r['kind'] == 'spread'][-1]['from']; d, mo, y = (int(x) for x in last_spread.split('.')); fb = [int(x) for x in first.split('.')]
gap = bp.jdn(fb[2], fb[1], fb[0]) - bp.jdn(y, mo, d); print('the last spread stretch begins on %s, %d days before that; the stretch after it begins %d days before' % (last_spread, gap, gap - 10))
json.dump({'stretches': rows, 'first_backward_day': first, 'last_spread_stretch': last_spread, 'days_before': gap}, io.open(sys.argv[1], 'w', encoding='utf-8'), indent=1); print('MARS TURN LOOK DONE')
