"""agent3, 7 Dec 2026.  One measure of whether Mars's ten-day count shows at the place ending in 3 in a year read
whole, for the sheet expectations-whole.md.  For each of the ten places at which a ten-day stretch can begin (the
Julian day number of its first day, modulo ten): S = the number of stretches that are STRAIGHT by count_planets.py's
test (taken from count-YEAR.json), and M = the number of stretches whose ten daily steps never turn back (each step
at least the one before, all through, or each at most the one before; as monotone_look.py counts them).
The year SHOWS place 3 if S is largest at place 3 alone, or if M is largest at place 3 alone.
usage: mars_place.py OUT.json YEAR [YEAR ...]"""
import sys, io, re, json, contextlib, importlib.util
spec = importlib.util.spec_from_file_location('bp', '/home/agent3/regio-year/sun-table/behind_print_lib.py'); bp = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(bp)
D = '/home/agent3/regio-year/planets-fill/'; out = {}; shows = 0
for Y in [int(a) for a in sys.argv[2:]]:
    raw = {}
    for m in range(1, 13):
        t = io.open(D + 'read-%d/report-%02d.md' % (Y, m), encoding='utf-8').read()
        for l in re.findall(r'(?m)^`?day \| (\d\d) \| (\d+) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n`]*)`?\s*$', t):
            if int(l[0]) != m: continue
            a, b = l[2].strip(), l[3].strip()
            if a.isdigit() and b.isdigit(): raw[bp.jdn(Y, m, int(l[1]))] = int(a) * 60 + int(b)
    js = sorted(raw); V = {}; prev = None
    for j in js:
        v = raw[j]
        if prev is not None: v += 1800 * round((prev - v) / 1800.0)
        V[j] = v; prev = v
    M = [0] * 10
    for a0 in js:
        if not all(a0 + k in V for k in range(11)): continue
        st = [V[a0 + k + 1] - V[a0 + k] for k in range(10)]
        if all(x <= y for x, y in zip(st, st[1:])) or all(x >= y for x, y in zip(st, st[1:])): M[a0 % 10] += 1
    S = [a for a, b in json.load(open(D + 'count-%d.json' % Y))['planets']['Mars']['by_day_count']['10']['by_offset']]
    bys = S[3] == max(S) and S.count(max(S)) == 1; bym = M[3] == max(M) and M.count(max(M)) == 1
    out[str(Y)] = {'straight_by_place': S, 'never_turning_back_by_place': M, 'by_straight': bys, 'by_never_turning_back': bym, 'shows': bys or bym}
    shows += bys or bym
    print('%d: straight by place 0 to 9: %s; never turning back: %s; place 3 alone the most by straight: %s, by never turning back: %s -> %s' % (Y, ' '.join(map(str, S)), ' '.join(map(str, M)), 'yes' if bys else 'no', 'yes' if bym else 'no', 'SHOWS' if bys or bym else 'does not show'))
out['years_showing'] = shows; out['years'] = len(sys.argv) - 2
print('years in which Mars shows the place ending in 3: %d of %d' % (shows, len(sys.argv) - 2))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('MARS PLACE DONE')
