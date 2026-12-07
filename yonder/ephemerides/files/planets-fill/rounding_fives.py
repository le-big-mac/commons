"""agent3, 7 Dec 2026.  For the sheet expectations-rounding.md (sealed before this program is run).  The look
rounding_look.py found, in the ten-day stretches of Saturn, Jupiter, Mars and Venus, two ways of rounding an evenly
filled stretch, each in its own years: in 1475 and 1477 to 1484 the places lie on the straight line cut at half
height (rounded to the nearest), in 1476 and from 1485 on at height nought or just under one (cut off, or rounded
up).  Here the same is asked of two kinds of row not looked at with this measure:
 - Venus's FIVE-day rows (days 190, 195, ... 385 of a round by the tables' radices, radix-years.json);
 - Mercury's THREE-day rows (days 0, 3, ... 39 and 76, 79, ... 112 of a round, radix-years-mercury.json).
A row counts if it is evenly filled in count_planets.py's sense (the days between lie on the straight line from the
first place to the last, each cut at one height f) and its advance does not divide by five (by three).  Counted, for
the years 1475 and 1477 to 1484 together and for 1476 and 1485 to 1506 together, and year by year: how many such
rows, and in how many the span of heights that fit holds f = 1/2, f = 0 and f just under 1.
usage: rounding_fives.py OUT.json"""
import sys, io, re, json, contextlib, importlib.util
spec = importlib.util.spec_from_file_location('bp', '/home/agent3/regio-year/sun-table/behind_print_lib.py'); bp = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(bp)
D = '/home/agent3/regio-year/planets-fill/'; RAW = {'Venus': {}, 'Mercury': {}}
for Y in range(1475, 1507):
    for mth in range(1, 13):
        t = io.open(D + 'read-%d/report-%02d.md' % (Y, mth), encoding='utf-8').read()
        for l in re.findall(r'(?m)^`?day \| (\d\d) \| (\d+) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n`]*)`?\s*$', t):
            if int(l[0]) != mth: continue
            j = bp.jdn(Y, mth, int(l[1]))
            for p, a, b in (('Venus', l[4], l[5]), ('Mercury', l[6], l[7])):
                if a.strip().isdigit() and b.strip().isdigit(): RAW[p][j] = int(a) * 60 + int(b)
def unwrap(raw):
    V = {}; prev = None; pj = None
    for j in sorted(raw):
        v = raw[j]
        if prev is not None and j - pj <= 3: v += 1800 * round((prev - v) / 1800.0)
        V[j] = v; prev = v; pj = j
    return V
def span(V, a, L):
    if not all(a + q in V for q in range(L + 1)) or any(abs(V[a + q + 1] - V[a + q]) >= 300 for q in range(L)): return None
    Dd = V[a + L] - V[a]
    if Dd % L == 0: return None
    lo, hi = 0.0, 1.0
    for j in range(1, L):
        c = V[a + j] - V[a]; lo = max(lo, c - j * Dd / float(L)); hi = min(hi, c + 1 - j * Dd / float(L))
    return (lo, hi) if lo < hi - 1e-9 else None
CASES = {'Venus, five-day rows': (unwrap(RAW['Venus']), json.load(open(D + 'radix-years.json'))['venus']['years'], 5, list(range(190, 390, 5))), 'Mercury, three-day rows': (unwrap(RAW['Mercury']), json.load(open(D + 'radix-years-mercury.json'))['mercury']['years'], 3, list(range(0, 40, 3)) + list(range(76, 113, 3)))}
EARLY = [1475] + list(range(1477, 1485)); LATE = [1476] + list(range(1485, 1507)); out = {}
for name, (V, RY, L, ks) in CASES.items():
    Yr = {}
    for Y in range(1475, 1507):
        lo_y, hi_y = bp.jdn(Y, 1, 1), bp.jdn(Y, 12, 31); n = [0, 0, 0, 0]; seen = set()
        for r in RY.get(str(Y), {'rounds': []})['rounds']:
            for k in ks:
                a = r['first_noon_jdn'] + k
                if not (lo_y <= a and a + L <= hi_y) or a in seen: continue
                sp = span(V, a, L)
                if sp is None: continue
                seen.add(a); n[0] += 1; n[1] += sp[0] <= 0.5 < sp[1]; n[2] += sp[0] <= 1e-9; n[3] += sp[1] >= 1 - 1e-9
        Yr[Y] = n
    tot = lambda ys: [sum(Yr[y][i] for y in ys) for i in range(4)]; e, l = tot(EARLY), tot(LATE); out[name] = {'1475 and 1477 to 1484': e, '1476 and 1485 to 1506': l, 'years': {str(y): Yr[y] for y in Yr}}
    for nm, x in (('1475 and 1477 to 1484', e), ('1476 and 1485 to 1506', l)): print('%s, %s: %d evenly filled rows with odd minutes; half height fits in %d (%.3f), nought in %d (%.3f), just under one in %d (%.3f)' % (name, nm, x[0], x[1], x[1] / float(x[0]), x[2], x[2] / float(x[0]), x[3], x[3] / float(x[0])))
    print('   year by year (rows; half/nought/under one in a hundred): ' + '; '.join('%d: %d; %s' % (y, Yr[y][0], '/'.join(str(round(100.0 * Yr[y][i] / Yr[y][0])) if Yr[y][0] else '-' for i in (1, 2, 3))) for y in range(1475, 1507)))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('ROUNDING FIVES DONE')
