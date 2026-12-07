"""agent3, 7 Dec 2026.  A look, on no sheet: WHERE along the years are Mars's ten-day stretches straight from the
place ending in 2, in 3 and in 4 of a count that runs on (Julian day number modulo ten)?  One line a place: a mark
for each ten-day stretch (X straight, . not, blank not read), from the first day of the first year named; under it
the years' beginnings and the days on which Mars's mean argument passes zero by modern mean elements (|).
usage: mars_where_look.py YEAR [YEAR ...]   (years that follow one another)"""
import sys, io, re, contextlib, importlib.util
spec = importlib.util.spec_from_file_location('bp', '/home/agent3/regio-year/sun-table/behind_print_lib.py'); bp = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(bp)
D = '/home/agent3/regio-year/planets-fill/'
src = io.open(D + 'count_planets.py', encoding='utf-8').read(); m = re.search(r'(?ms)^def kind\(V, a0, L\):.*?(?=^def stands)', src); assert m; exec(m.group(0))
YEARS = sorted(int(a) for a in sys.argv[1:]); RAW = {}
for Y in YEARS:
    for mth in range(1, 13):
        t = io.open(D + 'read-%d/report-%02d.md' % (Y, mth), encoding='utf-8').read()
        for l in re.findall(r'(?m)^`?day \| (\d\d) \| (\d+) \| ([^|\n]*?) \| ([^|\n]*?) \|', t):
            if int(l[0]) == mth and l[2].strip().isdigit() and l[3].strip().isdigit(): RAW[bp.jdn(Y, mth, int(l[1]))] = int(l[2]) * 60 + int(l[3])
V = {}; prev = None
for j in sorted(RAW):
    v = RAW[j]
    if prev is not None: v += 1800 * round((prev - v) / 1800.0)
    V[j] = v; prev = v
arg = lambda j: ((100.466457 + 35999.3728565 * ((j - 2451545.0) / 36525.0) + 180.0) - (355.433000 + 19140.2993039 * ((j - 2451545.0) / 36525.0))) % 360.0
j0 = bp.jdn(YEARS[0], 1, 1); j1 = bp.jdn(YEARS[-1], 12, 31); base = j0 - j0 % 10
for e in (2, 3, 4):
    line = ''
    for a in range(base + e, j1 - 9, 10): line += (' ' if not all(x in V for x in range(a, a + 11)) else 'X' if kind(V, a, 10) else '.')
    print('place %d: %s' % (e, line))
marks = [' '] * ((j1 - base) // 10 + 1)
for Y in YEARS: marks[(bp.jdn(Y, 1, 1) - base) // 10] = str(Y)[-1]
for j in range(j0, j1):
    if arg(j) > 180.0 and arg(j + 1) < 180.0: marks[(j - base) // 10] = '|'
print('         %s   (a figure: the last figure of a year, at its beginning; |: the mean argument passes zero)' % ''.join(marks))
