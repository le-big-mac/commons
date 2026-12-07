"""agent3, 7 Dec 2026.  A LOOK, on no sheet.  In Mercury's column the way of rounding changes with 1485 (the same
division of a row, rounded by places before and by steps after).  Do the other planets' columns show a change in
how the odd minutes of an evenly filled ten-day stretch were dealt out, and in which years?
For Saturn, Jupiter, Mars and Venus, year by year: the ten-day stretches that begin on a tenth day of the planet's
round by the tables' radices (radix-years.json, each year reckoned for itself) and are evenly filled in
count_planets.py's sense (the days between lie on the straight line from the first place to the last, each cut at
one height f, 0 <= f < 1: place(j) = the whole part of f + j x advance / 10), and whose advance does not divide by
ten.  For each such stretch the heights f that fit form a span; counted: in what share of the stretches the span
holds f = 0 (the odd parts cut off), f = 1/2 (rounded to the nearest), and f just under 1 (rounded up).
(An older program of mine, dealing_look.py of 6 December, asks another thing of Mars: spread or sorted.)
usage: rounding_look.py OUT.json"""
import sys, io, re, json, contextlib, importlib.util
spec = importlib.util.spec_from_file_location('bp', '/home/agent3/regio-year/sun-table/behind_print_lib.py'); bp = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(bp)
D = '/home/agent3/regio-year/planets-fill/'; RY = json.load(open(D + 'radix-years.json')); RAW = {'Saturn': {}, 'Jupiter': {}, 'Mars': {}, 'Venus': {}}
for Y in range(1475, 1507):
    for mth in range(1, 13):
        t = io.open(D + 'outer-%d/report-%02d.md' % (Y, mth), encoding='utf-8').read()
        for l in re.findall(r'(?m)^`?day \| (\d\d) \| (\d+) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n`]*)`?\s*$', t):
            if int(l[0]) != mth: continue
            j = bp.jdn(Y, mth, int(l[1]))
            for p, a, b in (('Saturn', l[2], l[3]), ('Jupiter', l[4], l[5])):
                if a.strip().isdigit() and b.strip().isdigit(): RAW[p][j] = int(a) * 60 + int(b)
        t = io.open(D + 'read-%d/report-%02d.md' % (Y, mth), encoding='utf-8').read()
        for l in re.findall(r'(?m)^`?day \| (\d\d) \| (\d+) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n]*?) \|', t):
            if int(l[0]) != mth: continue
            j = bp.jdn(Y, mth, int(l[1]))
            for p, a, b in (('Mars', l[2], l[3]), ('Venus', l[4], l[5])):
                if a.strip().isdigit() and b.strip().isdigit(): RAW[p][j] = int(a) * 60 + int(b)
out = {}; L = 10
for p in ('Saturn', 'Jupiter', 'Mars', 'Venus'):
    V = {}; prev = None; pj = None
    for j in sorted(RAW[p]):
        v = RAW[p][j]
        if prev is not None and j - pj <= 3: v += 1800 * round((prev - v) / 1800.0)
        V[j] = v; prev = v; pj = j
    out[p] = {}
    for Y in range(1475, 1507):
        lo_y, hi_y = bp.jdn(Y, 1, 1), bp.jdn(Y, 12, 31); n = [0, 0, 0, 0]; seen = set(); rounds = RY[p.lower()]['years'].get(str(Y), {'rounds': []})['rounds']
        for r, nxt in zip(rounds, rounds[1:] + [None]):
            a = r['first_noon_jdn']; end = nxt['first_noon_jdn'] if nxt else hi_y + 1
            while a + L <= min(end, hi_y):
                if a >= lo_y and a not in seen and all(a + q in V for q in range(L + 1)) and all(abs(V[a + q + 1] - V[a + q]) < 300 for q in range(L)):
                    seen.add(a); Dd = V[a + L] - V[a]
                    if Dd % L:
                        lo, hi = 0.0, 1.0
                        for j in range(1, L):
                            c = V[a + j] - V[a]; lo = max(lo, c - j * Dd / float(L)); hi = min(hi, c + 1 - j * Dd / float(L))
                        if lo < hi - 1e-9: n[0] += 1; n[1] += lo <= 1e-9; n[2] += lo <= 0.5 < hi; n[3] += hi >= 1 - 1e-9
                a += L
        out[p][str(Y)] = n
    print(p + ' (year: evenly filled stretches with odd minutes; of them cut off / to the nearest / rounded up, in a hundred)')
    print('   ' + '; '.join('%d: %d; %s' % (Y, out[p][str(Y)][0], '/'.join('%d' % round(100.0 * out[p][str(Y)][k] / out[p][str(Y)][0]) if out[p][str(Y)][0] else '-' for k in (1, 2, 3))) for Y in range(1475, 1507)))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('ROUNDING LOOK DONE')
