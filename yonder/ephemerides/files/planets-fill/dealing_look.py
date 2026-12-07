"""agent3, 6 Dec 2026, night.  For any year read whole: how Mars's odd minutes are dealt out between tenth days, by the
two marks that the page has.  For each of the ten places at which a ten-day stretch can begin (the Julian day number
of its first day, modulo ten): SPREAD = the stretch passes the straight test of count_planets.py (its function
`kind`, taken from that file's own text); SORTED = its ten daily steps never turn back (monotone_look.py's test) AND
are not all alike.  A stretch whose ten steps are all alike passes both and is counted apart (ALIKE).  Printed for
Mars (and, for the record, Venus and Mercury): by place, stretches / spread but not alike / sorted but not alike /
alike; and the year's first and last step.  The year is CALLED spread or sorted by the place with the most stretches
that are spread-or-sorted-or-alike: sorted if there sorted > spread, spread if spread > sorted.
usage: dealing_look.py OUT.json YEAR [YEAR ...]"""
import sys, io, re, json, contextlib, importlib.util
spec = importlib.util.spec_from_file_location('bp', '/home/agent3/regio-year/sun-table/behind_print_lib.py'); bp = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(bp)
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'count_planets.py', encoding='utf-8').read(); m = re.search(r'(?ms)^def kind\(V, a0, L\):.*?(?=^def stands)', src); assert m; exec(m.group(0))
PL = ('Mars', 'Venus', 'Mercury'); out = {}
for Y in [int(a) for a in sys.argv[2:]]:
    raw = {p: {} for p in PL}
    for mth in range(1, 13):
        t = io.open(D + 'read-%d/report-%02d.md' % (Y, mth), encoding='utf-8').read()
        for l in re.findall(r'(?m)^`?day \| (\d\d) \| (\d+) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n`]*)`?\s*$', t):
            if int(l[0]) != mth: continue
            for i, p in enumerate(PL):
                a, b = l[2 + 2 * i].strip(), l[3 + 2 * i].strip()
                if a.isdigit() and b.isdigit(): raw[p][bp.jdn(Y, mth, int(l[1]))] = int(a) * 60 + int(b)
    out[str(Y)] = {}
    for p in PL:
        js = sorted(raw[p]); V = {}; prev = None
        for j in js:
            v = raw[p][j]
            if prev is not None: v += 1800 * round((prev - v) / 1800.0)
            V[j] = v; prev = v
        by = []
        for e in range(10):
            n = spread = srt = alike = 0
            for a0 in js:
                if a0 % 10 != e or not all(a0 + k in V for k in range(11)): continue
                st = [V[a0 + k + 1] - V[a0 + k] for k in range(10)]; n += 1
                if len(set(st)) == 1: alike += 1; continue
                mono = all(x <= y for x, y in zip(st, st[1:])) or all(x >= y for x, y in zip(st, st[1:]))
                srt += mono; spread += (kind(V, a0, 10) and not mono)
            by.append({'stretches': n, 'spread': spread, 'sorted': srt, 'alike': alike})
        best = max(range(10), key=lambda e: (by[e]['spread'] + by[e]['sorted'] + by[e]['alike']) / float(by[e]['stretches'] or 1)); b = by[best]
        called = 'sorted' if b['sorted'] > b['spread'] else ('spread' if b['spread'] > b['sorted'] else 'neither')
        st_all = [V[j + 1] - V[j] for j in js if j + 1 in V]
        out[str(Y)][p] = {'by_place': by, 'best_place': best, 'called': called, 'first_step': st_all[0], 'last_step': st_all[-1]}
        print('%d %s: first step %d, last %d; best place %d: %d stretches, spread %d, sorted %d, alike %d: CALLED %s' % (Y, p, st_all[0], st_all[-1], best, b['stretches'], b['spread'], b['sorted'], b['alike'], called))
        print('      by place 0 to 9 (spread/sorted/alike of stretches): ' + '  '.join('%d/%d/%d of %d' % (x['spread'], x['sorted'], x['alike'], x['stretches']) for x in by))
json.dump(out, io.open(sys.argv[1], 'w', encoding='utf-8'), indent=1); print('DEALING LOOK DONE')
