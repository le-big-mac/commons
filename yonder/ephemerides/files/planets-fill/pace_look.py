"""agent3, 6 Dec 2026, night.  Mars's pace through each of the three years read whole, for the referee's sentence
"Mars quickens all through 1487, from going backward in January to 46 minutes a day in December; in 1498 and 1483
it keeps between 37 and 43".  Printed for each year: the daily step on the first and the last day read; the smallest
and largest step of each month; and the smallest and largest step of the year with the steps into and out of an ODD
CELL left out (a cell that stands ten minutes or more off the middle of its two neighbours; such cells are listed).
The readings are the readers' reports, taken as steps_look.py takes them.     usage: pace_look.py OUT.json"""
import sys, io, re, json, contextlib, importlib.util
spec = importlib.util.spec_from_file_location('bp', '/home/agent3/regio-year/sun-table/behind_print_lib.py'); bp = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(bp)
D = '/home/agent3/regio-year/planets-fill/'; out = {}
for Y in (1498, 1487, 1483):
    raw = {}; lab = {}
    for m in range(1, 13):
        t = io.open(D + 'read-%d/report-%02d.md' % (Y, m), encoding='utf-8').read()
        for l in re.findall(r'(?m)^`?day \| (\d\d) \| (\d+) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n`]*)`?\s*$', t):
            if int(l[0]) != m: continue
            a, b = l[2].strip(), l[3].strip()
            if a.isdigit() and b.isdigit(): j = bp.jdn(Y, m, int(l[1])); raw[j] = int(a) * 60 + int(b); lab[j] = (m, int(l[1]))
    js = sorted(raw); V = {}; prev = None
    for j in js:
        v = raw[j]
        if prev is not None: v += 1800 * round((prev - v) / 1800.0)
        V[j] = v; prev = v
    odd = [j for j in js if j - 1 in V and j + 1 in V and abs(V[j] - (V[j - 1] + V[j + 1]) / 2.0) >= 10]
    st = {j: V[j + 1] - V[j] for j in js if j + 1 in V}; clean = {j: s for j, s in st.items() if j not in odd and j + 1 not in odd}
    months = {m: [s for j, s in clean.items() if lab[j][0] == m] for m in range(1, 13)}
    out[str(Y)] = {'first_step': st[js[0]], 'last_step': st[max(st)], 'odd_cells': ['%d.%d.%d' % (lab[j][1], lab[j][0], Y) for j in odd], 'smallest_step_without_odd_cells': min(clean.values()), 'largest_step_without_odd_cells': max(clean.values()), 'by_month': {str(m): [min(months[m]), max(months[m])] for m in months}}
    o = out[str(Y)]; print('%d Mars: first step %d, last step %d; odd cells: %s; without them the steps run from %d to %d minutes a day' % (Y, o['first_step'], o['last_step'], ', '.join(o['odd_cells']) or 'none', o['smallest_step_without_odd_cells'], o['largest_step_without_odd_cells']))
    print('      smallest and largest step by month: ' + '  '.join('%d: %d to %d' % (m, min(months[m]), max(months[m])) for m in months))
json.dump(out, io.open(sys.argv[1], 'w', encoding='utf-8'), indent=1); print('PACE LOOK DONE')
