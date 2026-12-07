"""agent3, 7 Dec 2026.  Does Mercury's column in Regiomontanus's almanac show the days of Bianchini's table when the
rounds are begun where the tables' own radices put them?  (With rounds begun by modern mean elements, moved by up to
five days either way, it had shown nothing: compare-bianchini-grid-2.out.)
In the edition of Venice 1495 Mercury's table gives a place for every third day of its round from 0 to 42, for
every second from 42 to 76, and for every third from 76 to 115 (bianchini_look.py's GRID; the rows added at the
stations are left out).  The rounds: radix-years-mercury.json (radix_years_mercury.py: each year reckoned afresh from
the table of radices), a round's day 0 being the first noon after its beginning.  The readings: Mercury on every day
of the thirty-two years (read-YEAR/report-MM.md).
For each SHIFT of all the rounds' days from -2 to +2: of the table's intervals of three days and of two days that
lie within one year and are read on every day, how many are STRAIGHT by count_planets.py's test (function `kind`:
the days between lie on the line from end to end, to the rounding of a minute).
usage: mercury_rows.py OUT.json"""
import sys, io, re, json, contextlib, importlib.util
spec = importlib.util.spec_from_file_location('bp', '/home/agent3/regio-year/sun-table/behind_print_lib.py'); bp = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(bp)
D = '/home/agent3/regio-year/planets-fill/'; RY = json.load(open(D + 'radix-years-mercury.json'))['mercury']['years']
src = io.open(D + 'count_planets.py', encoding='utf-8').read(); m = re.search(r'(?ms)^def kind\(V, a0, L\):.*?(?=^def stands)', src); assert m; exec(m.group(0))
GRID = list(range(0, 42, 3)) + list(range(42, 76, 2)) + list(range(76, 116, 3)); assert GRID[0] == 0 and GRID[-1] == 115 and len(GRID) == 45
RAW = {}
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
out = {'days_read': len(V), 'by_shift': {}}; print('%d days of Mercury read in thirty-two years' % len(V))
for s in range(-2, 3):
    st = {3: [0, 0], 2: [0, 0]}; seen = set()
    for Y in range(1475, 1507):
        lo, hi = bp.jdn(Y, 1, 1), bp.jdn(Y, 12, 31)
        for r in RY[str(Y)]['rounds']:
            nodes = [r['first_noon_jdn'] + s + g for g in GRID]
            for a, b in zip(nodes, nodes[1:]):
                if a < lo or b > hi or (a, b) in seen or not all(x in V for x in range(a, b + 1)): continue
                seen.add((a, b)); st[b - a][1] += 1; st[b - a][0] += bool(kind(V, a, b - a))
    out['by_shift'][str(s)] = {'threes': st[3], 'twos': st[2]}
    print('shift %+d: three-day intervals straight %d of %d = %.3f; two-day intervals %d of %d = %.3f' % (s, st[3][0], st[3][1], st[3][0] / float(max(1, st[3][1])), st[2][0], st[2][1], st[2][0] / float(max(1, st[2][1]))))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('MERCURY ROWS DONE')
