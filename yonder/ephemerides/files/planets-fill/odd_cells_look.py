"""agent3, 7 Dec 2026.  The cells of Mars that break the run, in the eight years read whole, and the cells that came
back open.  A cell breaks the run if it stands five minutes of arc or more off the middle of its two neighbours and
further off than either neighbour stands off the middle of ITS two neighbours (so that the cell itself is named and
not the days beside it).  Printed: the day, what was read, how far off, and what the middle of the neighbours is.
usage: odd_cells_look.py OUT.json"""
import sys, io, re, json, contextlib, importlib.util
spec = importlib.util.spec_from_file_location('bp', '/home/agent3/regio-year/sun-table/behind_print_lib.py'); bp = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(bp)
D = '/home/agent3/regio-year/planets-fill/'; out = {}
for Y in (1483, 1484, 1485, 1486, 1487, 1488, 1489, 1498):
    raw = {}; lab = {}; cell = {}; opened = []
    for mth in range(1, 13):
        t = io.open(D + 'read-%d/report-%02d.md' % (Y, mth), encoding='utf-8').read()
        for l in re.findall(r'(?m)^`?day \| (\d\d) \| (\d+) \| ([^|\n]*?) \| ([^|\n]*?) \|', t):
            if int(l[0]) != mth: continue
            j = bp.jdn(Y, mth, int(l[1])); lab[j] = '%d.%d.%d' % (int(l[1]), mth, Y)
            if l[2].strip().isdigit() and l[3].strip().isdigit(): raw[j] = int(l[2]) * 60 + int(l[3]); cell[j] = '%s %s' % (l[2].strip(), l[3].strip())
            else: opened.append('%s (read "%s %s")' % (lab[j], l[2].strip(), l[3].strip()))
    V = {}; prev = None
    for j in sorted(raw):
        v = raw[j]
        if prev is not None: v += 1800 * round((prev - v) / 1800.0)
        V[j] = v; prev = v
    off = {j: V[j] - (V[j - 1] + V[j + 1]) / 2.0 for j in V if j - 1 in V and j + 1 in V}
    odd = [j for j in off if abs(off[j]) >= 5 and all(abs(off[j]) > abs(off.get(n, 0)) for n in (j - 1, j + 1))]
    out[str(Y)] = {'break_the_run': [{'day': lab[j], 'read': cell[j], 'minutes_off': off[j]} for j in odd], 'open': opened}
    print('%d Mars: cells that break the run: %s; cells that came back open: %s' % (Y, '; '.join('%s read %s, %+.0f minutes off the middle of its neighbours' % (lab[j], cell[j], off[j]) for j in odd) or 'none', '; '.join(opened) or 'none'))
json.dump(out, io.open(sys.argv[1], 'w', encoding='utf-8'), indent=1); print('ODD CELLS LOOK DONE')
