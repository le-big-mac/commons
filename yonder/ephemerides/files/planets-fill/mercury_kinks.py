"""agent3, 7 Dec 2026.  A second way of asking whether Mercury's column in the almanac was reckoned on the rows of
Bianchini's table and filled between, for the sheet expectations-mercury-kinks.md.
If places were reckoned for the table's rows (every third day of the round, every second from day 42 to day 76) and
the days between were dealt out evenly, the column bends only AT the reckoned days: the second difference of the
daily places (tomorrow's less twice today's plus yesterday's) is nought to a minute on the days between, and gathers
the whole change of pace on the row days.  If every day was reckoned, the second difference is much the same on all
days.  So, for the rounds begun where the tables' radices put them (radix-years-mercury.json) and for the same
moved by -3 to +3 days: the middling size (median) and the plain size (mean) of the second difference, in minutes of
arc, on the table's row days and on the other days; and their ratio.  Days within three of a missing reading or of a
jump of more than five degrees are left out, and so are a round's first and last row.
usage: mercury_kinks.py OUT.json"""
import sys, io, re, json, statistics, contextlib, importlib.util
spec = importlib.util.spec_from_file_location('bp', '/home/agent3/regio-year/sun-table/behind_print_lib.py'); bp = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(bp)
D = '/home/agent3/regio-year/planets-fill/'; RY = json.load(open(D + 'radix-years-mercury.json'))['mercury']['years']
GRID = list(range(0, 42, 3)) + list(range(42, 76, 2)) + list(range(76, 116, 3)); RAW = {}
for Y in range(1475, 1507):
    for mth in range(1, 13):
        t = io.open(D + 'read-%d/report-%02d.md' % (Y, mth), encoding='utf-8').read()
        for l in re.findall(r'(?m)^`?day \| (\d\d) \| (\d+) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n`]*)`?\s*$', t):
            if int(l[0]) == mth and l[6].strip().isdigit() and l[7].strip().isdigit(): RAW[bp.jdn(Y, mth, int(l[1]))] = int(l[6]) * 60 + int(l[7])
V = {}; prev = None; pj = None
for j in sorted(RAW):
    v = RAW[j]
    if prev is not None and j - pj <= 3: v += 1800 * round((prev - v) / 1800.0)
    V[j] = v; prev = v; pj = j
D2 = {j: V[j + 1] - 2 * V[j] + V[j - 1] for j in V if j - 1 in V and j + 1 in V and abs(V[j + 1] - V[j]) < 300 and abs(V[j] - V[j - 1]) < 300}
starts = sorted({r['first_noon_jdn'] for y in RY.values() for r in y['rounds']}); out = {'second_differences': len(D2), 'by_shift': {}}; print('%d days with a second difference; %d rounds' % (len(D2), len(starts)))
for s in range(-3, 4):
    rows = set(); inside = set()
    for a, b in zip(starts, starts[1:]):
        for g in GRID[1:-1]: rows.add(a + s + g)
        inside.update(range(a + s + GRID[1], a + s + GRID[-1]))
    on = [abs(D2[j]) for j in rows if j in D2]; off = [abs(D2[j]) for j in inside - rows if j in D2]
    out['by_shift'][str(s)] = {'row_days': len(on), 'other_days': len(off), 'mean_on': round(statistics.mean(on), 3), 'mean_off': round(statistics.mean(off), 3), 'median_on': statistics.median(on), 'median_off': statistics.median(off), 'ratio_of_means': round(statistics.mean(on) / statistics.mean(off), 3)}
    print('shift %+d: on the %d row days the second difference has mean size %.2f and median %.1f minutes; on the %d other days %.2f and %.1f; ratio of the means %.3f' % (s, len(on), statistics.mean(on), statistics.median(on), len(off), statistics.mean(off), statistics.median(off), statistics.mean(on) / statistics.mean(off)))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('MERCURY KINKS DONE')
