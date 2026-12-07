"""agent3, 7 Dec 2026.  The measure of smooth_floor.py (the fourth difference of the daily places) tried on REAL
columns of the almanac whose making I know or have reason to think I know, BEFORE any sheet on Mercury is sealed and
before Mercury's column is looked at with it.  No reading of Mercury is used here.
 - the Moon in 1498 (two readings, days.json): surely reckoned for every day, since it moves thirteen degrees a day;
 - the Sun, 1475 to 1485 and 1486 to 1506 (sun-early/sun-first-printing.csv): from 1486 filled between tenth days;
 - Mars and Venus in all thirty-two years (the readers' reports): filled between the tables' tenth and fifth days;
   Mars apart for the days on which it moves less than a quarter of a degree (near its turns, where the page finds
   graded steps) and the others.
For each: on what share of days the fourth difference is 0 or 1 minute in size, 2 or less, and its middle size.
The floor for a column reckoned and rounded day by day is 0.44 (smooth_floor.py).
usage: smooth_known.py OUT.json"""
import sys, io, re, json, csv, contextlib, importlib.util
spec = importlib.util.spec_from_file_location('bp', '/home/agent3/regio-year/sun-table/behind_print_lib.py'); bp = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(bp)
S = '/home/agent3/regio-year/'; D = S + 'planets-fill/'
def unwrap(raw, step):
    V = {}; prev = None; pj = None
    for j in sorted(raw):
        v = raw[j]
        if prev is not None and j - pj <= 3: v += 1800 * round((prev + step * (j - pj) - v) / 1800.0)
        V[j] = v; prev = v; pj = j
    return V
def d4s(V, lim, keep=lambda j: True):
    out = []
    for j in V:
        if all(j + k in V for k in (-2, -1, 1, 2)) and all(abs(V[j + k + 1] - V[j + k] - (V[j + 1] - V[j])) < lim for k in (-2, -1, 1)) and keep(j): out.append(abs(V[j + 2] - 4 * V[j + 1] + 6 * V[j] - 4 * V[j - 1] + V[j - 2]))
    return out
def stats(x):
    x = sorted(x); n = float(len(x)); return {'days': len(x), 'share_0_or_1': round(sum(1 for y in x if y <= 1) / n, 3), 'share_2_or_less': round(sum(1 for y in x if y <= 2) / n, 3), 'middle_size': x[len(x) // 2]}
out = {}
def show(name, x):
    out[name] = stats(x); print('%-62s %5d days; fourth difference 0 or 1 on %.3f, 2 or less on %.3f, middle size %d' % (name + ':', out[name]['days'], out[name]['share_0_or_1'], out[name]['share_2_or_less'], out[name]['middle_size']))
rows = json.load(open(S + 'days.json'))['rows']; moon = unwrap({bp.jdn(1498, r['month'], r['day']): r['moon_deg'] * 60 + r['moon_min'] for r in rows if r.get('moon_deg') is not None and r.get('moon_min') is not None}, 790); show('the Moon in 1498 (reckoned for every day)', d4s(moon, 200))
sun = {}
for r in csv.DictReader(open(S + 'sun-early/sun-first-printing.csv')):
    if r['degrees'].strip().isdigit() and r['minutes'].strip().isdigit(): sun[int(r['julian_day_number'])] = int(r['degrees']) * 60 + int(r['minutes'])
sunV = unwrap(sun, 59); cut = bp.jdn(1486, 1, 1); show('the Sun, 1475 to 1485', d4s(sunV, 30, lambda j: j < cut - 2)); show('the Sun, 1486 to 1506 (filled between tenth days)', d4s(sunV, 30, lambda j: j >= cut + 2))
P = {'Mars': {}, 'Venus': {}}
for Y in range(1475, 1507):
    for mth in range(1, 13):
        t = io.open(D + 'read-%d/report-%02d.md' % (Y, mth), encoding='utf-8').read()
        for l in re.findall(r'(?m)^`?day \| (\d\d) \| (\d+) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n`]*)`?\s*$', t):
            if int(l[0]) != mth: continue
            for nm, a, b in (('Mars', 2, 3), ('Venus', 4, 5)):
                if l[a].strip().isdigit() and l[b].strip().isdigit(): P[nm][bp.jdn(Y, mth, int(l[1]))] = int(l[a]) * 60 + int(l[b])
mars = unwrap(P['Mars'], 0); venus = unwrap(P['Venus'], 0); slow = lambda j: max(abs(mars[j + k + 1] - mars[j + k]) for k in (-2, -1, 0, 1)) < 15
show('Mars, days near its turns (less than 15 minutes a day)', d4s(mars, 100, slow)); show('Mars, the other days (filled between tenth days)', d4s(mars, 100, lambda j: not slow(j))); show('Venus, all days (filled between tenth and fifth days)', d4s(venus, 100))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('SMOOTH KNOWN DONE')
