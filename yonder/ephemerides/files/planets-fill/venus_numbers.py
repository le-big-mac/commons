"""agent3, 7 Dec 2026.  Numbers against numbers, for one round of Venus.  The almanac's Venus in the round that
begins on 10 January 1484 (the readers' reports of 1484 and 1485) against the column Locus of two neighbouring
sub-tables of Venus in Bianchini's Tabulae (Venice 1495, Munich copy, pictures 395 to 397, headed 3 20, and 398 to
400, headed 3 30), each page read by two fresh readers (read-bianchini-venus/report-NAME-first.md and -second.md;
a cell counts only where the two agree).  Locus is taken as signs of sixty degrees, degrees and minutes.  What the
almanac's place is counted from is not known to me, so ADVANCES are compared: from one day of the table to the
next, the almanac's advance against the advance of a MIX of the two sub-tables, (1 - f) of the first and f of the
second, with one f for the whole round (0 to 1 by hundredths; the f with the least sum of differences over the
ten-day advances of days 0 to 190 and 390 to 580).
usage: venus_numbers.py OUT.json"""
import sys, io, re, json, contextlib, importlib.util
spec = importlib.util.spec_from_file_location('bp', '/home/agent3/regio-year/sun-table/behind_print_lib.py'); bp = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(bp)
D = '/home/agent3/regio-year/planets-fill/'; RB = D + 'read-bianchini-venus/'


def reading(sub, which):
    rows = {}
    for page in (1, 2, 3):
        t = io.open(RB + 'report-%s-%d-%s.md' % (sub, page, which), encoding='utf-8').read()
        for l in re.findall(r'(?m)^`?row \| (\d+) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n`]*)`?\s*$', t):
            rows[int(l[0])] = tuple(x.strip() for x in l[1:])
    return rows


TAB = {}; cells = same = 0; differ = []
for sub in ('v320', 'v330'):
    a, b = reading(sub, 'first'), reading(sub, 'second'); L = {}
    for g in sorted(set(a) | set(b)):
        for i in range(3):
            cells += 1
            if g in a and g in b and a[g][i] == b[g][i] and a[g][i].isdigit(): same += 1
            else: differ.append('%s day %d, %s: %s / %s' % (sub, g, 'SGM'[i], a.get(g, ('-',) * 5)[i], b.get(g, ('-',) * 5)[i]))
        if g in a and g in b and a[g][:3] == b[g][:3] and all(x.isdigit() for x in a[g][:3]): L[g] = int(a[g][0]) * 3600 + int(a[g][1]) * 60 + int(a[g][2])
    TAB[sub] = L; print('%s: %d rows read by both readers; %d of them with the three numbers of Locus the same in both' % (sub, len(set(a) & set(b)), len(L)))
print('cells of Locus in all: %d; the same in both readings: %d; not the same: %s' % (cells, same, '; '.join(differ[:12]) or 'none'))
V = {}; prev = None
for Y in (1484, 1485):
    for m in range(1, 13):
        t = io.open(D + 'read-%d/report-%02d.md' % (Y, m), encoding='utf-8').read()
        for l in re.findall(r'(?m)^`?day \| (\d\d) \| (\d+) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n]*?) \|', t):
            if int(l[0]) != m or not (l[4].strip().isdigit() and l[5].strip().isdigit()): continue
            j = bp.jdn(Y, m, int(l[1])); v = int(l[4]) * 60 + int(l[5])
            if prev is not None: v += 1800 * round((prev - v) / 1800.0)
            V[j] = v; prev = v
s = bp.jdn(1484, 1, 10); TENS = list(range(0, 191, 10)), list(range(390, 581, 10)); FIVES = list(range(190, 391, 5))
pairs = lambda days: [(a, b) for a, b in zip(days, days[1:]) if all(g in TAB['v320'] and g in TAB['v330'] for g in (a, b)) and s + a in V and s + b in V]
tens = pairs(TENS[0]) + pairs(TENS[1]); fives = pairs(FIVES)
alm = lambda a, b: V[s + b] - V[s + a]
def tab(f, a, b):
    return (1 - f) * (TAB['v320'][b] - TAB['v320'][a]) + f * (TAB['v330'][b] - TAB['v330'][a])
best = min((sum(abs(alm(a, b) - tab(f / 100.0, a, b)) for a, b in tens), f) for f in range(0, 101)); f = best[1] / 100.0
dt = [round(alm(a, b) - tab(f, a, b), 2) for a, b in tens]; df = [round(alm(a, b) - tab(f, a, b), 2) for a, b in fives]
fm = lambda x: '%d;%02d' % (x // 60, x % 60)
print('ten-day advances compared: %d of 38; five-day advances compared: %d of 40' % (len(tens), len(fives)))
print('the first ten-day advances, almanac / sub-table 3 20 / sub-table 3 30: %s' % '  '.join('%s/%s/%s' % (fm(alm(a, b)), fm(TAB['v320'][b] - TAB['v320'][a]), fm(TAB['v330'][b] - TAB['v330'][a])) for a, b in tens[:8]))
print('the fraction that fits the tens best: %.2f (sum of differences %.1f minutes over %d advances; at f = 0: %.1f; at f = 1: %.1f)' % (f, best[0], len(tens), sum(abs(alm(a, b) - tab(0.0, a, b)) for a, b in tens), sum(abs(alm(a, b) - tab(1.0, a, b)) for a, b in tens)))
print('tens: almanac less mix, in minutes: %s' % ' '.join('%+.1f' % x for x in dt)); print('tens within one minute: %d of %d' % (sum(abs(x) <= 1.0 for x in dt), len(dt)))
print('fives: almanac less mix, in minutes: %s' % ' '.join('%+.1f' % x for x in df)); print('fives within one minute: %d of %d' % (sum(abs(x) <= 1.0 for x in df), len(df)))
json.dump({'cells': cells, 'same': same, 'differ': differ, 'rows': {k: len(v) for k, v in TAB.items()}, 'f': f, 'tens': [[a, b, x] for (a, b), x in zip(tens, dt)], 'fives': [[a, b, x] for (a, b), x in zip(fives, df)]}, open(sys.argv[1], 'w'), indent=1); print('VENUS NUMBERS DONE')
