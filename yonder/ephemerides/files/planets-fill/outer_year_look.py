"""agent3, 7 Dec 2026.  A look, on no sheet: is a year of the almanac ever begun on another noon than the round it
lies in?  Chapter 25 of the rules has each year's almanac begun afresh from the days over on the first of January.
For Saturn, Jupiter and Mars a round is longer than a year, so each round is cut here at every first of January,
and for each piece (a round's part within one year) the straight ten-day stretches are counted by place (the Julian
day number of a stretch's first day, modulo ten), as outer_look_2.py counts them for whole rounds.  The rounds'
first days are the book's worked examples' (example-radices.json).  A piece is judged if it has at least FIVE
stretches read at every place; it SHOWS a place if one place alone has the most straight stretches.
usage: outer_year_look.py OUT.json YEAR [YEAR ...]   (years that follow one another)"""
import sys, io, re, json, contextlib, importlib.util
spec = importlib.util.spec_from_file_location('bp', '/home/agent3/regio-year/sun-table/behind_print_lib.py'); bp = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(bp)
D = '/home/agent3/regio-year/planets-fill/'; EX = json.load(open(D + 'example-radices.json'))
src = io.open(D + 'count_planets.py', encoding='utf-8').read(); m = re.search(r'(?ms)^def kind\(V, a0, L\):.*?(?=^def stands)', src); assert m; exec(m.group(0))
YEARS = [int(a) for a in sys.argv[2:]]; RAW = {'Saturn': {}, 'Jupiter': {}, 'Mars': {}}
for Y in YEARS:
    for mth in range(1, 13):
        t = io.open(D + 'outer-%d/report-%02d.md' % (Y, mth), encoding='utf-8').read()
        for l in re.findall(r'(?m)^`?day \| (\d\d) \| (\d+) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n`]*)`?\s*$', t):
            if int(l[0]) != mth: continue
            j = bp.jdn(Y, mth, int(l[1]))
            for p, a, b in (('Saturn', l[2], l[3]), ('Jupiter', l[4], l[5])):
                if a.strip().isdigit() and b.strip().isdigit(): RAW[p][j] = int(a) * 60 + int(b)
        t = io.open(D + 'read-%d/report-%02d.md' % (Y, mth), encoding='utf-8').read()
        for l in re.findall(r'(?m)^`?day \| (\d\d) \| (\d+) \| ([^|\n]*?) \| ([^|\n]*?) \|', t):
            if int(l[0]) == mth and l[2].strip().isdigit() and l[3].strip().isdigit(): RAW['Mars'][bp.jdn(Y, mth, int(l[1]))] = int(l[2]) * 60 + int(l[3])
out = {}
for p in ('Saturn', 'Jupiter', 'Mars'):
    V = {}; prev = None; pj = None
    for j in sorted(RAW[p]):
        v = RAW[p][j]
        if prev is not None and j - pj <= 3: v += 1800 * round((prev - v) / 1800.0)
        V[j] = v; prev = v; pj = j
    R = EX[p]['rounds']; rows = []
    for r, nxt in zip(R, R[1:] + [None]):
        a0 = r['first_noon_jdn']; a1 = nxt['first_noon_jdn'] if nxt else bp.jdn(YEARS[-1], 12, 31) + 1
        for Y in YEARS:
            lo, hi = max(a0, bp.jdn(Y, 1, 1)), min(a1, bp.jdn(Y, 12, 31) + 1)
            if hi - lo < 60: continue
            byp = [0] * 10; n = [0] * 10
            for a in range(lo - 1, hi - 10):          # one day before the piece too, for a count that stands a day earlier
                if all(x in V for x in range(a, a + 11)): n[a % 10] += 1; byp[a % 10] += bool(kind(V, a, 10))
            if min(n) < 5: continue
            top = max(byp); best = byp.index(top) if byp.count(top) == 1 else None; ex = r['place']
            verdict = 'shows no place' if best is None else 'AS THE EXAMPLE' if best == ex else 'A DAY EARLIER' if best == (ex - 1) % 10 else 'other'
            rows.append({'round': r['date'], 'year': Y, 'days': hi - lo, 'straight_by_place': byp, 'shown': best, 'example_place': ex, 'verdict': verdict})
    out[p] = rows; change = [(x, y) for x, y in zip(rows, rows[1:]) if x['round'] == y['round'] and x['shown'] is not None and y['shown'] is not None and x['shown'] != y['shown']]
    n = {k: sum(r['verdict'] == k for r in rows) for k in ('AS THE EXAMPLE', 'A DAY EARLIER', 'other', 'shows no place')}
    print('%s: %d pieces judged; as the example %d; a day earlier %d; other %d; no place %d; rounds whose two pieces show different places: %d' % (p, len(rows), n['AS THE EXAMPLE'], n['A DAY EARLIER'], n['other'], n['shows no place'], len(change)))
    for x, y in change: print('   the round of %s: in %d it shows %d (%s), in %d it shows %d (%s); the example\'s place %d' % (x['round'], x['year'], x['shown'], ' '.join(map(str, x['straight_by_place'])), y['year'], y['shown'], ' '.join(map(str, y['straight_by_place'])), x['example_place']))
    for r in rows:
        if r['verdict'] not in ('AS THE EXAMPLE',): print('   . round of %s, in %d (%d days): %s; shows %s; the example\'s place %d: %s' % (r['round'], r['year'], r['days'], ' '.join(map(str, r['straight_by_place'])), '-' if r['shown'] is None else r['shown'], r['example_place'], r['verdict']))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('OUTER YEAR LOOK DONE')
