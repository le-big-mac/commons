"""agent3, 6 Dec 2026, night.  A LOOK after the sheet was scored.  In 1487 Mars does not show the mark of a filling-in
between tenth days.  Day by day its steps there look like a whole number of minutes kept for some days and then
changed.  This puts numbers to that, for each planet and year read: the share of days whose step (the day's place
less the day before's) is the same as the step of the day before; how the runs of one step are long (the middle
run, and how many runs of ten days or more); and how many different steps a ten-day stretch has in the middle case.
A line between two places ten days apart with the fractions spread evenly changes its step every few days (two
values, mixed); a daily motion in whole minutes kept for some days gives long runs of one value.
usage: steps_look.py OUT.json"""
import sys, io, re, json, statistics, contextlib, importlib.util
spec = importlib.util.spec_from_file_location('bp', '/home/agent3/regio-year/sun-table/behind_print_lib.py'); bp = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(bp)
D = '/home/agent3/regio-year/planets-fill/'; PL = ('Mars', 'Venus', 'Mercury'); out = {}
for Y in (1498, 1487, 1483):
    ML = [31, 29 if Y % 4 == 0 else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]; raw = {p: {} for p in PL}
    for m in range(1, 13):
        t = io.open(D + 'read-%d/report-%02d.md' % (Y, m), encoding='utf-8').read()
        for l in re.findall(r'(?m)^`?day \| (\d\d) \| (\d+) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n`]*)`?\s*$', t):
            if int(l[0]) != m: continue
            for i, p in enumerate(PL): raw[p][bp.jdn(Y, m, int(l[1]))] = int(l[2 + 2 * i]) * 60 + int(l[3 + 2 * i])
    out[str(Y)] = {}
    for p in PL:
        js = sorted(raw[p]); V = {}; prev = None
        for j in js:
            v = raw[p][j]
            if prev is not None: v += 1800 * round((prev - v) / 1800.0)
            V[j] = v; prev = v
        st = [V[j + 1] - V[j] for j in js if j + 1 in V]; same = sum(a == b for a, b in zip(st, st[1:])); runs = []; n = 1
        for a, b in zip(st, st[1:]):
            if a == b: n += 1
            else: runs.append(n); n = 1
        runs.append(n); kinds = [len(set(st[i:i + 10])) for i in range(0, len(st) - 9)]
        out[str(Y)][p] = {'steps': len(st), 'same_as_the_day_before': same, 'share': same / float(len(st) - 1), 'runs': len(runs), 'middle_run': statistics.median(runs), 'runs_of_ten_or_more': sum(r >= 10 for r in runs), 'longest_run': max(runs), 'middle_number_of_different_steps_in_ten_days': statistics.median(kinds)}
        o = out[str(Y)][p]; print('%d %-7s: %d of %d days have the step of the day before (%.2f); %d runs, the middle run %s days, %d runs of ten days or more, the longest %d; a ten-day stretch has %s different steps in the middle case' % (Y, p, same, len(st) - 1, o['share'], o['runs'], o['middle_run'], o['runs_of_ten_or_more'], o['longest_run'], o['middle_number_of_different_steps_in_ten_days']))
json.dump(out, open(sys.argv[1], 'w'), indent=1)
