"""agent3, 6 Dec 2026, night.  A LOOK, after the sheet on the days of the month was scored (0 of 3).  The clean test
of straightness sets a line from the printed place of a stretch's first day to the printed place of its last.  A
reckoner who adds one daily motion again and again (the old texts' other way: a motion kept for some days, with a
remainder) makes a line whose slope is not that of the printed ends.  This look asks only whether the printed places
of a stretch lie on ANY straight line, each cut down or rounded in one way: whether there are a slope s and a start f
with  place(i) <= f + s*i < place(i) + 1  for every day i of the stretch, ends included.  Counted for whole stretches
between days of the month (1st-11th-21st-1st and the same moved on by k days; also patterns of five and of six
days), by groups of years.                    usage: digital_line_look.py OUT.json"""
import sys, csv, json, io, contextlib, importlib.util
S = '/home/agent3/regio-year/'
spec = importlib.util.spec_from_file_location('bp', S + 'sun-table/behind_print_lib.py'); bp = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(bp)
jdn = bp.jdn; V = {}; prev = None
for r in csv.DictReader(open(S + 'sun-early/sun-first-printing.csv')):
    if r['degrees'] == '' or r['minutes'] == '': prev = None; continue
    v = int(r['degrees']) * 60 + int(r['minutes']); j = int(r['julian_day_number'])
    if prev is not None: v += 1800 * round((prev[1] + 59 * (j - prev[0]) - v) / 1800.0)
    V[j] = v; prev = (j, v)
def line(a0, L):
    if not all(a0 + i in V for i in range(L + 1)): return None
    c = [V[a0 + i] - V[a0] for i in range(L + 1)]; lo = -1e9; hi = 1e9
    for i in range(L + 1):
        for j in range(i + 1, L + 1): lo = max(lo, (c[j] - c[i] - 1) / float(j - i)); hi = min(hi, (c[j] - c[i] + 1) / float(j - i))
    return lo < hi - 1e-12
ML = lambda y: [31, 29 if y % 4 == 0 else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
def chain(y, days, k):
    ms = sorted(set([jdn(y, m, min(d, ML(y)[m - 1])) + k for m in range(1, 13) for d in days] + ([jdn(y + 1, 1, days[0]) + k] if y < 1506 else []))); a = b = 0
    for x, z in zip(ms, ms[1:]):
        r = line(x, z - x)
        if r is not None: b += 1; a += r
    return a, b
G = {'1475, 1477, 1478, 1480': [1475, 1477, 1478, 1480], '1479': [1479], '1476': [1476], '1481 to 1484': [1481, 1482, 1483, 1484], '1485': [1485], '1486 to 1506': list(range(1486, 1507))}; out = {}
PAT = {'ten days (1st, 11th, 21st)': (1, 11, 21), 'five days (1st, 6th, ..., 26th)': (1, 6, 11, 16, 21, 26), 'six days (1st, 7th, ..., 25th)': (1, 7, 13, 19, 25), 'fifteen days (1st, 16th)': (1, 16), 'the whole month (1st)': (1,)}
for nm, ys in G.items():
    out[nm] = {}; print(nm + ':')
    for pn, days in PAT.items():
        N = (days[1] - days[0]) if len(days) > 1 else 10; res = []
        for k in range(min(N, 10)):
            a = b = 0
            for y in ys: x = chain(y, days, k); a += x[0]; b += x[1]
            res.append((a, b))
        out[nm][pn] = res; print('   %s, moved on by 0, 1, ... days: %s' % (pn, ' '.join('%d/%d' % x for x in res)))
json.dump(out, open(sys.argv[1], 'w'), indent=1)
