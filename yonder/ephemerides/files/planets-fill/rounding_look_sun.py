"""agent3, 7 Dec 2026.  A LOOK, on no sheet: the heights of rounding_look.py asked of the SUN's column
(../sun-early/sun-first-printing.csv), year by year.  Two kinds of stretch, since the page has the Sun filled
between tenth days counted on through the years from 1486 and by the days of the month before: (a) from the 1st to
the 11th and from the 11th to the 21st of each month (ten days each); (b) ten-day stretches that begin on the days
whose Julian day number ends in each of the ten figures, of which the best figure of each year is shown.  A stretch
counts if it is evenly filled (count_planets.py's test) and its advance does not divide by ten; counted: how many,
and in how many the span of heights that fit holds 1/2, nought, and just under one; and, as in rounding_look_2.py,
whether the odd minutes lie with the pace.     usage: rounding_look_sun.py OUT.json"""
import sys, io, csv, json, contextlib, importlib.util
spec = importlib.util.spec_from_file_location('bp', '/home/agent3/regio-year/sun-table/behind_print_lib.py'); bp = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(bp)
V = {}; prev = None
for r in csv.DictReader(open('/home/agent3/regio-year/sun-early/sun-first-printing.csv')):
    if r['degrees'] == '' or r['minutes'] == '': prev = None; continue
    v = int(r['degrees']) * 60 + int(r['minutes']); j = int(r['julian_day_number'])
    if prev is not None: v += 1800 * round((prev[1] + 59 * (j - prev[0]) - v) / 1800.0)
    V[j] = v; prev = (j, v)
L = 10
def look(s):
    if not all(s + q in V for q in range(-L, 2 * L + 1)): return None
    Dd = V[s + L] - V[s]
    if Dd % L == 0: return None
    lo, hi = 0.0, 1.0
    for j in range(1, L):
        c = V[s + j] - V[s]; lo = max(lo, c - j * Dd / float(L)); hi = min(hi, c + 1 - j * Dd / float(L))
    if not lo < hi - 1e-9: return None
    late, early = lo <= 1e-9, hi >= 1 - 1e-9; trend = (V[s + 2 * L] - V[s + L]) - (V[s] - V[s - L])
    return {'half': lo <= 0.5 < hi, 'nought': late, 'under_one': early, 'with': (late != early) and trend != 0 and ((late and trend > 0) or (early and trend < 0)), 'against': (late != early) and trend != 0 and not ((late and trend > 0) or (early and trend < 0))}
out = {'month': {}, 'place': {}}; fmt = lambda n: '%d; %s; %d/%d' % (n['n'], '/'.join(str(round(100.0 * n[k] / n['n'])) if n['n'] else '-' for k in ('half', 'nought', 'under_one')), n['with'], n['against'])
def tally(starts):
    n = {'n': 0, 'half': 0, 'nought': 0, 'under_one': 0, 'with': 0, 'against': 0}
    for s in starts:
        x = look(s)
        if x is None: continue
        n['n'] += 1
        for k in x: n[k] += x[k]
    return n
for Y in range(1475, 1507):
    out['month'][str(Y)] = tally([bp.jdn(Y, m, d) for m in range(1, 13) for d in (1, 11)])
    best = max(range(10), key=lambda pl: tally([j for j in range(bp.jdn(Y, 1, 1), bp.jdn(Y, 12, 22)) if j % 10 == pl])['n']); out['place'][str(Y)] = dict(tally([j for j in range(bp.jdn(Y, 1, 1), bp.jdn(Y, 12, 22)) if j % 10 == best]), place=best)
print('the Sun, from the 1st and the 11th of each month (year: evenly filled stretches with odd minutes; half/nought/under one in a hundred; with the pace/against it)')
print('   ' + '; '.join('%d: %s' % (Y, fmt(out['month'][str(Y)])) for Y in range(1475, 1507)))
print('the Sun, from the days whose number ends in the year\'s best figure (the same)')
print('   ' + '; '.join('%d (%d): %s' % (Y, out['place'][str(Y)]['place'], fmt(out['place'][str(Y)])) for Y in range(1475, 1507)))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('ROUNDING LOOK SUN DONE')
